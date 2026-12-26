import 'dart:async';
import 'dart:convert';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:uuid/uuid.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/utils/csv_vocab_codec.dart';
import 'package:vocab_learning_app/data/models.dart';

class SoftDeleteHandle {
  SoftDeleteHandle({
    required this.wordIds,
    required this.onUndo,
  });

  final List<String> wordIds;
  final VoidCallback onUndo;
  bool _undone = false;

  bool get isUndone => _undone;

  void undo() {
    if (_undone) return;
    _undone = true;
    onUndo();
  }
}

class FirestoreService {
  FirestoreService({FirebaseFirestore? firestore})
      : _db = firestore ?? FirebaseFirestore.instance;

  final FirebaseFirestore _db;
  static const _uuid = Uuid();
  static const Duration postTestLockDuration = Duration(hours: 168);

  /// Tracks word IDs waiting inside the 6-second undo window so UI hides them
  /// immediately without mutating Firestore before commit.
  final ValueNotifier<Set<String>> pendingSoftDeleteIds = ValueNotifier({});
  final List<Timer> _pendingDeleteTimers = [];
  static List<StarterPack>? _starterPacksCache;

  DocumentReference<Map<String, dynamic>> _userDoc(String uid) =>
      _db.collection('users').doc(uid);

  static String todayDateKey([DateTime? now]) {
    final d = (now ?? DateTime.now()).toLocal();
    final y = d.year.toString().padLeft(4, '0');
    final m = d.month.toString().padLeft(2, '0');
    final day = d.day.toString().padLeft(2, '0');
    return '$y-$m-$day';
  }

  Stream<UserProfile?> watchProfile(String uid) =>
      _userDoc(uid).snapshots().map((snap) {
        final data = snap.data();
        if (!snap.exists || data == null) return null;
        return UserProfile.fromMap(uid, data);
      });

  Future<UserProfile?> fetchProfile(String uid) async {
    final snap = await _userDoc(uid).get();
    final data = snap.data();
    if (!snap.exists || data == null) return null;
    return UserProfile.fromMap(uid, data);
  }

  Future<void> updateProfileFields(String uid, Map<String, dynamic> fields) =>
      _userDoc(uid).set(
        {...fields, 'updatedAt': FieldValue.serverTimestamp()},
        SetOptions(merge: true),
      );

  /// Tombstone Wins: filters out any category where `deletedAt != null`.
  Stream<List<CategoryItem>> watchCategories(String uid) => _userDoc(uid)
      .collection('categories')
      .where('deletedAt', isNull: true)
      .snapshots()
      .map((snap) => snap.docs
          .map((d) => CategoryItem.fromMap(d.id, d.data()))
          .where((c) => c.deletedAt == null)
          .toList()
        ..sort((a, b) => a.name.toLowerCase().compareTo(b.name.toLowerCase())));

  /// Tombstone Wins: filters out any word where `deletedAt != null`.
  Stream<List<VocabCard>> watchWords(String uid, {String? categoryId}) =>
      _userDoc(uid)
          .collection('words')
          .where('deletedAt', isNull: true)
          .snapshots()
          .map((snap) => snap.docs
              .map((d) => VocabCard.fromMap(d.id, d.data()))
              .where((w) =>
                  w.deletedAt == null &&
                  (categoryId == null || w.categoryId == categoryId))
              .toList()
            ..sort((a, b) =>
                a.term.toLowerCase().compareTo(b.term.toLowerCase())));

  Future<List<VocabCard>> fetchActiveWords(String uid) async {
    final snap = await _userDoc(uid)
        .collection('words')
        .where('deletedAt', isNull: true)
        .get();
    return snap.docs
        .map((d) => VocabCard.fromMap(d.id, d.data()))
        .where((w) => w.deletedAt == null)
        .toList();
  }

  Stream<List<ReviewLogEntry>> watchReviewLogs(String uid, {int limit = 500}) =>
      _userDoc(uid)
          .collection('review_logs')
          .orderBy('reviewedAt', descending: true)
          .limit(limit)
          .snapshots()
          .map((snap) => snap.docs
              .map((d) => ReviewLogEntry.fromMap(d.id, d.data()))
              .toList());

  Stream<Set<String>> watchInventoryIds(String uid) => _userDoc(uid)
      .collection('inventory')
      .snapshots()
      .map((snap) => snap.docs.map((d) => d.id).toSet());

  Stream<QuestDay> watchTodayQuest(String uid) {
    final key = todayDateKey();
    return _userDoc(uid)
        .collection('quests')
        .doc(key)
        .snapshots()
        .map((snap) => QuestDay.fromMap(key, snap.data()));
  }

  Future<List<StarterPack>> loadStarterPacks() async {
    if (_starterPacksCache != null) return _starterPacksCache!;
    final raw = await rootBundle.loadString('assets/data/starter_a1.json');
    final decoded = jsonDecode(raw) as Map<String, dynamic>;
    final packs = decoded['packs'] as List;
    _starterPacksCache = packs.map((p) {
      final m = Map<String, dynamic>.from(p as Map);
      return StarterPack(
        id: m['id'] as String,
        name: m['name'] as String,
        nameTh: m['nameTh'] as String,
        iconKey: m['iconKey'] as String,
        colorHex: m['colorHex'] as String,
        words: (m['words'] as List)
            .map((e) => Map<String, dynamic>.from(e as Map))
            .toList(),
      );
    }).toList();
    return _starterPacksCache!;
  }

  Future<int> importStarterPacks(String uid, List<String> packIds) async {
    if (packIds.isEmpty) return 0;
    final packs = await loadStarterPacks();
    final selected = packs.where((p) => packIds.contains(p.id)).toList();
    if (selected.isEmpty) return 0;

    final existingWords = await fetchActiveWords(uid);
    final seenTerms =
        existingWords.map((w) => w.term.trim().toLowerCase()).toSet();

    final catSnap = await _userDoc(uid).collection('categories').get();
    final existingCats = <String, String>{};
    for (final d in catSnap.docs) {
      final c = CategoryItem.fromMap(d.id, d.data());
      if (c.deletedAt == null) {
        existingCats[c.name.toLowerCase()] = c.id;
      }
    }

    var added = 0;
    final batch = _db.batch();
    final now = DateTime.now().toUtc();

    for (final pack in selected) {
      final catId = existingCats[pack.name.toLowerCase()] ?? _uuid.v4();
      if (!existingCats.containsKey(pack.name.toLowerCase())) {
        batch.set(
          _userDoc(uid).collection('categories').doc(catId),
          CategoryItem(
            id: catId,
            name: pack.name,
            iconKey: pack.iconKey,
            colorHex: pack.colorHex,
            createdAt: now,
          ).toMap(),
        );
        existingCats[pack.name.toLowerCase()] = catId;
      }

      for (final w in pack.words) {
        final term = (w['term'] as String).trim();
        if (!seenTerms.add(term.toLowerCase())) continue;

        final wordId = _uuid.v4(); // Fresh UUID v4 always
        final tokens = (w['sentenceTokens'] as List? ?? const [])
            .whereType<Map>()
            .map((t) => SentenceToken.fromMap(Map<String, dynamic>.from(t)))
            .toList();
        final card = VocabCard(
          id: wordId,
          term: term,
          meaningTh: (w['meaningTh'] as String).trim(),
          ipa: (w['ipa'] as String?) ?? '',
          pos: (w['pos'] as String?) ?? 'noun',
          exampleEn: (w['exampleEn'] as String?) ?? '',
          exampleTh: (w['exampleTh'] as String?) ?? '',
          sentenceTokens: tokens,
          categoryId: catId,
          fsrsCard: FsrsHelper.newCard(
            cardId: now.microsecondsSinceEpoch + added,
            now: now,
          ).toMap(),
          memoryLevel: 1,
          createdAt: now,
          updatedAt: now,
        );
        batch.set(_userDoc(uid).collection('words').doc(wordId), card.toMap());
        added++;
      }
    }

    await batch.commit();
    return added;
  }

  Future<String> upsertCategory(
    String uid, {
    String? id,
    required String name,
    required String iconKey,
    required String colorHex,
  }) async {
    final trimmed = name.trim();
    if (trimmed.isEmpty) {
      throw ArgumentError('กรุณากรอกชื่อหมวดหมู่');
    }

    final snap = await _userDoc(uid).collection('categories').get();
    for (final doc in snap.docs) {
      final c = CategoryItem.fromMap(doc.id, doc.data());
      if (c.deletedAt != null) continue;
      if (doc.id != id && c.name.toLowerCase() == trimmed.toLowerCase()) {
        throw ArgumentError('มีชื่อหมวดหมู่ "$trimmed" อยู่แล้ว');
      }
    }

    final catId = id ?? _uuid.v4();
    await _userDoc(uid).collection('categories').doc(catId).set(
          CategoryItem(
            id: catId,
            name: trimmed,
            iconKey: iconKey,
            colorHex: colorHex,
          ).toMap(),
          SetOptions(merge: true),
        );
    return catId;
  }

  Future<void> deleteCategory(String uid, String categoryId) async {
    final wordsSnap = await _userDoc(uid)
        .collection('words')
        .where('categoryId', isEqualTo: categoryId)
        .get();
    final refs = <DocumentReference<Map<String, dynamic>>>[
      _userDoc(uid).collection('categories').doc(categoryId),
      ...wordsSnap.docs.map((d) => d.reference),
    ];
    for (var i = 0; i < refs.length; i += 400) {
      final batch = _db.batch();
      final end = (i + 400 < refs.length) ? i + 400 : refs.length;
      for (var j = i; j < end; j++) {
        batch.update(refs[j], {
          'deletedAt': FieldValue.serverTimestamp(),
          'updatedAt': FieldValue.serverTimestamp(),
        });
      }
      await batch.commit();
    }
  }

  /// Always mints a fresh UUID v4 `docId` so re-adding a previously deleted word
  /// never collides with a tombstoned document (Tombstone Wins).
  Future<VocabCard> addWord(
    String uid, {
    required String term,
    required String meaningTh,
    required String categoryId,
    String ipa = '',
    String pos = 'noun',
    String exampleEn = '',
    String exampleTh = '',
    List<SentenceToken> sentenceTokens = const [],
  }) async {
    final cleanTerm = term.trim();
    final cleanMeaning = meaningTh.trim();
    if (cleanTerm.isEmpty || cleanMeaning.isEmpty) {
      throw ArgumentError('กรุณากรอกทั้งคำศัพท์และความหมายภาษาไทย');
    }

    final now = DateTime.now().toUtc();
    final wordId = _uuid.v4();
    final card = VocabCard(
      id: wordId,
      term: cleanTerm,
      meaningTh: cleanMeaning,
      ipa: ipa.trim(),
      pos: pos.trim().isEmpty ? 'noun' : pos.trim(),
      exampleEn: exampleEn.trim(),
      exampleTh: exampleTh.trim(),
      sentenceTokens: sentenceTokens,
      categoryId: categoryId,
      fsrsCard: FsrsHelper.newCard(now: now).toMap(),
      memoryLevel: 1,
      createdAt: now,
      updatedAt: now,
    );

    await _userDoc(uid).collection('words').doc(wordId).set(card.toMap());
    return card;
  }

  Future<int> addWordsBatch(
    String uid,
    List<ImportedVocabDraft> drafts,
    String categoryId,
  ) async {
    if (drafts.isEmpty) return 0;
    final now = DateTime.now().toUtc();
    var added = 0;

    for (var i = 0; i < drafts.length; i += 400) {
      final batch = _db.batch();
      final end = (i + 400 < drafts.length) ? i + 400 : drafts.length;
      for (var j = i; j < end; j++) {
        final d = drafts[j];
        final wordId = _uuid.v4(); // Fresh UUID v4 always
        final card = VocabCard(
          id: wordId,
          term: d.term.trim(),
          meaningTh: d.meaningTh.trim(),
          ipa: d.ipa.trim(),
          pos: d.pos,
          exampleEn: d.exampleEn.trim(),
          exampleTh: d.exampleTh.trim(),
          categoryId: categoryId,
          fsrsCard: FsrsHelper.newCard(
            cardId: now.microsecondsSinceEpoch + added,
            now: now,
          ).toMap(),
          memoryLevel: 1,
          createdAt: now,
          updatedAt: now,
        );
        batch.set(_userDoc(uid).collection('words').doc(wordId), card.toMap());
        added++;
      }
      await batch.commit();
    }
    return added;
  }

  Future<void> updateWord(String uid, VocabCard card) => _userDoc(uid)
      .collection('words')
      .doc(card.id)
      .set(card.copyWith(updatedAt: DateTime.now().toUtc()).toMap(),
          SetOptions(merge: true));

  Future<void> togglePin(String uid, String wordId, bool isPinned) =>
      _userDoc(uid).collection('words').doc(wordId).update({
        'isPinned': isPinned,
        'updatedAt': FieldValue.serverTimestamp(),
      });

  /// Delayed soft-delete (6s Undo window). Cancelling via `handle.undo()` leaves
  /// Firestore and FSRS history 100% untouched.
  SoftDeleteHandle scheduleSoftDeleteWords(
    String uid,
    List<String> wordIds, {
    Duration delay = const Duration(seconds: 6),
    VoidCallback? onCommitted,
  }) {
    final ids = wordIds.toSet();
    pendingSoftDeleteIds.value = {...pendingSoftDeleteIds.value, ...ids};

    late final Timer timer;
    timer = Timer(delay, () async {
      _pendingDeleteTimers.remove(timer);
      if (ids.isEmpty) return;
      final batch = _db.batch();
      for (final id in ids) {
        batch.update(_userDoc(uid).collection('words').doc(id), {
          'deletedAt': FieldValue.serverTimestamp(),
          'updatedAt': FieldValue.serverTimestamp(),
        });
      }
      await batch.commit();
      pendingSoftDeleteIds.value =
          pendingSoftDeleteIds.value.difference(ids);
      onCommitted?.call();
    });
    _pendingDeleteTimers.add(timer);

    return SoftDeleteHandle(
      wordIds: wordIds,
      onUndo: () {
        timer.cancel();
        _pendingDeleteTimers.remove(timer);
        pendingSoftDeleteIds.value =
            pendingSoftDeleteIds.value.difference(ids);
      },
    );
  }

  Future<void> commitPracticeSession(
    String uid, {
    required List<VocabCard> updatedCards,
    required List<ReviewLogEntry> logs,
    required int earnedPoints,
    required int earnedXp,
    required String mode,
    required int elapsedSeconds,
    required bool canCollectTelemetry,
    UserProfile? currentProfile,
  }) async {
    // Compute streak/level from passed profile or local-cache-friendly read
    // so the entire session commits atomically in ONE offline-safe WriteBatch.
    final int curXp;
    final int curStreak;
    final int curShields;
    final String? lastDate;
    final int? curBest;
    if (currentProfile != null) {
      curXp = currentProfile.xp;
      curStreak = currentProfile.streakDays;
      curShields = currentProfile.streakShieldCount;
      lastDate = currentProfile.lastStudyDate;
      curBest = currentProfile.bestSessionSeconds;
    } else {
      final snap = await _userDoc(uid).get();
      final data = snap.data() ?? const <String, dynamic>{};
      curXp = (data['xp'] as num?)?.toInt() ?? 0;
      curStreak = (data['streakDays'] as num?)?.toInt() ?? 0;
      curShields = (data['streakShieldCount'] as num?)?.toInt() ?? 0;
      lastDate = data['lastStudyDate'] as String?;
      curBest = (data['bestSessionSeconds'] as num?)?.toInt();
    }

    final today = todayDateKey();
    final yesterday = todayDateKey(
      DateTime.now().subtract(const Duration(days: 1)),
    );
    final twoDaysAgo = todayDateKey(
      DateTime.now().subtract(const Duration(days: 2)),
    );
    var nextShields = curShields;
    final int nextStreak;
    if (lastDate == today) {
      nextStreak = curStreak == 0 ? 1 : curStreak;
    } else if (lastDate == yesterday) {
      nextStreak = curStreak + 1;
    } else if (lastDate == twoDaysAgo && curShields > 0 && curStreak > 0) {
      // Consume 1 streak shield purchased from Reward Shop to preserve streak
      nextShields = curShields - 1;
      nextStreak = curStreak + 1;
    } else {
      nextStreak = 1;
    }

    final nextXp = curXp + earnedXp;
    final nextBest = (elapsedSeconds > 0 &&
            (curBest == null || elapsedSeconds < curBest))
        ? elapsedSeconds
        : curBest;

    final batch = _db.batch();

    for (final c in updatedCards) {
      // Never overwrite a tombstoned card on another device; only update FSRS fields
      batch.set(
        _userDoc(uid).collection('words').doc(c.id),
        {
          'fsrsCard': c.fsrsCard,
          'memoryLevel': c.memoryLevel,
          'wrongCount': c.wrongCount,
          'updatedAt': FieldValue.serverTimestamp(),
        },
        SetOptions(merge: true),
      );
    }

    for (final log in logs) {
      batch.set(
        _userDoc(uid).collection('review_logs').doc(log.id),
        log.toMap(),
      );
    }

    final questRef = _userDoc(uid).collection('quests').doc(today);
    final correctCount = logs.where((l) => l.isCorrect).length;
    batch.set(
      questRef,
      {
        'reviewsDone': FieldValue.increment(logs.length),
        'correctDone': FieldValue.increment(correctCount),
        'modesUsed': FieldValue.arrayUnion([mode]),
      },
      SetOptions(merge: true),
    );

    if (canCollectTelemetry) {
      batch.set(_userDoc(uid).collection('telemetry').doc(_uuid.v4()), {
        'event': 'practice_session',
        'mode': mode,
        'count': logs.length,
        'correct': correctCount,
        'elapsedSeconds': elapsedSeconds,
        'createdAt': FieldValue.serverTimestamp(),
      });
    }

    batch.set(
      _userDoc(uid),
      {
        'cumulativeScore': FieldValue.increment(earnedPoints),
        'spendablePoints': FieldValue.increment(earnedPoints),
        'xp': FieldValue.increment(earnedXp),
        'level': (nextXp ~/ 100) + 1,
        'streakDays': nextStreak,
        'streakShieldCount': nextShields,
        'lastStudyDate': today,
        'bestSessionSeconds': ?nextBest,
        'updatedAt': FieldValue.serverTimestamp(),
      },
      SetOptions(merge: true),
    );

    await batch.commit();
  }

  /// Strict Assessment Isolation: writes ONLY to `assessments/{kind}` and
  /// server-timestamped completion metadata on `users/{uid}`. Never modifies
  /// `words/`, `fsrsCard`, `wrongCount`, or `review_logs/`.
  Future<void> recordAssessment(
    String uid, {
    required String kind, // 'pre_test' | 'post_test'
    required int score,
    required int total,
    required int elapsedSeconds,
    required List<Map<String, dynamic>> answers,
  }) async {
    assert(kind == 'pre_test' || kind == 'post_test');
    final assessmentRef = _userDoc(uid).collection('assessments').doc(kind);
    await _db.runTransaction((tx) async {
      final existing = await tx.get(assessmentRef);
      if (existing.exists) {
        throw StateError('แบบทดสอบ $kind ทำได้เพียง 1 ครั้งเท่านั้น');
      }
      tx.set(assessmentRef, {
        'kind': kind,
        'score': score,
        'total': total,
        'elapsedSeconds': elapsedSeconds,
        'answers': answers,
        'completedAt': FieldValue.serverTimestamp(),
      });
      final userField = kind == 'pre_test'
          ? {
              'preTestCompletedAt': FieldValue.serverTimestamp(),
              'preTestScore': score,
            }
          : {
              'postTestCompletedAt': FieldValue.serverTimestamp(),
              'postTestScore': score,
            };
      tx.set(
        _userDoc(uid),
        {...userField, 'updatedAt': FieldValue.serverTimestamp()},
        SetOptions(merge: true),
      );
    });
  }

  static bool canTakePostTest(UserProfile profile, {DateTime? serverNow}) {
    if (profile.preTestCompletedAt == null) return false;
    if (profile.postTestCompletedAt != null) return false;
    final now = (serverNow ?? DateTime.now()).toUtc();
    return now.difference(profile.preTestCompletedAt!.toUtc()) >=
        postTestLockDuration;
  }

  static Duration remainingPostTestLock(
    UserProfile profile, {
    DateTime? serverNow,
  }) {
    if (profile.preTestCompletedAt == null) return postTestLockDuration;
    final unlockAt =
        profile.preTestCompletedAt!.toUtc().add(postTestLockDuration);
    final diff = unlockAt.difference((serverNow ?? DateTime.now()).toUtc());
    return diff.isNegative ? Duration.zero : diff;
  }

  /// Online-Only Atomic Firestore Transaction Shop guard:
  /// - Blocks offline purchases to prevent multi-device double-spend
  /// - Checks server inventory ledger & `spendablePoints`
  /// - Deducts ONLY `spendablePoints` (never mutates immutable `cumulativeScore`)
  Future<void> purchaseShopItemAtomic(
    String uid,
    ShopItem item, {
    required bool isOnline,
  }) async {
    if (!isOnline) {
      throw StateError('ต้องเชื่อมต่ออินเทอร์เน็ตเพื่อแลกรางวัล');
    }

    final userRef = _userDoc(uid);
    final invRef = userRef.collection('inventory').doc(item.id);

    await _db.runTransaction((tx) async {
      final isRepeatableBooster = item.category == ShopCategory.booster;
      final invSnap = await tx.get(invRef);
      if (invSnap.exists && !isRepeatableBooster) {
        throw StateError('คุณมีรายการ "${item.nameTh}" อยู่แล้ว');
      }
      final userSnap = await tx.get(userRef);
      final data = userSnap.data() ?? const <String, dynamic>{};
      final spendable = (data['spendablePoints'] as num?)?.toInt() ?? 0;
      if (spendable < item.cost) {
        throw StateError('แต้มใช้แลกไม่เพียงพอ (ต้องการ ${item.cost} แต้ม)');
      }

      final curShields = (data['streakShieldCount'] as num?)?.toInt() ?? 0;
      final curHints = (data['hintCount'] as num?)?.toInt() ?? 0;
      final updates = <String, dynamic>{
        'spendablePoints': spendable - item.cost,
        'updatedAt': FieldValue.serverTimestamp(),
      };
      if (item.assetKey == 'streak_shield') {
        updates['streakShieldCount'] = curShields + 1;
      } else if (item.assetKey == 'hint_pack') {
        updates['hintCount'] = curHints + 5;
      }

      tx.update(userRef, updates);
      if (!invSnap.exists) {
        tx.set(invRef, {
          'itemId': item.id,
          'category': item.category.name,
          'cost': item.cost,
          'purchasedAt': FieldValue.serverTimestamp(),
        });
      }
    });
  }

  /// Decrements 1 hint from `hintCount` atomically when used in Quiz or Dictation.
  Future<bool> consumeHint(String uid) => _db.runTransaction<bool>((tx) async {
        final ref = _userDoc(uid);
        final snap = await tx.get(ref);
        final cur = (snap.data()?['hintCount'] as num?)?.toInt() ?? 0;
        if (cur <= 0) return false;
        tx.update(ref, {
          'hintCount': cur - 1,
          'updatedAt': FieldValue.serverTimestamp(),
        });
        return true;
      });

  /// Fetches server timestamp from Firestore to prevent local device-clock
  /// manipulation on the 168-hour Post-test lock.
  Future<DateTime?> fetchServerNow(String uid) async {
    try {
      final ref = _userDoc(uid);
      await ref.set(
        {'lastClockCheck': FieldValue.serverTimestamp()},
        SetOptions(merge: true),
      );
      final snap = await ref.get(const GetOptions(source: Source.server));
      return parseDateTime(snap.data()?['lastClockCheck']);
    } catch (_) {
      return null;
    }
  }

  /// Idempotent Quest Claim: returns `true` only on first claim for a given day+questId.
  Future<bool> claimQuestRewardAtomic(
    String uid, {
    required String dateKey,
    required String questId,
    required int rewardPoints,
    required int rewardXp,
  }) async {
    final userRef = _userDoc(uid);
    final questRef = userRef.collection('quests').doc(dateKey);

    return _db.runTransaction<bool>((tx) async {
      final qSnap = await tx.get(questRef);
      final claimed = (qSnap.data()?['claimedIds'] as List?)
              ?.map((e) => e.toString())
              .toList() ??
          <String>[];
      if (claimed.contains(questId)) return false;

      final uSnap = await tx.get(userRef);
      final uData = uSnap.data() ?? const <String, dynamic>{};
      final curCum = (uData['cumulativeScore'] as num?)?.toInt() ?? 0;
      final curSpend = (uData['spendablePoints'] as num?)?.toInt() ?? 0;
      final curXp = (uData['xp'] as num?)?.toInt() ?? 0;
      final nextXp = curXp + rewardXp;

      tx.set(
        questRef,
        {
          'claimedIds': [...claimed, questId],
        },
        SetOptions(merge: true),
      );
      tx.set(
        userRef,
        {
          'cumulativeScore': curCum + rewardPoints,
          'spendablePoints': curSpend + rewardPoints,
          'xp': nextXp,
          'level': (nextXp ~/ 100) + 1,
          'updatedAt': FieldValue.serverTimestamp(),
        },
        SetOptions(merge: true),
      );
      return true;
    });
  }

  void dispose() {
    for (final t in _pendingDeleteTimers) {
      t.cancel();
    }
    _pendingDeleteTimers.clear();
    pendingSoftDeleteIds.dispose();
  }
}
