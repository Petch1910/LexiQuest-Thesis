import 'package:cloud_firestore/cloud_firestore.dart';

DateTime? parseDateTime(dynamic raw) {
  if (raw == null) return null;
  if (raw is Timestamp) return raw.toDate();
  if (raw is DateTime) return raw;
  if (raw is String && raw.isNotEmpty) return DateTime.tryParse(raw);
  if (raw is int) return DateTime.fromMillisecondsSinceEpoch(raw, isUtc: true);
  return null;
}

class PdpaConsent {
  const PdpaConsent({
    this.accepted = false,
    this.acceptedAt,
    this.guardianName,
    this.guardianRelation,
    this.guardianContact,
    this.guardianVerified = false,
  });

  final bool accepted;
  final DateTime? acceptedAt;
  final String? guardianName;
  final String? guardianRelation;
  final String? guardianContact;
  final bool guardianVerified;

  /// Thai PDPA Section 20: legal majority is 20 years old.
  bool canCollectTelemetry(int age) =>
      accepted && (age >= 20 || guardianVerified);

  Map<String, dynamic> toMap() => {
        'accepted': accepted,
        'acceptedAt': acceptedAt != null ? Timestamp.fromDate(acceptedAt!) : null,
        'guardianName': guardianName,
        'guardianRelation': guardianRelation,
        'guardianContact': guardianContact,
        'guardianVerified': guardianVerified,
      };

  factory PdpaConsent.fromMap(Map<String, dynamic>? map) {
    if (map == null) return const PdpaConsent();
    return PdpaConsent(
      accepted: map['accepted'] == true,
      acceptedAt: parseDateTime(map['acceptedAt']),
      guardianName: map['guardianName'] as String?,
      guardianRelation: map['guardianRelation'] as String?,
      guardianContact: map['guardianContact'] as String?,
      guardianVerified: map['guardianVerified'] == true,
    );
  }
}

class UserProfile {
  const UserProfile({
    required this.uid,
    required this.displayName,
    required this.email,
    required this.age,
    this.pdpaConsent = const PdpaConsent(),
    this.onboardingDone = false,
    this.dailyGoal = 20,
    this.ttsAccent = 'en-US',
    this.reminderTime = '20:00',
    this.quietHoursEnabled = true,
    this.quietStart = '22:00',
    this.quietEnd = '07:00',
    this.activeThemeId = 'lumina_daylight',
    this.equippedLexiOutfit = 'default',
    this.streakDays = 0,
    this.lastStudyDate,
    this.xp = 0,
    this.level = 1,
    this.cumulativeScore = 0,
    this.spendablePoints = 0,
    this.streakShieldCount = 0,
    this.hintCount = 0,
    this.preTestCompletedAt,
    this.preTestScore,
    this.postTestCompletedAt,
    this.postTestScore,
    this.bestSessionSeconds,
    this.migratedFrom2024 = false,
    this.updatedAt,
  });

  final String uid;
  final String displayName;
  final String email;
  final int age;
  final PdpaConsent pdpaConsent;
  final bool onboardingDone;
  final int dailyGoal;
  final String ttsAccent;
  final String reminderTime;
  final bool quietHoursEnabled;
  final String quietStart;
  final String quietEnd;
  final String activeThemeId;
  final String equippedLexiOutfit;
  final int streakDays;
  final String? lastStudyDate;
  final int xp;
  final int level;
  final int cumulativeScore;
  final int spendablePoints;
  final int streakShieldCount;
  final int hintCount;
  final DateTime? preTestCompletedAt;
  final int? preTestScore;
  final DateTime? postTestCompletedAt;
  final int? postTestScore;
  final int? bestSessionSeconds;
  final bool migratedFrom2024;
  final DateTime? updatedAt;

  bool get isMinor => age < 20;
  bool get canCollectTelemetry => pdpaConsent.canCollectTelemetry(age);

  UserProfile copyWith({
    String? displayName,
    String? email,
    int? age,
    PdpaConsent? pdpaConsent,
    bool? onboardingDone,
    int? dailyGoal,
    String? ttsAccent,
    String? reminderTime,
    bool? quietHoursEnabled,
    String? quietStart,
    String? quietEnd,
    String? activeThemeId,
    String? equippedLexiOutfit,
    int? streakDays,
    String? lastStudyDate,
    int? xp,
    int? level,
    int? cumulativeScore,
    int? spendablePoints,
    int? streakShieldCount,
    int? hintCount,
    DateTime? preTestCompletedAt,
    int? preTestScore,
    DateTime? postTestCompletedAt,
    int? postTestScore,
    int? bestSessionSeconds,
    bool? migratedFrom2024,
    DateTime? updatedAt,
  }) =>
      UserProfile(
        uid: uid,
        displayName: displayName ?? this.displayName,
        email: email ?? this.email,
        age: age ?? this.age,
        pdpaConsent: pdpaConsent ?? this.pdpaConsent,
        onboardingDone: onboardingDone ?? this.onboardingDone,
        dailyGoal: dailyGoal ?? this.dailyGoal,
        ttsAccent: ttsAccent ?? this.ttsAccent,
        reminderTime: reminderTime ?? this.reminderTime,
        quietHoursEnabled: quietHoursEnabled ?? this.quietHoursEnabled,
        quietStart: quietStart ?? this.quietStart,
        quietEnd: quietEnd ?? this.quietEnd,
        activeThemeId: activeThemeId ?? this.activeThemeId,
        equippedLexiOutfit: equippedLexiOutfit ?? this.equippedLexiOutfit,
        streakDays: streakDays ?? this.streakDays,
        lastStudyDate: lastStudyDate ?? this.lastStudyDate,
        xp: xp ?? this.xp,
        level: level ?? this.level,
        cumulativeScore: cumulativeScore ?? this.cumulativeScore,
        spendablePoints: spendablePoints ?? this.spendablePoints,
        streakShieldCount: streakShieldCount ?? this.streakShieldCount,
        hintCount: hintCount ?? this.hintCount,
        preTestCompletedAt: preTestCompletedAt ?? this.preTestCompletedAt,
        preTestScore: preTestScore ?? this.preTestScore,
        postTestCompletedAt: postTestCompletedAt ?? this.postTestCompletedAt,
        postTestScore: postTestScore ?? this.postTestScore,
        bestSessionSeconds: bestSessionSeconds ?? this.bestSessionSeconds,
        migratedFrom2024: migratedFrom2024 ?? this.migratedFrom2024,
        updatedAt: updatedAt ?? this.updatedAt,
      );

  Map<String, dynamic> toMap() => {
        'displayName': displayName,
        'email': email,
        'age': age,
        'isMinor': isMinor,
        'pdpaConsent': pdpaConsent.toMap(),
        'onboardingDone': onboardingDone,
        'dailyGoal': dailyGoal,
        'ttsAccent': ttsAccent,
        'reminderTime': reminderTime,
        'quietHoursEnabled': quietHoursEnabled,
        'quietStart': quietStart,
        'quietEnd': quietEnd,
        'activeThemeId': activeThemeId,
        'equippedLexiOutfit': equippedLexiOutfit,
        'streakDays': streakDays,
        'lastStudyDate': lastStudyDate,
        'xp': xp,
        'level': level,
        'cumulativeScore': cumulativeScore,
        'spendablePoints': spendablePoints,
        'streakShieldCount': streakShieldCount,
        'hintCount': hintCount,
        'preTestCompletedAt': preTestCompletedAt != null
            ? Timestamp.fromDate(preTestCompletedAt!)
            : null,
        'preTestScore': preTestScore,
        'postTestCompletedAt': postTestCompletedAt != null
            ? Timestamp.fromDate(postTestCompletedAt!)
            : null,
        'postTestScore': postTestScore,
        'bestSessionSeconds': bestSessionSeconds,
        'migratedFrom2024': migratedFrom2024,
        'updatedAt': FieldValue.serverTimestamp(),
      };

  factory UserProfile.fromMap(String uid, Map<String, dynamic> map) {
    final xpVal = (map['xp'] as num?)?.toInt() ?? 0;
    return UserProfile(
      uid: uid,
      displayName: (map['displayName'] as String?) ?? 'ผู้เรียน',
      email: (map['email'] as String?) ?? '',
      age: (map['age'] as num?)?.toInt() ?? 20,
      pdpaConsent: PdpaConsent.fromMap(
        map['pdpaConsent'] is Map
            ? Map<String, dynamic>.from(map['pdpaConsent'] as Map)
            : null,
      ),
      onboardingDone: map['onboardingDone'] == true,
      dailyGoal: (map['dailyGoal'] as num?)?.toInt() ?? 20,
      ttsAccent: (map['ttsAccent'] as String?) ?? 'en-US',
      reminderTime: (map['reminderTime'] as String?) ?? '20:00',
      quietHoursEnabled: map['quietHoursEnabled'] != false,
      quietStart: (map['quietStart'] as String?) ?? '22:00',
      quietEnd: (map['quietEnd'] as String?) ?? '07:00',
      activeThemeId: (map['activeThemeId'] as String?) ?? 'lumina_daylight',
      equippedLexiOutfit: (map['equippedLexiOutfit'] as String?) ?? 'default',
      streakDays: (map['streakDays'] as num?)?.toInt() ?? 0,
      lastStudyDate: map['lastStudyDate'] as String?,
      xp: xpVal,
      level: (map['level'] as num?)?.toInt() ?? (xpVal ~/ 100) + 1,
      cumulativeScore: (map['cumulativeScore'] as num?)?.toInt() ?? 0,
      spendablePoints: (map['spendablePoints'] as num?)?.toInt() ?? 0,
      streakShieldCount: (map['streakShieldCount'] as num?)?.toInt() ?? 0,
      hintCount: (map['hintCount'] as num?)?.toInt() ?? 0,
      preTestCompletedAt: parseDateTime(map['preTestCompletedAt']),
      preTestScore: (map['preTestScore'] as num?)?.toInt(),
      postTestCompletedAt: parseDateTime(map['postTestCompletedAt']),
      postTestScore: (map['postTestScore'] as num?)?.toInt(),
      bestSessionSeconds: (map['bestSessionSeconds'] as num?)?.toInt(),
      migratedFrom2024: map['migratedFrom2024'] == true,
      updatedAt: parseDateTime(map['updatedAt']),
    );
  }
}

class CategoryItem {
  const CategoryItem({
    required this.id,
    required this.name,
    this.iconKey = 'folder',
    this.colorHex = '#4F46E5',
    this.createdAt,
    this.deletedAt,
  });

  final String id;
  final String name;
  final String iconKey;
  final String colorHex;
  final DateTime? createdAt;
  final DateTime? deletedAt;

  Map<String, dynamic> toMap() => {
        'name': name,
        'iconKey': iconKey,
        'colorHex': colorHex,
        'createdAt':
            createdAt != null ? Timestamp.fromDate(createdAt!) : FieldValue.serverTimestamp(),
        'deletedAt': deletedAt != null ? Timestamp.fromDate(deletedAt!) : null,
      };

  factory CategoryItem.fromMap(String id, Map<String, dynamic> map) =>
      CategoryItem(
        id: id,
        name: (map['name'] as String?) ?? 'ทั่วไป',
        iconKey: (map['iconKey'] as String?) ?? 'folder',
        colorHex: (map['colorHex'] as String?) ?? '#4F46E5',
        createdAt: parseDateTime(map['createdAt']),
        deletedAt: parseDateTime(map['deletedAt']),
      );
}

class SentenceToken {
  const SentenceToken({required this.text, required this.pos});

  final String text;
  final String pos;

  Map<String, dynamic> toMap() => {'text': text, 'pos': pos};

  factory SentenceToken.fromMap(Map<String, dynamic> map) => SentenceToken(
        text: (map['text'] as String?) ?? '',
        pos: (map['pos'] as String?) ?? 'other',
      );
}

class VocabCard {
  const VocabCard({
    required this.id,
    required this.term,
    required this.meaningTh,
    this.ipa = '',
    this.pos = 'noun',
    this.exampleEn = '',
    this.exampleTh = '',
    this.sentenceTokens = const [],
    required this.categoryId,
    this.isPinned = false,
    required this.fsrsCard,
    this.memoryLevel = 1,
    this.wrongCount = 0,
    this.createdAt,
    this.updatedAt,
    this.deletedAt,
  });

  final String id;
  final String term;
  final String meaningTh;
  final String ipa;
  final String pos;
  final String exampleEn;
  final String exampleTh;
  final List<SentenceToken> sentenceTokens;
  final String categoryId;
  final bool isPinned;
  final Map<String, dynamic> fsrsCard;
  final int memoryLevel;
  final int wrongCount;
  final DateTime? createdAt;
  final DateTime? updatedAt;
  final DateTime? deletedAt;

  bool get isDeleted => deletedAt != null;

  VocabCard copyWith({
    String? id,
    String? term,
    String? meaningTh,
    String? ipa,
    String? pos,
    String? exampleEn,
    String? exampleTh,
    List<SentenceToken>? sentenceTokens,
    String? categoryId,
    bool? isPinned,
    Map<String, dynamic>? fsrsCard,
    int? memoryLevel,
    int? wrongCount,
    DateTime? createdAt,
    DateTime? updatedAt,
    DateTime? deletedAt,
  }) =>
      VocabCard(
        id: id ?? this.id,
        term: term ?? this.term,
        meaningTh: meaningTh ?? this.meaningTh,
        ipa: ipa ?? this.ipa,
        pos: pos ?? this.pos,
        exampleEn: exampleEn ?? this.exampleEn,
        exampleTh: exampleTh ?? this.exampleTh,
        sentenceTokens: sentenceTokens ?? this.sentenceTokens,
        categoryId: categoryId ?? this.categoryId,
        isPinned: isPinned ?? this.isPinned,
        fsrsCard: fsrsCard ?? this.fsrsCard,
        memoryLevel: memoryLevel ?? this.memoryLevel,
        wrongCount: wrongCount ?? this.wrongCount,
        createdAt: createdAt ?? this.createdAt,
        updatedAt: updatedAt ?? this.updatedAt,
        deletedAt: deletedAt ?? this.deletedAt,
      );

  Map<String, dynamic> toMap() => {
        'term': term,
        'meaningTh': meaningTh,
        'ipa': ipa,
        'pos': pos,
        'exampleEn': exampleEn,
        'exampleTh': exampleTh,
        'sentenceTokens': sentenceTokens.map((t) => t.toMap()).toList(),
        'categoryId': categoryId,
        'isPinned': isPinned,
        'fsrsCard': fsrsCard,
        'memoryLevel': memoryLevel,
        'wrongCount': wrongCount,
        'createdAt':
            createdAt != null ? Timestamp.fromDate(createdAt!) : FieldValue.serverTimestamp(),
        'updatedAt':
            updatedAt != null ? Timestamp.fromDate(updatedAt!) : FieldValue.serverTimestamp(),
        'deletedAt': deletedAt != null ? Timestamp.fromDate(deletedAt!) : null,
      };

  factory VocabCard.fromMap(String id, Map<String, dynamic> map) {
    final rawTokens = map['sentenceTokens'];
    final tokens = rawTokens is List
        ? rawTokens
            .whereType<Map>()
            .map((e) => SentenceToken.fromMap(Map<String, dynamic>.from(e)))
            .toList()
        : const <SentenceToken>[];
    return VocabCard(
      id: id,
      term: (map['term'] as String?) ?? '',
      meaningTh: (map['meaningTh'] as String?) ?? '',
      ipa: (map['ipa'] as String?) ?? '',
      pos: (map['pos'] as String?) ?? 'noun',
      exampleEn: (map['exampleEn'] as String?) ?? '',
      exampleTh: (map['exampleTh'] as String?) ?? '',
      sentenceTokens: tokens,
      categoryId: (map['categoryId'] as String?) ?? 'general',
      isPinned: map['isPinned'] == true,
      fsrsCard: map['fsrsCard'] is Map
          ? Map<String, dynamic>.from(map['fsrsCard'] as Map)
          : const <String, dynamic>{},
      memoryLevel: ((map['memoryLevel'] as num?)?.toInt() ?? 1).clamp(1, 5),
      wrongCount: (map['wrongCount'] as num?)?.toInt() ?? 0,
      createdAt: parseDateTime(map['createdAt']),
      updatedAt: parseDateTime(map['updatedAt']),
      deletedAt: parseDateTime(map['deletedAt']),
    );
  }
}

class ReviewLogEntry {
  const ReviewLogEntry({
    required this.id,
    required this.wordId,
    required this.mode,
    required this.rating,
    required this.isCorrect,
    required this.durationMs,
    required this.reviewedAt,
  });

  final String id;
  final String wordId;
  final String mode;
  final int rating; // 1=Again, 2=Hard, 3=Good, 4=Easy
  final bool isCorrect;
  final int durationMs;
  final DateTime reviewedAt;

  Map<String, dynamic> toMap() => {
        'wordId': wordId,
        'mode': mode,
        'rating': rating,
        'isCorrect': isCorrect,
        'durationMs': durationMs,
        'reviewedAt': Timestamp.fromDate(reviewedAt.toUtc()),
      };

  factory ReviewLogEntry.fromMap(String id, Map<String, dynamic> map) =>
      ReviewLogEntry(
        id: id,
        wordId: (map['wordId'] as String?) ?? '',
        mode: (map['mode'] as String?) ?? 'flashcard',
        rating: ((map['rating'] as num?)?.toInt() ?? 3).clamp(1, 4),
        isCorrect: map['isCorrect'] == true,
        durationMs: (map['durationMs'] as num?)?.toInt() ?? 0,
        reviewedAt: parseDateTime(map['reviewedAt']) ?? DateTime.now().toUtc(),
      );
}

enum ShopCategory { theme, outfit, booster, honor }

class ShopItem {
  const ShopItem({
    required this.id,
    required this.nameTh,
    required this.descriptionTh,
    required this.category,
    required this.cost,
    required this.assetKey,
  });

  final String id;
  final String nameTh;
  final String descriptionTh;
  final ShopCategory category;
  final int cost;
  final String assetKey;
}

const List<ShopItem> kShopCatalog = [
  ShopItem(
    id: 'theme_midnight_aurora',
    nameTh: 'ธีม Midnight Aurora',
    descriptionTh: 'โทนสีกลางคืนแสงเหนือ คมชัดและสบายตาตามมาตรฐานการมองเห็น',
    category: ShopCategory.theme,
    cost: 150,
    assetKey: 'midnight_aurora',
  ),
  ShopItem(
    id: 'theme_sakura_study',
    nameTh: 'ธีม Sakura Study',
    descriptionTh: 'โทนชมพูซากุระละมุนตา เพิ่มบรรยากาศสดใสตอนอ่านคำศัพท์',
    category: ShopCategory.theme,
    cost: 150,
    assetKey: 'sakura_study',
  ),
  ShopItem(
    id: 'theme_matcha_zen',
    nameTh: 'ธีม Matcha Zen',
    descriptionTh: 'โทนเขียวมัทฉะสงบนิ่ง โฟกัสคำศัพท์ได้นานขึ้น',
    category: ShopCategory.theme,
    cost: 150,
    assetKey: 'matcha_zen',
  ),
  ShopItem(
    id: 'theme_ocean_breeze',
    nameTh: 'ธีม Ocean Breeze',
    descriptionTh: 'โทนสีฟ้ามหาสมุทรสดชื่น จัดคู่สีสะอาดตาเพื่อการอ่านที่ผ่อนคลาย',
    category: ShopCategory.theme,
    cost: 150,
    assetKey: 'ocean_breeze',
  ),
  ShopItem(
    id: 'theme_sunset_amber',
    nameTh: 'ธีม Sunset Amber',
    descriptionTh: 'โทนสีส้มอุ่นยามเย็น สร้างบรรยากาศอบอุ่นและมีชีวิตชีวาขณะฝึกจำ',
    category: ShopCategory.theme,
    cost: 150,
    assetKey: 'sunset_amber',
  ),
  ShopItem(
    id: 'theme_lavender_dream',
    nameTh: 'ธีม Lavender Dream',
    descriptionTh: 'โทนสีม่วงลาเวนเดอร์นุ่มนวล จัดสมดุลแสงสีสบายตาสำหรับการทบทวน',
    category: ShopCategory.theme,
    cost: 180,
    assetKey: 'lavender_dream',
  ),
  ShopItem(
    id: 'theme_cyber_slate',
    nameTh: 'ธีม Cyber Slate',
    descriptionTh: 'โหมดกลางคืนโทนฟ้าไซเบอร์ คมชัด ลดแสงจ้าสำหรับผู้เรียนช่วงค่ำ',
    category: ShopCategory.theme,
    cost: 200,
    assetKey: 'cyber_slate',
  ),
  ShopItem(
    id: 'theme_royal_espresso',
    nameTh: 'ธีม Royal Espresso',
    descriptionTh: 'โหมดกลางคืนโทนน้ำตาลทองสไตล์ห้องสมุด หรูหราและสบายตา',
    category: ShopCategory.theme,
    cost: 220,
    assetKey: 'royal_espresso',
  ),
  ShopItem(
    id: 'outfit_scholar',
    nameTh: 'หมวกบัณฑิต Lexi',
    descriptionTh: 'แต่งตัวน้อง Lexi ด้วยหมวกบัณฑิตสายวิชาการ',
    category: ShopCategory.outfit,
    cost: 100,
    assetKey: 'scholar',
  ),
  ShopItem(
    id: 'outfit_explorer',
    nameTh: 'ผ้าพันคอนักสำรวจ',
    descriptionTh: 'ชุดนักเดินทางพร้อมออกล่าคำศัพท์ทั่วโลก',
    category: ShopCategory.outfit,
    cost: 120,
    assetKey: 'explorer',
  ),
  ShopItem(
    id: 'outfit_astronaut',
    nameTh: 'หมวกนักบินอวกาศ',
    descriptionTh: 'ชุดหมวกนักบินอวกาศสำหรับตกแต่งตัวละคร Lexi',
    category: ShopCategory.outfit,
    cost: 200,
    assetKey: 'astronaut',
  ),
  ShopItem(
    id: 'booster_streak_shield',
    nameTh: 'โล่ป้องกันสตรีค (1 ครั้ง)',
    descriptionTh: 'ช่วยรักษาสถิติวันต่อเนื่องเมื่อติดธุระด่วน',
    category: ShopCategory.booster,
    cost: 80,
    assetKey: 'streak_shield',
  ),
  ShopItem(
    id: 'booster_hint_pack',
    nameTh: 'ตัวช่วยใบ้คำศัพท์ (5 ครั้ง)',
    descriptionTh: 'แสดงอักษรนำในโหมดสะกดคำและแบบทดสอบ',
    category: ShopCategory.booster,
    cost: 60,
    assetKey: 'hint_pack',
  ),
  ShopItem(
    id: 'honor_polyglot_star',
    nameTh: 'ตราดาวเกียรติยศ Lexi',
    descriptionTh: 'ตราเกียรติยศพิเศษประดับหน้าโปรไฟล์ผู้เรียนตัวจริง',
    category: ShopCategory.honor,
    cost: 250,
    assetKey: 'polyglot_star',
  ),
  ShopItem(
    id: 'honor_golden_laurel',
    nameTh: 'ช่อมะกอกทองคำ 28 วัน',
    descriptionTh: 'เกียรติยศสำหรับผู้มุ่งมั่นฝึกฝนความจำระยะยาว',
    category: ShopCategory.honor,
    cost: 300,
    assetKey: 'golden_laurel',
  ),
];

class QuestDay {
  const QuestDay({
    required this.dateKey,
    this.reviewsDone = 0,
    this.correctDone = 0,
    this.modesUsed = const [],
    this.claimedIds = const [],
  });

  final String dateKey;
  final int reviewsDone;
  final int correctDone;
  final List<String> modesUsed;
  final List<String> claimedIds;

  Map<String, dynamic> toMap() => {
        'reviewsDone': reviewsDone,
        'correctDone': correctDone,
        'modesUsed': modesUsed,
        'claimedIds': claimedIds,
      };

  factory QuestDay.fromMap(String dateKey, Map<String, dynamic>? map) {
    if (map == null) return QuestDay(dateKey: dateKey);
    return QuestDay(
      dateKey: dateKey,
      reviewsDone: (map['reviewsDone'] as num?)?.toInt() ?? 0,
      correctDone: (map['correctDone'] as num?)?.toInt() ?? 0,
      modesUsed: (map['modesUsed'] is List)
          ? (map['modesUsed'] as List).map((e) => e.toString()).toList()
          : const [],
      claimedIds: (map['claimedIds'] is List)
          ? (map['claimedIds'] as List).map((e) => e.toString()).toList()
          : const [],
    );
  }
}

class StarterPack {
  const StarterPack({
    required this.id,
    required this.name,
    required this.nameTh,
    required this.iconKey,
    required this.colorHex,
    required this.words,
  });

  final String id;
  final String name;
  final String nameTh;
  final String iconKey;
  final String colorHex;
  final List<Map<String, dynamic>> words;
}
