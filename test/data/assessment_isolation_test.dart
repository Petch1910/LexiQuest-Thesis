import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/reminder_service.dart';

void main() {
  group('Assessment Isolation, 168h Lock & Quiet Hours', () {
    test('recordAssessment isolates Pre-test from words/FSRS and blocks duplicates', () async {
      final db = FakeFirebaseFirestore();
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      final word = await service.addWord(
        'u1',
        term: 'passport',
        meaningTh: 'หนังสือเดินทาง',
        categoryId: 'travel',
      );
      final beforeFsrs = word.fsrsCard;

      await service.recordAssessment(
        'u1',
        kind: 'pre_test',
        score: 7,
        total: 10,
        elapsedSeconds: 55,
        answers: [
          {'wordId': word.id, 'isCorrect': false},
        ],
      );

      // Words/FSRS & review_logs must remain untouched
      final wordsAfter = await service.fetchActiveWords('u1');
      expect(wordsAfter.first.wrongCount, 0);
      expect(wordsAfter.first.fsrsCard, equals(beforeFsrs));
      final logs = await db
          .collection('users')
          .doc('u1')
          .collection('review_logs')
          .get();
      expect(logs.docs, isEmpty);

      // Assessment doc exists & second pre_test attempt throws
      final assessSnap = await db
          .collection('users')
          .doc('u1')
          .collection('assessments')
          .doc('pre_test')
          .get();
      expect(assessSnap.exists, isTrue);
      expect(assessSnap.data()!['score'], 7);

      await expectLater(
        () => service.recordAssessment(
          'u1',
          kind: 'pre_test',
          score: 10,
          total: 10,
          elapsedSeconds: 30,
          answers: const [],
        ),
        throwsStateError,
      );
    });

    test('Post-test stays locked until 168 hours after server preTestCompletedAt', () {
      final preTime = DateTime.utc(2026, 12, 1, 10, 0);
      final profile = UserProfile(
        uid: 'u1',
        displayName: 'Phet',
        email: 'p@test.com',
        age: 21,
        preTestCompletedAt: preTime,
      );

      expect(
        FirestoreService.canTakePostTest(
          profile,
          serverNow: preTime.add(const Duration(hours: 167, minutes: 59)),
        ),
        isFalse,
      );
      expect(
        FirestoreService.canTakePostTest(
          profile,
          serverNow: preTime.add(const Duration(hours: 168)),
        ),
        isTrue,
      );
    });

    test('Quiet Hours overnight 22:00-07:00 blocks late/early and allows 20:00', () {
      expect(ReminderService.isWithinQuietHours(hour: 23, minute: 30), isTrue);
      expect(ReminderService.isWithinQuietHours(hour: 6, minute: 59), isTrue);
      expect(ReminderService.isWithinQuietHours(hour: 7, minute: 0), isFalse);
      expect(ReminderService.isWithinQuietHours(hour: 20, minute: 0), isFalse);
    });
  });
}
