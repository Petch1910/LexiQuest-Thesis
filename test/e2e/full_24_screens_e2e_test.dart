import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:firebase_auth_mocks/firebase_auth_mocks.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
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

/// Full 24-Screen Interactive E2E Walkthrough on a real 360x800 phone viewport.
/// Verifies zero RenderFlex overflows, zero exceptions, and live state wiring across every screen 01..24.
void main() {
  testWidgets('All 24 screens + MixedSkills render and function cleanly on 360x800',
      (tester) async {
    tester.view.physicalSize = const Size(360, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(() {
      tester.view.resetPhysicalSize();
      tester.view.resetDevicePixelRatio();
    });

    final db = FakeFirebaseFirestore();
    final mockAuth = MockFirebaseAuth(
      signedIn: true,
      mockUser: MockUser(
        uid: 'e2e-u1',
        email: 'operator@kmutnb.ac.th',
        isEmailVerified: true,
      ),
    );
    final authService = AuthService(auth: mockAuth, firestore: db);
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

    // Seed Firestore user + category + 6 words + 2 review logs
    final profile = UserProfile(
      uid: 'e2e-u1',
      displayName: 'Operator',
      email: 'operator@kmutnb.ac.th',
      age: 21,
      pdpaConsent: PdpaConsent(accepted: true, acceptedAt: DateTime.now().toUtc()),
      onboardingDone: true,
      streakDays: 5,
      xp: 140,
      level: 2,
      cumulativeScore: 500,
      spendablePoints: 400,
      hintCount: 3,
      streakShieldCount: 1,
      bestSessionSeconds: 45,
    );
    await db.collection('users').doc('e2e-u1').set(profile.toMap());
    final catId = await fs.upsertCategory(
      'e2e-u1',
      name: 'Travel',
      iconKey: 'flight',
      colorHex: '#4F46E5',
    );
    final seededWords = <VocabCard>[
      await fs.addWord('e2e-u1',
          term: 'airport',
          meaningTh: 'สนามบิน',
          ipa: '/ˈeə.pɔːt/',
          exampleEn: 'We arrive at the airport early',
          exampleTh: 'เรามาถึงสนามบินแต่เช้า',
          sentenceTokens: const [
            SentenceToken(text: 'We', pos: 'other'),
            SentenceToken(text: 'arrive', pos: 'verb'),
            SentenceToken(text: 'at', pos: 'prep'),
            SentenceToken(text: 'the', pos: 'other'),
            SentenceToken(text: 'airport', pos: 'noun'),
          ],
          categoryId: catId),
      await fs.addWord('e2e-u1',
          term: 'neighborhood',
          meaningTh: 'ย่านที่อยู่อาศัย',
          ipa: '/ˈneɪ.bə.hʊd/',
          categoryId: catId),
      await fs.addWord('e2e-u1',
          term: 'passport', meaningTh: 'หนังสือเดินทาง', categoryId: catId),
      await fs.addWord('e2e-u1',
          term: 'ticket', meaningTh: 'ตั๋วโดยสาร', categoryId: catId),
      await fs.addWord('e2e-u1',
          term: 'luggage', meaningTh: 'กระเป๋าเดินทาง', categoryId: catId),
      await fs.addWord('e2e-u1',
          term: 'hotel', meaningTh: 'โรงแรม', categoryId: catId),
    ];
    final logs = [
      ReviewLogEntry(
        id: 'log1',
        wordId: seededWords.first.id,
        mode: 'flashcard',
        rating: 3,
        isCorrect: true,
        durationMs: 1200,
        reviewedAt: DateTime.now().toUtc(),
      ),
    ];

    Widget wrap(Widget child) => MultiProvider(
          providers: [
            ChangeNotifierProvider<ThemeController>.value(value: themeCtrl),
            Provider<AuthService>.value(value: authService),
            Provider<FirestoreService>.value(value: fs),
            ChangeNotifierProvider<SyncController>.value(value: sync),
            ChangeNotifierProvider<SpeechService>.value(value: speech),
            Provider<ReminderService>.value(value: reminder),
          ],
          child: Consumer<ThemeController>(
            builder: (_, t, _) => MaterialApp(
              theme: AppTheme.build(t.effectiveThemeId),
              home: child,
            ),
          ),
        );

    final failures = <String>[];
    Future<void> pumpAndVerifyNoErrors(Widget screen, String tag) async {
      await tester.pumpWidget(wrap(screen));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));
      final ex = tester.takeException();
      if (ex != null) failures.add('$tag -> $ex');
    }

    // 01 Login -> 02 Register -> 03 Recovery -> 04 Onboarding -> 06 Empty State
    await pumpAndVerifyNoErrors(const LoginScreen(), '01_login');
    await pumpAndVerifyNoErrors(const RegisterScreen(), '02_register');
    await pumpAndVerifyNoErrors(const AuthRecoveryScreen(initialTab: 0), '03_recovery');
    await pumpAndVerifyNoErrors(const OnboardingScreen(uid: 'e2e-u1'), '04_onboarding');
    await pumpAndVerifyNoErrors(
      const Scaffold(body: HomeEmptyState(uid: 'e2e-u1', outfit: 'default')),
      '06_empty_state',
    );

    // 05 AppShell (Home + switch all 4 tabs: Home -> Vocab -> Exam Hub -> Profile)
    await pumpAndVerifyNoErrors(
      AppShell(uid: 'e2e-u1', profile: profile),
      '05_app_shell_home',
    );
    expect(find.byKey(const Key('hero_review_cta')), findsOneWidget);

    void checkErr(String tag) {
      final ex = tester.takeException();
      if (ex != null) failures.add('$tag -> $ex');
    }

    await tester.tap(find.text('คลังคำ'));
    await tester.pumpAndSettle();
    checkErr('07_categories tab');

    await tester.tap(find.text('ฝึกฝน'));
    await tester.pumpAndSettle();
    checkErr('11_exam_hub tab');

    await tester.tap(find.text('โปรไฟล์'));
    await tester.pumpAndSettle();
    checkErr('23_profile tab');

    // 07, 08, 09, 10 Vocab screens
    await pumpAndVerifyNoErrors(
      CategoriesScreen(
        uid: 'e2e-u1',
        categories: [CategoryItem(id: catId, name: 'Travel')],
        words: seededWords,
        onQuickReviewCategory: (_) {},
      ),
      '07_categories',
    );
    await pumpAndVerifyNoErrors(
      const VocabListScreen(uid: 'e2e-u1', title: 'Travel'),
      '08_vocab_list',
    );
    await pumpAndVerifyNoErrors(
      WordDetailScreen(uid: 'e2e-u1', word: seededWords.first),
      '09_word_detail',
    );
    await pumpAndVerifyNoErrors(
      const ImportVocabScreen(uid: 'e2e-u1'),
      '10_4way_import',
    );

    // 11..18 Practice & Celebration
    ReviewSessionCoordinator makeCoord(PracticeMode m) => ReviewSessionCoordinator(
          uid: 'e2e-u1',
          kind: SessionKind.practice,
          mode: m,
          words: seededWords,
          allPoolWords: seededWords,
          profile: profile,
          firestoreService: fs,
        );

    await pumpAndVerifyNoErrors(
      ExamHubScreen(uid: 'e2e-u1', profile: profile, words: seededWords),
      '11_exam_hub',
    );
    await pumpAndVerifyNoErrors(
      SpeakPracticeScreen(coordinator: makeCoord(PracticeMode.speakPractice)),
      '12_speak_practice',
    );
    await pumpAndVerifyNoErrors(
      FlashcardScreen(coordinator: makeCoord(PracticeMode.flashcard)),
      '13_flashcard',
    );
    await pumpAndVerifyNoErrors(
      MeaningQuizScreen(coordinator: makeCoord(PracticeMode.meaningQuiz)),
      '14_meaning_quiz',
    );
    await pumpAndVerifyNoErrors(
      AudioDictationScreen(coordinator: makeCoord(PracticeMode.audioDictation)),
      '15_audio_dictation',
    );
    await pumpAndVerifyNoErrors(
      MatchingPairsScreen(coordinator: makeCoord(PracticeMode.matchingPairs)),
      '16_matching_pairs',
    );
    await pumpAndVerifyNoErrors(
      SentenceBuilderScreen(coordinator: makeCoord(PracticeMode.sentenceBuilder)),
      '17_sentence_builder',
    );
    await pumpAndVerifyNoErrors(
      MixedSkillsScreen(coordinator: makeCoord(PracticeMode.mixed4Skills)),
      '17b_mixed_4_skills',
    );
    final celebCoord = makeCoord(PracticeMode.flashcard);
    await pumpAndVerifyNoErrors(
      CelebrationScoreScreen(coordinator: celebCoord),
      '18_celebration_score',
    );

    // 19..24 Motivation, Shop, Live 6-Theme Preview, Profile & Reminder Modal
    await pumpAndVerifyNoErrors(
      AnalyticsScreen(words: seededWords, logs: logs, profile: profile),
      '19_analytics',
    );
    await pumpAndVerifyNoErrors(
      QuestsBadgesScreen(uid: 'e2e-u1', profile: profile, words: seededWords),
      '20_quests_badges',
    );
    await pumpAndVerifyNoErrors(
      RewardShopScreen(uid: 'e2e-u1', profile: profile),
      '21_reward_shop',
    );
    await pumpAndVerifyNoErrors(
      ThemePreviewScreen(uid: 'e2e-u1', profile: profile),
      '22_theme_preview',
    );

    // Switch live across all 8 shop themes on Screen 22 with 0 exceptions/overflows
    for (final label in const [
      'Midnight Aurora',
      'Sakura Study',
      'Matcha Zen',
      'Ocean Breeze',
      'Sunset Amber',
      'Lavender Dream',
      'Cyber Slate',
      'Royal Espresso',
    ]) {
      await tester.scrollUntilVisible(
        find.text(label),
        200,
        scrollable: find.byType(Scrollable).first,
      );
      await tester.tap(find.text(label));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull, reason: 'Theme preview $label');
    }

    await pumpAndVerifyNoErrors(
      ProfileSettingsScreen(
        uid: 'e2e-u1',
        profile: profile,
        words: seededWords,
        logs: logs,
      ),
      '23_profile_settings',
    );

    // Open Screen 24 Modal from Profile Settings
    await tester.tap(find.byIcon(Icons.tune_rounded));
    await tester.pumpAndSettle();
    expect(find.text('แก้ไขโปรไฟล์ การแจ้งเตือน และสิทธิ์ PDPA'), findsOneWidget);
    expect(tester.takeException(), isNull, reason: '24_profile_reminder_modal');

    // Quick sanity on FSRS card loaded cleanly
    expect(FsrsHelper.memoryLevelFromCard(FsrsHelper.newCard()), 1);
    expect(failures, isEmpty, reason: failures.join('\n'));
  });
}
