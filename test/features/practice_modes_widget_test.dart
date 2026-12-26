import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/features/practice/audio_dictation_screen.dart';
import 'package:vocab_learning_app/features/practice/flashcard_screen.dart';
import 'package:vocab_learning_app/features/practice/matching_pairs_screen.dart';
import 'package:vocab_learning_app/features/practice/meaning_quiz_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';
import 'package:vocab_learning_app/features/practice/sentence_builder_screen.dart';

List<VocabCard> _sampleWords() => [
      VocabCard(
        id: 'w1',
        term: 'neighborhood',
        meaningTh: 'ย่านที่อยู่อาศัย',
        ipa: '/ˈneɪ.bə.hʊd/',
        exampleEn: 'Our neighborhood is quiet',
        exampleTh: 'ย่านของเราเงียบสงบ',
        sentenceTokens: const [
          SentenceToken(text: 'Our', pos: 'other'),
          SentenceToken(text: 'neighborhood', pos: 'noun'),
          SentenceToken(text: 'is', pos: 'verb'),
          SentenceToken(text: 'quiet', pos: 'adj'),
        ],
        categoryId: 'daily',
        fsrsCard: FsrsHelper.newCard(cardId: 1).toMap(),
      ),
      VocabCard(
        id: 'w2',
        term: 'airport',
        meaningTh: 'สนามบิน',
        categoryId: 'travel',
        fsrsCard: FsrsHelper.newCard(cardId: 2).toMap(),
      ),
      VocabCard(
        id: 'w3',
        term: 'coffee',
        meaningTh: 'กาแฟ',
        categoryId: 'food',
        fsrsCard: FsrsHelper.newCard(cardId: 3).toMap(),
      ),
      VocabCard(
        id: 'w4',
        term: 'ticket',
        meaningTh: 'ตั๋วโดยสาร',
        categoryId: 'travel',
        fsrsCard: FsrsHelper.newCard(cardId: 4).toMap(),
      ),
    ];

const _testProfile = UserProfile(
  uid: 'u1',
  displayName: 'Phet',
  email: 'p@test.com',
  age: 21,
);

void main() {
  testWidgets('Screen 13 Flashcard single-step FSRS advances immediately',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final speech = SpeechService();
    addTearDown(() {
      fs.dispose();
      speech.dispose();
    });

    final words = _sampleWords().take(2).toList();
    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.flashcard,
      words: words,
      allPoolWords: _sampleWords(),
      profile: _testProfile,
      firestoreService: fs,
    );

    await tester.pumpWidget(
      ChangeNotifierProvider<SpeechService>.value(
        value: speech,
        child: MaterialApp(
          theme: AppTheme.build('deep_focus'),
          home: FlashcardScreen(coordinator: coord),
        ),
      ),
    );
    await tester.pumpAndSettle();

    expect(find.text('neighborhood'), findsOneWidget);
    await tester.tap(find.text('พอได้'));
    await tester.pumpAndSettle();

    expect(coord.currentIndex, 1);
    expect(find.text('airport'), findsOneWidget);
  });

  testWidgets('Screen 14 Meaning Quiz shows Next (1/2) -> button after pick',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    final words = _sampleWords().take(2).toList();
    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.meaningQuiz,
      words: words,
      allPoolWords: _sampleWords(),
      profile: _testProfile,
      firestoreService: fs,
    );

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.build('lumina_daylight'),
        home: MeaningQuizScreen(coordinator: coord),
      ),
    );
    await tester.pumpAndSettle();

    await tester.tap(find.text('ย่านที่อยู่อาศัย'));
    await tester.pumpAndSettle();

    expect(find.text('ข้อถัดไป (1/2) →'), findsOneWidget);
  });

  testWidgets('Screen 15 Dictation handles 12-char word on 360px with zero overflow & LCS diff',
      (tester) async {
    tester.view.physicalSize = const Size(360, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(() {
      tester.view.resetPhysicalSize();
      tester.view.resetDevicePixelRatio();
    });

    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    final speech = SpeechService();
    addTearDown(() {
      fs.dispose();
      speech.dispose();
    });

    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.audioDictation,
      words: [_sampleWords().first],
      allPoolWords: _sampleWords(),
      profile: _testProfile,
      firestoreService: fs,
    );

    await tester.pumpWidget(
      ChangeNotifierProvider<SpeechService>.value(
        value: speech,
        child: MaterialApp(
          theme: AppTheme.build('lumina_daylight'),
          home: AudioDictationScreen(coordinator: coord),
        ),
      ),
    );
    await tester.pumpAndSettle();
    expect(tester.takeException(), isNull);

    await tester.enterText(find.byType(TextField), 'neigborhood');
    await tester.pumpAndSettle();
    await tester.tap(find.text('ตรวจคำสะกด'));
    await tester.pumpAndSettle();

    expect(tester.takeException(), isNull);
    expect(find.textContaining('neighborhood'), findsWidgets);
  });

  testWidgets('Screen 16 Matching Pairs instant-matches on 2nd tap without confirm button',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.matchingPairs,
      words: _sampleWords(),
      allPoolWords: _sampleWords(),
      profile: _testProfile,
      firestoreService: fs,
    );

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.build('lumina_daylight'),
        home: MatchingPairsScreen(coordinator: coord),
      ),
    );
    await tester.pumpAndSettle();

    await tester.tap(find.text('airport'));
    await tester.pump();
    await tester.tap(find.text('สนามบิน'));
    await tester.pumpAndSettle();

    expect(coord.correctCount, 1);
  });

  testWidgets('Screen 16 Matching Pairs deduplicates duplicate meaningTh without unfair heart loss',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    final dupWords = [
      const VocabCard(
        id: 'd1',
        term: 'bag',
        meaningTh: 'กระเป๋า',
        categoryId: 'travel',
        fsrsCard: {},
        memoryLevel: 1,
      ),
      const VocabCard(
        id: 'd2',
        term: 'luggage',
        meaningTh: 'กระเป๋า',
        categoryId: 'travel',
        fsrsCard: {},
        memoryLevel: 1,
      ),
      const VocabCard(
        id: 'd3',
        term: 'ticket',
        meaningTh: 'ตั๋ว',
        categoryId: 'travel',
        fsrsCard: {},
        memoryLevel: 1,
      ),
    ];

    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.matchingPairs,
      words: dupWords,
      allPoolWords: dupWords,
      profile: _testProfile,
      firestoreService: fs,
    );

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.build('lumina_daylight'),
        home: MatchingPairsScreen(coordinator: coord),
      ),
    );
    await tester.pumpAndSettle();

    // Only one Thai tile for 'กระเป๋า' is created (bag vs luggage deduped)
    expect(find.text('กระเป๋า'), findsOneWidget);
    expect(find.text('ตั๋ว'), findsOneWidget);

    await tester.tap(find.text('bag'));
    await tester.pump();
    await tester.tap(find.text('กระเป๋า'));
    await tester.pumpAndSettle();

    expect(coord.correctCount, 1);
    expect(find.byIcon(Icons.favorite_rounded), findsNWidgets(3));
  });

  testWidgets('Screen 17 Offline Sentence Builder works without network',
      (tester) async {
    final db = FakeFirebaseFirestore();
    final fs = FirestoreService(firestore: db);
    addTearDown(fs.dispose);

    final coord = ReviewSessionCoordinator(
      uid: 'u1',
      kind: SessionKind.practice,
      mode: PracticeMode.sentenceBuilder,
      words: [_sampleWords().first],
      allPoolWords: _sampleWords(),
      profile: _testProfile,
      firestoreService: fs,
    );

    await tester.pumpWidget(
      MaterialApp(
        theme: AppTheme.build('lumina_daylight'),
        home: SentenceBuilderScreen(coordinator: coord),
      ),
    );
    await tester.pumpAndSettle();

    for (final tok in const ['Our', 'neighborhood', 'is', 'quiet']) {
      await tester.tap(find.text(tok));
      await tester.pump();
    }
    await tester.tap(find.text('ตรวจประโยค'));
    await tester.pumpAndSettle();

    expect(find.text('เรียงประโยคถูกต้อง!'), findsOneWidget);
    expect(coord.correctCount, 1);
  });
}
