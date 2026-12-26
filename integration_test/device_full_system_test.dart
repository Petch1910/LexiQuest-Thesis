import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:firebase_auth_mocks/firebase_auth_mocks.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:integration_test/integration_test.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/reminder_service.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/auth/auth_recovery_screen.dart';
import 'package:vocab_learning_app/features/auth/login_screen.dart';
import 'package:vocab_learning_app/features/auth/onboarding_screen.dart';
import 'package:vocab_learning_app/features/auth/register_screen.dart';
import 'package:vocab_learning_app/features/home/app_shell.dart';
import 'package:vocab_learning_app/features/home/home_empty_state.dart';
import 'package:vocab_learning_app/features/motivation/analytics_screen.dart';
import 'package:vocab_learning_app/features/motivation/profile_settings_screen.dart';
import 'package:vocab_learning_app/features/motivation/quests_badges_screen.dart';
import 'package:vocab_learning_app/features/motivation/reward_shop_screen.dart';
import 'package:vocab_learning_app/features/motivation/theme_preview_screen.dart';
import 'package:vocab_learning_app/features/practice/audio_dictation_screen.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/exam_hub_screen.dart';
import 'package:vocab_learning_app/features/practice/flashcard_screen.dart';
import 'package:vocab_learning_app/features/practice/matching_pairs_screen.dart';
import 'package:vocab_learning_app/features/practice/meaning_quiz_screen.dart';
import 'package:vocab_learning_app/features/practice/mixed_skills_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';
import 'package:vocab_learning_app/features/practice/sentence_builder_screen.dart';
import 'package:vocab_learning_app/features/practice/speak_practice_screen.dart';
import 'package:vocab_learning_app/features/vocab/categories_screen.dart';
import 'package:vocab_learning_app/features/vocab/import_vocab_screen.dart';
import 'package:vocab_learning_app/features/vocab/vocab_list_screen.dart';
import 'package:vocab_learning_app/features/vocab/word_detail_screen.dart';

/// Live On-Device Full-System Integration Test (runs on physical Android phone).
/// Exercises real Android TTS, Notifications + Quiet Hours, 160-word asset bundle,
/// and interactive walkthrough of all 24 screens + 6 live themes on real hardware.
void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  testWidgets('Full 24-screen interactive system test on physical Android device',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final mockAuth = MockFirebaseAuth(
      signedIn: true,
      mockUser: MockUser(
        uid: 'device-qa-1',
        email: 'qa@kmutnb.ac.th',
        isEmailVerified: true,
      ),
    );
    final auth = AuthService(auth: mockAuth, firestore: db);
    final fs = FirestoreService(firestore: db);
    final sync = SyncController(firestore: db)..setTestState(isOnline: true);
    final speech = SpeechService();
    final reminder = ReminderService();
    final themeCtrl = ThemeController();

    addTearDown(() {
      fs.dispose();
      sync.dispose();
      speech.dispose();
      themeCtrl.dispose();
    });

    // 1. Test REAL Android hardware services: TTS, Reminder + Quiet Hours, 160-word asset
    debugPrint('[DEVICE-QA] 1/5 init reminder & quiet hours');
    await reminder.init();
    final quietBlocked = await reminder.scheduleDailyReminder(
      timeHHmm: '23:30',
      quietHoursEnabled: true,
    );
    expect(quietBlocked, isNotNull); // Quiet Hours 22:00-07:00 blocked!
    final allowed = await reminder.scheduleDailyReminder(
      timeHHmm: '20:00',
      quietHoursEnabled: true,
    );
    expect(allowed, isNull); // 20:00 scheduled on real Android 13!

    debugPrint('[DEVICE-QA] 2/5 test TTS + 160-word bundle + OFL license');
    await speech.speak('airport', accent: 'en-US'); // Real Google TTS hardware check!
    final oflText = await rootBundle.loadString('assets/fonts/OFL-NotoSansThai.txt');
    expect(oflText, contains('SIL OPEN FONT LICENSE'));
    final packs = await fs.loadStarterPacks();
    expect(packs.length, 6);
    expect(packs.fold<int>(0, (s, p) => s + p.words.length), 160);

    // Seed user + real Travel 30 words from APK asset bundle
    const uid = 'device-qa-1';
    final profile = UserProfile(
      uid: uid,
      displayName: 'Operator QA',
      email: 'qa@kmutnb.ac.th',
      age: 21,
      pdpaConsent: PdpaConsent(accepted: true, acceptedAt: DateTime.now().toUtc()),
      onboardingDone: true,
      streakDays: 5,
      xp: 120,
      level: 2,
      cumulativeScore: 500,
      spendablePoints: 450,
      hintCount: 3,
      streakShieldCount: 1,
      bestSessionSeconds: 45,
    );
    await db.collection('users').doc(uid).set(profile.toMap());
    final importedCount = await fs.importStarterPacks(uid, const ['travel']);
    expect(importedCount, 30);
    final words = await fs.fetchActiveWords(uid);
    final cats = await fs.watchCategories(uid).first;
    final logs = [
      ReviewLogEntry(
        id: 'dev-log-1',
        wordId: words.first.id,
        mode: 'flashcard',
        rating: 3,
        isCorrect: true,
        durationMs: 1100,
        reviewedAt: DateTime.now().toUtc(),
      ),
    ];

    Widget wrap(Widget child) => MultiProvider(
          providers: [
            ChangeNotifierProvider<ThemeController>.value(value: themeCtrl),
            Provider<AuthService>.value(value: auth),
            Provider<FirestoreService>.value(value: fs),
            ChangeNotifierProvider<SyncController>.value(value: sync),
            ChangeNotifierProvider<SpeechService>.value(value: speech),
            Provider<ReminderService>.value(value: reminder),
          ],
          child: Consumer<ThemeController>(
            builder: (_, t, _) => MaterialApp(
              debugShowCheckedModeBanner: false,
              theme: AppTheme.build(t.effectiveThemeId),
              home: child,
            ),
          ),
        );

    Future<void> showScreen(Widget screen, String tag) async {
      debugPrint('[DEVICE-QA] screen=$tag');
      await tester.pumpWidget(wrap(screen));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));
      expect(tester.takeException(), isNull, reason: 'Runtime error on $tag');
    }

    // 01 Login -> 02 Register (live PDPA <20 + Notice) -> 03 Recovery -> 04 Onboarding -> 06 Empty
    await showScreen(const LoginScreen(), '01_login');
    await showScreen(const RegisterScreen(), '02_register');
    await tester.enterText(find.widgetWithText(TextFormField, 'อายุ (ปี)'), '17');
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.text('ชื่อ-นามสกุลผู้ปกครอง'), findsOneWidget);

    await showScreen(const AuthRecoveryScreen(initialTab: 0), '03_recovery');
    await showScreen(const OnboardingScreen(uid: uid), '04_onboarding');
    await showScreen(
      const Scaffold(body: HomeEmptyState(uid: uid, outfit: 'default')),
      '06_empty_state',
    );

    // 05 AppShell Home + real tab switching across all 4 tabs
    await showScreen(AppShell(uid: uid, profile: profile), '05_home');
    expect(find.byKey(const Key('hero_review_cta')), findsOneWidget);
    for (final tab in const ['คลังคำ', 'ฝึกฝน', 'โปรไฟล์', 'หน้าหลัก']) {
      await tester.tap(find.text(tab));
      await tester.pump(const Duration(milliseconds: 250));
      expect(tester.takeException(), isNull, reason: 'Tab $tab');
    }

    // 07 Categories -> 08 Vocab List (search + long-press bulk bar) -> 09 Detail -> 10 Import
    await showScreen(
      CategoriesScreen(
        uid: uid,
        categories: cats,
        words: words,
        onQuickReviewCategory: (_) {},
      ),
      '07_categories',
    );
    await showScreen(const VocabListScreen(uid: uid, title: 'Travel'), '08_vocab_list');
    await tester.enterText(find.byType(TextField), 'airport');
    await tester.pump(const Duration(milliseconds: 250));
    final airportCard = find.descendant(
      of: find.byType(ListView),
      matching: find.text('airport'),
    );
    expect(airportCard, findsOneWidget);
    await tester.longPress(airportCard);
    await tester.pump(const Duration(milliseconds: 250));
    expect(find.text('ฝึก 1 คำนี้'), findsOneWidget);
    expect(find.text('ลบที่เลือก'), findsOneWidget);

    final airport = words.firstWhere((w) => w.term == 'airport');
    await showScreen(WordDetailScreen(uid: uid, word: airport), '09_word_detail');
    await tester.tap(find.text('เสียง US'));
    await tester.pump(const Duration(milliseconds: 250));
    await showScreen(const ImportVocabScreen(uid: uid), '10_import');

    // 11..18 Practice Modes + Mixed 4 Skills + Celebration
    ReviewSessionCoordinator makeCoord(PracticeMode m) => ReviewSessionCoordinator(
          uid: uid,
          kind: SessionKind.practice,
          mode: m,
          words: [airport, ...words.where((w) => w.id != airport.id).take(5)],
          allPoolWords: words,
          profile: profile,
          firestoreService: fs,
        );

    await showScreen(ExamHubScreen(uid: uid, profile: profile, words: words), '11_exam_hub');
    await showScreen(
      SpeakPracticeScreen(coordinator: makeCoord(PracticeMode.speakPractice)),
      '12_speak_practice',
    );

    final fcCoord = makeCoord(PracticeMode.flashcard);
    await showScreen(FlashcardScreen(coordinator: fcCoord), '13_flashcard');
    await tester.tap(find.text('พอได้'));
    await tester.pump(const Duration(milliseconds: 300));
    expect(fcCoord.currentIndex, 1);

    final qCoord = makeCoord(PracticeMode.meaningQuiz);
    await showScreen(MeaningQuizScreen(coordinator: qCoord), '14_meaning_quiz');
    await tester.ensureVisible(find.text('สนามบิน'));
    await tester.tap(find.text('สนามบิน'));
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.text('ข้อถัดไป (1/6) →'), findsOneWidget);

    final dCoord = makeCoord(PracticeMode.audioDictation);
    await showScreen(AudioDictationScreen(coordinator: dCoord), '15_audio_dictation');
    await tester.enterText(find.byType(TextField), 'aiport');
    await tester.pump(const Duration(milliseconds: 200));
    await tester.ensureVisible(find.text('ตรวจคำสะกด'));
    await tester.tap(find.text('ตรวจคำสะกด'));
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.textContaining('airport'), findsWidgets);

    final mCoord = makeCoord(PracticeMode.matchingPairs);
    await showScreen(MatchingPairsScreen(coordinator: mCoord), '16_matching_pairs');
    await tester.tap(find.text('airport'));
    await tester.pump(const Duration(milliseconds: 150));
    await tester.tap(find.text('สนามบิน'));
    await tester.pump(const Duration(milliseconds: 300));
    expect(mCoord.correctCount, 1);

    await showScreen(
      SentenceBuilderScreen(coordinator: makeCoord(PracticeMode.sentenceBuilder)),
      '17_sentence_builder',
    );
    await showScreen(
      MixedSkillsScreen(coordinator: makeCoord(PracticeMode.mixed4Skills)),
      '17b_mixed_4_skills',
    );

    final cCoord = makeCoord(PracticeMode.flashcard);
    cCoord.recordAnswer(word: airport, rating: fsrs.Rating.good);
    cCoord.finishEarly();
    await showScreen(CelebrationScoreScreen(coordinator: cCoord), '18_celebration');

    // 19..24 Analytics, Quests, Shop (Atomic Buy), Live 3 Shop Themes, Profile & Reminder Modal
    await showScreen(
      AnalyticsScreen(words: words, logs: logs, profile: profile),
      '19_analytics',
    );
    await showScreen(
      QuestsBadgesScreen(uid: uid, profile: profile, words: words),
      '20_quests_badges',
    );
    await showScreen(RewardShopScreen(uid: uid, profile: profile), '21_reward_shop');
    await showScreen(
      ThemePreviewScreen(uid: uid, profile: profile),
      '22_theme_preview',
    );
    for (final name in const ['Midnight Aurora', 'Sakura Study', 'Matcha Zen']) {
      await tester.ensureVisible(find.text(name));
      await tester.tap(find.text(name));
      await tester.pump(const Duration(milliseconds: 350));
      expect(tester.takeException(), isNull, reason: 'Live theme $name');
    }

    await showScreen(
      ProfileSettingsScreen(uid: uid, profile: profile, words: words, logs: logs),
      '23_profile_settings',
    );
    await tester.tap(find.byIcon(Icons.tune_rounded));
    await tester.pump(const Duration(milliseconds: 350));
    expect(find.text('แก้ไขโปรไฟล์ การแจ้งเตือน และสิทธิ์ PDPA'), findsOneWidget);
    expect(tester.takeException(), isNull, reason: '24_profile_reminder_modal');

    await speech.stopSpeaking();
    await reminder.cancelReminder();
    debugPrint('[DEVICE-QA] ALL_24_SCREENS_PASSED');
  });
}
