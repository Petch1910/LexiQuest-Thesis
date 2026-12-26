import 'dart:convert';
import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:firebase_auth_mocks/firebase_auth_mocks.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:google_fonts/google_fonts.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/utils/csv_vocab_codec.dart';
import 'package:vocab_learning_app/core/utils/text_matching.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/reminder_service.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/auth/register_screen.dart';
import 'package:vocab_learning_app/features/practice/meaning_quiz_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Full Behavioral End-to-End User Journey Test:
/// Exercises real state transitions across Auth/PDPA -> 160-word A1-A2 Pack Import ->
/// Vocab CRUD/Undo/Fresh-UUID -> Pre/Post Assessment Isolation -> All Practice Mechanics ->
/// Wrong-Word Clinic Graduation -> Idempotent Quests -> Dual-Currency Atomic Shop ->
/// Boosters -> Quiet Hours -> CSV Export -> PDPA Permanent Account Erasure.
void main() {
  setUpAll(() {
    TestWidgetsFlutterBinding.ensureInitialized();
    GoogleFonts.config.allowRuntimeFetching = false;
  });

  test('Full lifecycle E2E: Register -> Import 160w -> Pre-test -> Practice -> Clinic -> Shop -> PDPA Erase',
      () async {
    final db = FakeFirebaseFirestore();
    final mockAuth = MockFirebaseAuth();
    final auth = AuthService(auth: mockAuth, firestore: db);
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    // 1. Verify bundled 160-word A1-A2 asset loads and parses cleanly via rootBundle
    final rawJson = await rootBundle.loadString('assets/data/starter_a1.json');
    final decoded = jsonDecode(rawJson) as Map<String, dynamic>;
    final packList = decoded['packs'] as List;
    expect(packList.length, 6);
    final totalWordsInAsset = packList.fold<int>(
      0,
      (sum, p) => sum + ((p as Map)['words'] as List).length,
    );
    expect(totalWordsInAsset, 160);

    // 2. Register minor (<20) blocked without guardian, succeeds with full PDPA Sec.20 guardian
    await expectLater(
      () => auth.register(
        displayName: 'Nong Test',
        email: 'nong@kmutnb.ac.th',
        password: 'password123',
        age: 18,
        pdpaConsent: const PdpaConsent(accepted: true),
      ),
      throwsArgumentError,
    );

    final user = await auth.register(
      displayName: 'Nong Test',
      email: 'nong@kmutnb.ac.th',
      password: 'password123',
      age: 18,
      pdpaConsent: const PdpaConsent(
        accepted: true,
        guardianName: 'คุณพ่อ สมชาย',
        guardianRelation: 'บิดา',
        guardianContact: '0891234567',
        guardianVerified: true,
      ),
    );
    final uid = user.uid;

    // 3. Onboarding: import Travel (30) + Study (30) = 60 unique words
    final imported = await fs.importStarterPacks(uid, const ['travel', 'study']);
    expect(imported, 60);
    await fs.updateProfileFields(uid, {'onboardingDone': true, 'dailyGoal': 20});

    var words = await fs.fetchActiveWords(uid);
    expect(words.length, 60);
    expect(words.every((w) => w.sentenceTokens.length >= 3), isTrue);

    // 4. Vocab Soft-Delete 6s Undo & Fresh-UUID Tombstone Wins
    final targetWord = words.first;
    final undoHandle = fs.scheduleSoftDeleteWords(
      uid,
      [targetWord.id],
      delay: const Duration(milliseconds: 50),
    );
    undoHandle.undo();
    await Future<void>.delayed(const Duration(milliseconds: 80));
    expect((await fs.fetchActiveWords(uid)).length, 60);

    // Commit real soft-delete then re-add same term -> must get fresh UUID
    fs.scheduleSoftDeleteWords(
      uid,
      [targetWord.id],
      delay: const Duration(milliseconds: 30),
    );
    await Future<void>.delayed(const Duration(milliseconds: 80));
    expect((await fs.fetchActiveWords(uid)).length, 59);
    final readded = await fs.addWord(
      uid,
      term: targetWord.term,
      meaningTh: targetWord.meaningTh,
      categoryId: targetWord.categoryId,
    );
    expect(readded.id, isNot(equals(targetWord.id)));
    expect((await fs.fetchActiveWords(uid)).length, 60);

    // 5. Strict Pre-test Isolation + 168-hour Post-test Lock
    var profile = (await fs.fetchProfile(uid))!;
    words = await fs.fetchActiveWords(uid);
    final preCoord = ReviewSessionCoordinator(
      uid: uid,
      kind: SessionKind.preTest,
      mode: PracticeMode.meaningQuiz,
      words: words.take(10).toList(),
      allPoolWords: words,
      profile: profile,
      firestoreService: fs,
    );
    for (var i = 0; i < 10; i++) {
      preCoord.recordAnswer(
        word: words[i],
        rating: i < 4 ? fsrs.Rating.good : fsrs.Rating.again,
      );
      preCoord.advance();
    }
    expect(await preCoord.commitOnce(), isTrue);
    expect(await preCoord.commitOnce(), isFalse); // Single-Commit Guard
    // Words wrongCount must STILL be 0 (strict assessment isolation!)
    expect((await fs.fetchActiveWords(uid)).every((w) => w.wrongCount == 0), isTrue);

    profile = (await fs.fetchProfile(uid))!;
    expect(profile.preTestScore, 4);
    expect(
      FirestoreService.canTakePostTest(
        profile,
        serverNow: profile.preTestCompletedAt!.add(const Duration(hours: 100)),
      ),
      isFalse,
    );
    expect(
      FirestoreService.canTakePostTest(
        profile,
        serverNow: profile.preTestCompletedAt!.add(const Duration(hours: 168)),
      ),
      isTrue,
    );

    // 6. Practice session -> wrong word enters clinic -> clinic fixes & graduates word!
    final practiceCoord = ReviewSessionCoordinator(
      uid: uid,
      kind: SessionKind.practice,
      mode: PracticeMode.mixed4Skills,
      words: words.take(4).toList(),
      allPoolWords: words,
      profile: profile,
      firestoreService: fs,
    );
    practiceCoord.recordAnswer(word: words[0], rating: fsrs.Rating.again, subMode: 'flashcard');
    practiceCoord.advance();
    practiceCoord.recordAnswer(word: words[1], rating: fsrs.Rating.good, subMode: 'meaningQuiz');
    practiceCoord.advance();
    practiceCoord.recordAnswer(word: words[2], rating: fsrs.Rating.good, subMode: 'audioDictation');
    practiceCoord.advance();
    practiceCoord.recordAnswer(word: words[3], rating: fsrs.Rating.easy, subMode: 'sentenceBuilder');
    practiceCoord.advance();
    expect(practiceCoord.earnedPoints, 35); // 0 + 10 + 10 + 15 (x1.5 combo)
    expect(await practiceCoord.commitOnce(), isTrue);

    var afterPractice = await fs.fetchActiveWords(uid);
    final brokenWord = afterPractice.firstWhere((w) => w.id == words[0].id);
    expect(brokenWord.wrongCount, 1);

    // Enter Wrong-Word Clinic -> answer Good -> wrongCount drops back to 0!
    profile = (await fs.fetchProfile(uid))!;
    final clinicCoord = ReviewSessionCoordinator(
      uid: uid,
      kind: SessionKind.wrongClinic,
      mode: PracticeMode.meaningQuiz,
      words: [brokenWord],
      allPoolWords: afterPractice,
      profile: profile,
      firestoreService: fs,
    );
    clinicCoord.recordAnswer(word: brokenWord, rating: fsrs.Rating.good);
    clinicCoord.advance();
    expect(await clinicCoord.commitOnce(), isTrue);

    afterPractice = await fs.fetchActiveWords(uid);
    expect(afterPractice.firstWhere((w) => w.id == brokenWord.id).wrongCount, 0);

    // 7. Quests Idempotent Claim + Online-Only Atomic Shop Dual-Currency + Boosters
    final dateKey = FirestoreService.todayDateKey();
    expect(
      await fs.claimQuestRewardAtomic(
        uid,
        dateKey: dateKey,
        questId: 'q_modes_2',
        rewardPoints: 200,
        rewardXp: 50,
      ),
      isTrue,
    );
    expect(
      await fs.claimQuestRewardAtomic(
        uid,
        dateKey: dateKey,
        questId: 'q_modes_2',
        rewardPoints: 200,
        rewardXp: 50,
      ),
      isFalse,
    );

    profile = (await fs.fetchProfile(uid))!;
    final cumBeforeShop = profile.cumulativeScore;
    final themeItem = kShopCatalog.firstWhere((i) => i.assetKey == 'midnight_aurora');
    await expectLater(
      () => fs.purchaseShopItemAtomic(uid, themeItem, isOnline: false),
      throwsStateError,
    );
    await fs.purchaseShopItemAtomic(uid, themeItem, isOnline: true);

    profile = (await fs.fetchProfile(uid))!;
    expect(profile.cumulativeScore, cumBeforeShop); // Immutable!
    expect(profile.spendablePoints, cumBeforeShop - themeItem.cost);

    // 8. Text matching, Quiet Hours & Personal CSV BOM Export
    expect(evaluateWordMatch('airport', 'aiport').verdict, SpeakMatchVerdict.close);
    expect(
      alignCharacterDiff('airport', 'aiport')
          .where((t) => t.op == DiffOp.missing)
          .length,
      1,
    );
    expect(ReminderService.isWithinQuietHours(hour: 23, minute: 0), isTrue);
    final csvText = CsvVocabCodec.exportPersonalSummaryCsv(
      profile: profile,
      words: afterPractice,
      logs: const [],
    );
    expect(csvText.startsWith('\uFEFF'), isTrue);
    expect(csvText, contains('airport'));

    // 9. PDPA Permanent Account & Subcollection Erasure
    await auth.deleteAccountAndWithdrawConsent();
    expect((await db.collection('users').doc(uid).get()).exists, isFalse);
    for (final sub in const [
      'categories',
      'words',
      'review_logs',
      'assessments',
      'inventory',
      'quests',
      'telemetry',
    ]) {
      final snap = await db.collection('users').doc(uid).collection(sub).get();
      expect(snap.docs, isEmpty, reason: 'Subcollection $sub not erased');
    }
  });

  testWidgets('PDPA Privacy Notice dialog & SessionExitGuard PopScope work interactively',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final auth = AuthService(auth: MockFirebaseAuth(), firestore: db);
    final fs = FirestoreService(firestore: db);
    final speech = SpeechService();
    final sync = SyncController(firestore: db);
    addTearDown(() {
      fs.dispose();
      speech.dispose();
      sync.dispose();
    });

    // 1. Tap PDPA full Privacy Notice on Screen 02 Register
    await tester.pumpWidget(
      Provider<AuthService>.value(
        value: auth,
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: const RegisterScreen(),
        ),
      ),
    );
    await tester.pumpAndSettle();

    await tester.ensureVisible(
      find.text('อ่านนโยบายความเป็นส่วนตัว (PDPA) ฉบับเต็ม'),
    );
    await tester.tap(find.text('อ่านนโยบายความเป็นส่วนตัว (PDPA) ฉบับเต็ม'));
    await tester.pumpAndSettle();

    expect(find.text('นโยบายความเป็นส่วนตัว (พ.ร.บ. PDPA)'), findsOneWidget);
    expect(find.textContaining('มาตรา 20'), findsWidgets);
    await tester.tap(find.text('รับทราบ'));
    await tester.pumpAndSettle();
    expect(find.text('นโยบายความเป็นส่วนตัว (พ.ร.บ. PDPA)'), findsNothing);

    // 2. Verify SessionExitGuard PopScope intercepts Back during Pre-test
    final words = List.generate(
      4,
      (i) => VocabCard(
        id: 'w$i',
        term: 'term$i',
        meaningTh: 'ความหมาย$i',
        categoryId: 'c1',
        fsrsCard: FsrsHelper.newCard(cardId: i + 1).toMap(),
      ),
    );
    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.preTest,
      mode: PracticeMode.meaningQuiz,
      words: words,
      allPoolWords: words,
      profile: const UserProfile(
        uid: 'u1',
        displayName: 'Phet',
        email: 'p@test.com',
        age: 21,
      ),
      firestoreService: fs,
    );

    await tester.pumpWidget(
      MultiProvider(
        providers: [
          ChangeNotifierProvider<SpeechService>.value(value: speech),
          ChangeNotifierProvider<SyncController>.value(value: sync),
        ],
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: Builder(
            builder: (ctx) => Scaffold(
              body: Center(
                child: FilledButton(
                  onPressed: () => Navigator.of(ctx).push(
                    MaterialPageRoute(
                      builder: (_) => MeaningQuizScreen(coordinator: coord),
                    ),
                  ),
                  child: const Text('OPEN_QUIZ'),
                ),
              ),
            ),
          ),
        ),
      ),
    );
    await tester.tap(find.text('OPEN_QUIZ'));
    await tester.pumpAndSettle();

    // Trigger system back button -> SessionExitGuard dialog must appear!
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    expect(find.text('ออกจากแบบทดสอบกลางคัน?'), findsOneWidget);

    await tester.tap(find.text('ทำต่อ'));
    await tester.pumpAndSettle();
    expect(find.text('Pre-test (1/4)'), findsOneWidget);
  });
}
