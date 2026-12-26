import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

void main() {
  group('ReviewSessionCoordinator', () {
    test('Single-Commit Guard prevents double-counting & combo x1.5 applies at 3+', () async {
      final db = FakeFirebaseFirestore();
      final fs = FirestoreService(firestore: db);
      addTearDown(fs.dispose);

      await db.collection('users').doc('u1').set({
        'cumulativeScore': 0,
        'spendablePoints': 0,
        'xp': 0,
      });

      final words = [
        await fs.addWord('u1', term: 'airport', meaningTh: 'สนามบิน', categoryId: 'c1'),
        await fs.addWord('u1', term: 'ticket', meaningTh: 'ตั๋ว', categoryId: 'c1'),
        await fs.addWord('u1', term: 'hotel', meaningTh: 'โรงแรม', categoryId: 'c1'),
      ];

      const profile = UserProfile(
        uid: 'u1',
        displayName: 'Phet',
        email: 'p@test.com',
        age: 21,
        pdpaConsent: PdpaConsent(accepted: true),
      );

      final coord = ReviewSessionCoordinator(
        uid: 'u1',
        kind: SessionKind.practice,
        mode: PracticeMode.meaningQuiz,
        words: words,
        allPoolWords: words,
        profile: profile,
        firestoreService: fs,
      );

      for (final w in words) {
        coord.recordAnswer(word: w, rating: fsrs.Rating.good, durationMs: 1000);
        coord.advance();
      }

      // 10 + 10 + 15 (x1.5 combo on 3rd consecutive correct) = 35
      expect(coord.earnedPoints, 35);
      expect(coord.maxCombo, 3);

      // Call commitOnce multiple times to simulate widget rebuilds
      expect(await coord.commitOnce(), isTrue);
      expect(await coord.commitOnce(), isFalse);
      expect(await coord.commitOnce(), isFalse);
      expect(coord.commitCallCount, 1);

      final user = await db.collection('users').doc('u1').get();
      expect(user.data()!['cumulativeScore'], 35);
      expect(user.data()!['spendablePoints'], 35);
      final logs = await db
          .collection('users')
          .doc('u1')
          .collection('review_logs')
          .get();
      expect(logs.docs.length, 3);
    });

    test('Pre-test mode isolates assessment from FSRS, wrongWords, and review_logs', () async {
      final db = FakeFirebaseFirestore();
      final fs = FirestoreService(firestore: db);
      addTearDown(fs.dispose);

      final word = await fs.addWord(
        'u1',
        term: 'passport',
        meaningTh: 'หนังสือเดินทาง',
        categoryId: 'c1',
      );
      const profile = UserProfile(
        uid: 'u1',
        displayName: 'Phet',
        email: 'p@test.com',
        age: 21,
      );

      final coord = ReviewSessionCoordinator(
        uid: 'u1',
        kind: SessionKind.preTest,
        mode: PracticeMode.meaningQuiz,
        words: [word],
        allPoolWords: [word],
        profile: profile,
        firestoreService: fs,
      );

      coord.recordAnswer(word: word, rating: fsrs.Rating.again);
      coord.advance();

      expect(coord.wrongWords, isEmpty);
      expect(coord.logs, isEmpty);
      expect(await coord.commitOnce(), isTrue);

      final assess = await db
          .collection('users')
          .doc('u1')
          .collection('assessments')
          .doc('pre_test')
          .get();
      expect(assess.exists, isTrue);
      expect(assess.data()!['score'], 0);
      final activeWords = await fs.fetchActiveWords('u1');
      expect(activeWords.first.wrongCount, 0);
    });
  });
}
