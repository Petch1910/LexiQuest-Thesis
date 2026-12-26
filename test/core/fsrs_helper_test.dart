import 'package:flutter_test/flutter_test.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/data/models.dart';

void main() {
  group('FsrsHelper', () {
    test('new card starts at memoryLevel 1 and progresses through L1..L5', () {
      final t0 = DateTime.utc(2026, 1, 1, 8, 0);
      final initialCard = FsrsHelper.newCard(cardId: 100, now: t0);
      expect(FsrsHelper.memoryLevelFromCard(initialCard), 1);

      var vocab = VocabCard(
        id: 'w-1',
        term: 'airport',
        meaningTh: 'สนามบิน',
        categoryId: 'travel',
        fsrsCard: initialCard.toMap(),
      );

      // Good reviews spaced out increase stability & memory level
      var t = t0;
      for (var i = 0; i < 6; i++) {
        final r = FsrsHelper.reviewWord(
          vocab,
          fsrs.Rating.easy,
          mode: 'flashcard',
          durationMs: 1200,
          now: t,
        );
        vocab = r.updatedCard;
        final nextDue = FsrsHelper.cardFromMap(vocab.fsrsCard).due;
        t = nextDue.add(const Duration(hours: 1));
      }

      expect(vocab.memoryLevel, 5);
      expect(vocab.wrongCount, 0);
    });

    test('Again rating increments wrongCount and drops to L2', () {
      final t0 = DateTime.utc(2026, 1, 1, 8, 0);
      var vocab = VocabCard(
        id: 'w-2',
        term: 'passport',
        meaningTh: 'หนังสือเดินทาง',
        categoryId: 'travel',
        fsrsCard: FsrsHelper.newCard(cardId: 200, now: t0).toMap(),
      );

      final r = FsrsHelper.reviewWord(
        vocab,
        fsrs.Rating.again,
        mode: 'quiz',
        durationMs: 900,
        now: t0,
      );
      expect(r.updatedCard.wrongCount, 1);
      expect(r.updatedCard.memoryLevel, 2);
      expect(r.log.isCorrect, isFalse);
      expect(r.log.rating, 1);

      // Answering correctly in clinic decrements wrongCount back to 0
      final fixed = FsrsHelper.reviewWord(
        r.updatedCard,
        fsrs.Rating.good,
        mode: 'meaningQuiz',
        durationMs: 700,
        now: t0.add(const Duration(minutes: 5)),
      );
      expect(fixed.updatedCard.wrongCount, 0);

      // Preview interval returns readable Thai labels for all 4 FSRS ratings
      for (final rating in fsrs.Rating.values) {
        final label = FsrsHelper.previewIntervalTh(vocab, rating, now: t0);
        expect(label.isNotEmpty, isTrue);
      }
    });

    test('replayLogs is deterministic regardless of input ordering', () {
      final logs = [
        ReviewLogEntry(
          id: 'l2',
          wordId: 'w-3',
          mode: 'quiz',
          rating: 3,
          isCorrect: true,
          durationMs: 1000,
          reviewedAt: DateTime.utc(2026, 1, 2, 10, 0),
        ),
        ReviewLogEntry(
          id: 'l1',
          wordId: 'w-3',
          mode: 'flashcard',
          rating: 3,
          isCorrect: true,
          durationMs: 800,
          reviewedAt: DateTime.utc(2026, 1, 1, 10, 0),
        ),
      ];

      final c1 = FsrsHelper.replayLogs(logs, cardId: 42);
      final c2 = FsrsHelper.replayLogs(logs.reversed.toList(), cardId: 42);
      expect(c1, equals(c2));
    });

    test('isGoldenTime triggers when due or retrievability in [0.75, 0.90]', () {
      final t0 = DateTime.utc(2026, 1, 1, 8, 0);
      final dueCard = FsrsHelper.newCard(cardId: 50, now: t0);
      expect(FsrsHelper.isGoldenTime(dueCard, now: t0), isTrue);

      final reviewed = FsrsHelper.scheduler
          .reviewCard(dueCard, fsrs.Rating.easy, reviewDateTime: t0)
          .card;
      // Right after an Easy review, card is not due and retrievability is ~1.0
      expect(
        FsrsHelper.isGoldenTime(
          reviewed,
          now: t0.add(const Duration(minutes: 5)),
        ),
        isFalse,
      );
      // At due time, Golden Time is active
      expect(
        FsrsHelper.isGoldenTime(reviewed, now: reviewed.due),
        isTrue,
      );
    });
  });
}
