import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/home/home_empty_state.dart';
import 'package:vocab_learning_app/features/home/unified_home_screen.dart';

void main() {
  setUpAll(() {
    GoogleFonts.config.allowRuntimeFetching = false;
  });

  testWidgets('Screen 05 renders 1 Hero CTA above the fold on 360x800 without overflow',
      (tester) async {
    tester.view.physicalSize = const Size(360, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(() {
      tester.view.resetPhysicalSize();
      tester.view.resetDevicePixelRatio();
    });

    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final sync = SyncController(firestore: db);
    addTearDown(() {
      fs.dispose();
      sync.dispose();
    });

    const profile = UserProfile(
      uid: 'u1',
      displayName: 'Phet',
      email: 'p@test.com',
      age: 21,
      streakDays: 5,
      spendablePoints: 120,
      cumulativeScore: 300,
    );
    final words = List.generate(
      7,
      (i) => VocabCard(
        id: 'w$i',
        term: 'word$i',
        meaningTh: 'ความหมาย$i',
        categoryId: 'travel',
        fsrsCard: FsrsHelper.newCard(cardId: i + 1).toMap(),
      ),
    );

    await tester.pumpWidget(
      MultiProvider(
        providers: [
          Provider<FirestoreService>.value(value: fs),
          ChangeNotifierProvider<SyncController>.value(value: sync),
        ],
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: Scaffold(
            body: UnifiedHomeScreen(
              uid: 'u1',
              profile: profile,
              words: words,
              logs: const [],
              onSwitchTab: (_) {},
            ),
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(tester.takeException(), isNull);
    final ctaFinder = find.byKey(const Key('hero_review_cta'));
    expect(ctaFinder, findsOneWidget);

    final ctaRect = tester.getRect(ctaFinder);
    expect(ctaRect.bottom, lessThanOrEqualTo(800.0));
  });

  testWidgets('Screen 05 falls back to Screen 06 HomeEmptyState when 0 words',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final sync = SyncController(firestore: db);
    addTearDown(() {
      fs.dispose();
      sync.dispose();
    });

    const profile = UserProfile(
      uid: 'u1',
      displayName: 'Phet',
      email: 'p@test.com',
      age: 21,
    );

    await tester.pumpWidget(
      MultiProvider(
        providers: [
          Provider<FirestoreService>.value(value: fs),
          ChangeNotifierProvider<SyncController>.value(value: sync),
        ],
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: Scaffold(
            body: UnifiedHomeScreen(
              uid: 'u1',
              profile: profile,
              words: const [],
              logs: const [],
              onSwitchTab: (_) {},
            ),
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.byType(HomeEmptyState), findsOneWidget);
  });
}
