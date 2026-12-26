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
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/auth/auth_recovery_screen.dart';
import 'package:vocab_learning_app/features/auth/register_screen.dart';
import 'package:vocab_learning_app/features/motivation/quests_badges_screen.dart';
import 'package:vocab_learning_app/features/motivation/reward_shop_screen.dart';
import 'package:vocab_learning_app/features/practice/mixed_skills_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';
import 'package:vocab_learning_app/features/vocab/vocab_list_screen.dart';

void main() {
  testWidgets('Screen 02 Register shows PDPA <20 guardian card and blocks submit',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final auth = AuthService(auth: MockFirebaseAuth(), firestore: db);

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

    // Default age is 20 -> guardian card hidden
    expect(find.textContaining('ผู้ปกครอง'), findsOneWidget); // helperText only
    expect(find.text('ชื่อ-นามสกุลผู้ปกครอง'), findsNothing);

    // Change age to 17 -> guardian section appears
    final ageField = find.widgetWithText(TextFormField, 'อายุ (ปี)');
    await tester.enterText(ageField, '17');
    await tester.pumpAndSettle();

    expect(find.text('ชื่อ-นามสกุลผู้ปกครอง'), findsOneWidget);
    final submitBtn = tester.widget<FilledButton>(find.byType(FilledButton));
    expect(submitBtn.onPressed, isNull);
  });

  testWidgets('Screen 03 AuthRecovery shows verify/reset tabs and check status CTA',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final auth = AuthService(
      auth: MockFirebaseAuth(
        signedIn: true,
        mockUser: MockUser(uid: 'u1', email: 'test@kmutnb.ac.th'),
      ),
      firestore: db,
    );

    await tester.pumpWidget(
      Provider<AuthService>.value(
        value: auth,
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: const AuthRecoveryScreen(initialTab: 0),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.text('ยืนยันอีเมล'), findsOneWidget);
    expect(find.text('รีเซ็ตรหัสผ่าน'), findsOneWidget);
    expect(find.text('ฉันยืนยันอีเมลแล้ว • ตรวจสอบสถานะ'), findsOneWidget);
  });

  testWidgets('Screen 08 VocabList supports top search empty state & long-press bulk select',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    await fs.addWord('u1', term: 'airport', meaningTh: 'สนามบิน', categoryId: 'c1');
    await fs.addWord('u1', term: 'coffee', meaningTh: 'กาแฟ', categoryId: 'c1');

    await tester.pumpWidget(
      Provider<FirestoreService>.value(
        value: fs,
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: const VocabListScreen(uid: 'u1', title: 'คำศัพท์'),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.text('airport'), findsOneWidget);
    expect(find.text('coffee'), findsOneWidget);

    // Search non-existent word -> Search Empty State
    await tester.enterText(find.byType(TextField), 'zzzzzz');
    await tester.pumpAndSettle();
    expect(find.textContaining('ไม่พบคำศัพท์'), findsOneWidget);

    // Clear search & long-press to enter bulk select
    await tester.enterText(find.byType(TextField), '');
    await tester.pumpAndSettle();
    await tester.longPress(find.text('airport'));
    await tester.pumpAndSettle();
    expect(find.text('ฝึก 1 คำนี้'), findsOneWidget);
    expect(find.text('ลบที่เลือก'), findsOneWidget);
  });

  testWidgets('Screen 21 RewardShop renders all 5 filters incl. เกียรติยศ & blocks offline buy',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final sync = SyncController(firestore: db);
    sync.setTestState(isOnline: false);
    final theme = ThemeController();
    addTearDown(() {
      fs.dispose();
      sync.dispose();
      theme.dispose();
    });

    const profile = UserProfile(
      uid: 'u1',
      displayName: 'Phet',
      email: 'p@test.com',
      age: 21,
      spendablePoints: 500,
      cumulativeScore: 500,
    );

    await tester.pumpWidget(
      MultiProvider(
        providers: [
          Provider<FirestoreService>.value(value: fs),
          ChangeNotifierProvider<SyncController>.value(value: sync),
          ChangeNotifierProvider<ThemeController>.value(value: theme),
        ],
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: const RewardShopScreen(uid: 'u1', profile: profile),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.text('ทั้งหมด'), findsOneWidget);
    expect(find.text('ธีม'), findsOneWidget);
    expect(find.text('ชุด Lexi'), findsOneWidget);
    expect(find.text('ตัวช่วย'), findsOneWidget);
    expect(find.text('เกียรติยศ ⭐'), findsOneWidget);
    expect(find.textContaining('กรุณาเชื่อมต่ออินเทอร์เน็ต'), findsOneWidget);

    // Buy buttons must be disabled offline
    final buttons = tester.widgetList<FilledButton>(find.byType(FilledButton));
    expect(buttons.every((b) => b.onPressed == null), isTrue);
  });

  testWidgets('MixedSkillsScreen rotates from Flashcard to Meaning Quiz',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final speech = SpeechService();
    addTearDown(() {
      fs.dispose();
      speech.dispose();
    });

    final words = [
      VocabCard(
        id: 'w1',
        term: 'airport',
        meaningTh: 'สนามบิน',
        categoryId: 'c1',
        fsrsCard: FsrsHelper.newCard(cardId: 1).toMap(),
      ),
      VocabCard(
        id: 'w2',
        term: 'ticket',
        meaningTh: 'ตั๋วโดยสาร',
        categoryId: 'c1',
        fsrsCard: FsrsHelper.newCard(cardId: 2).toMap(),
      ),
      VocabCard(
        id: 'w3',
        term: 'hotel',
        meaningTh: 'โรงแรม',
        categoryId: 'c1',
        fsrsCard: FsrsHelper.newCard(cardId: 3).toMap(),
      ),
      VocabCard(
        id: 'w4',
        term: 'coffee',
        meaningTh: 'กาแฟ',
        categoryId: 'c1',
        fsrsCard: FsrsHelper.newCard(cardId: 4).toMap(),
      ),
    ];

    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.mixed4Skills,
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
      ChangeNotifierProvider<SpeechService>.value(
        value: speech,
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: MixedSkillsScreen(coordinator: coord),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.textContaining('แฟลชการ์ด'), findsOneWidget);
    await tester.tap(find.text('พอได้'));
    await tester.pumpAndSettle();

    expect(find.textContaining('ทดสอบความหมาย'), findsOneWidget);
    expect(coord.currentIndex, 1);
  });

  test('Booster streak_shield preserves streak across 2-day gap & consumeHint works',
      () async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    final twoDaysAgo = FirestoreService.todayDateKey(
      DateTime.now().subtract(const Duration(days: 2)),
    );
    await db.collection('users').doc('u1').set({
      'cumulativeScore': 200,
      'spendablePoints': 200,
      'streakDays': 5,
      'streakShieldCount': 0,
      'hintCount': 0,
      'lastStudyDate': twoDaysAgo,
    });

    final shieldItem =
        kShopCatalog.firstWhere((i) => i.assetKey == 'streak_shield');
    final hintItem = kShopCatalog.firstWhere((i) => i.assetKey == 'hint_pack');
    await fs.purchaseShopItemAtomic('u1', shieldItem, isOnline: true);
    await fs.purchaseShopItemAtomic('u1', hintItem, isOnline: true);

    var snap = await db.collection('users').doc('u1').get();
    expect(snap.data()!['streakShieldCount'], 1);
    expect(snap.data()!['hintCount'], 5);

    // Consume 1 hint -> drops to 4
    expect(await fs.consumeHint('u1'), isTrue);
    snap = await db.collection('users').doc('u1').get();
    expect(snap.data()!['hintCount'], 4);

    // Practice after 2-day gap -> consumes 1 streak shield and keeps streak incrementing (5 -> 6)
    await fs.commitPracticeSession(
      'u1',
      updatedCards: const [],
      logs: [
        ReviewLogEntry(
          id: 'l1',
          wordId: 'w1',
          mode: 'flashcard',
          rating: 3,
          isCorrect: true,
          durationMs: 1000,
          reviewedAt: DateTime.now().toUtc(),
        ),
      ],
      earnedPoints: 10,
      earnedXp: 10,
      mode: 'flashcard',
      elapsedSeconds: 20,
      canCollectTelemetry: false,
    );

    snap = await db.collection('users').doc('u1').get();
    expect(snap.data()!['streakDays'], 6);
    expect(snap.data()!['streakShieldCount'], 0);
  });

  testWidgets('QuestsBadgesScreen shows Thai offline SnackBar instead of throwing when offline',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final sync = SyncController(firestore: db)..setTestState(isOnline: false);
    addTearDown(() {
      fs.dispose();
      sync.dispose();
    });

    final today = FirestoreService.todayDateKey();
    await db.collection('users').doc('u1').set({
      'displayName': 'QA',
      'email': 'qa@test.com',
      'age': 22,
      'xp': 0,
      'level': 1,
    });
    await db
        .collection('users')
        .doc('u1')
        .collection('quests')
        .doc(today)
        .set({
      'reviewsDone': 10,
      'correctDone': 0,
      'modesUsed': ['flashcard'],
      'claimedIds': <String>[],
    });

    await tester.pumpWidget(
      MultiProvider(
        providers: [
          Provider<FirestoreService>.value(value: fs),
          ChangeNotifierProvider<SyncController>.value(value: sync),
        ],
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: const QuestsBadgesScreen(
            uid: 'u1',
            profile: UserProfile(
              uid: 'u1',
              displayName: 'QA',
              email: 'qa@test.com',
              age: 22,
            ),
            words: [],
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();

    await tester.tap(find.text('รับรางวัล').first);
    await tester.pumpAndSettle();

    expect(
      find.text('กรุณาเชื่อมต่ออินเทอร์เน็ตเพื่อรับรางวัลภารกิจ'),
      findsOneWidget,
    );
    expect(tester.takeException(), isNull);
  });
}
