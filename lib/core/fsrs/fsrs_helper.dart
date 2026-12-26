import 'dart:math' as math;
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:uuid/uuid.dart';
import 'package:vocab_learning_app/data/models.dart';

class FsrsHelper {
  // Deterministic scheduler (fuzzing disabled) so Append-Only review_logs replay
  // produces identical card states across devices.
  static final fsrs.Scheduler scheduler = fsrs.Scheduler(enableFuzzing: false);
  static const _uuid = Uuid();

  static fsrs.Card newCard({int? cardId, DateTime? now}) {
    final ts = (now ?? DateTime.now()).toUtc();
    return fsrs.Card(
      cardId: cardId ?? ts.microsecondsSinceEpoch,
      due: ts,
    );
  }

  static fsrs.Card cardFromMap(Map<String, dynamic> map) {
    if (map.isEmpty || !map.containsKey('cardId')) {
      return newCard();
    }
    return fsrs.Card(
      cardId: (map['cardId'] as num).toInt(),
      state: fsrs.State.fromValue((map['state'] as num?)?.toInt() ?? 1),
      step: (map['step'] as num?)?.toInt(),
      stability: (map['stability'] as num?)?.toDouble(),
      difficulty: (map['difficulty'] as num?)?.toDouble(),
      due: map['due'] is String
          ? DateTime.parse(map['due'] as String).toUtc()
          : DateTime.now().toUtc(),
      lastReview: map['lastReview'] is String
          ? DateTime.parse(map['lastReview'] as String).toUtc()
          : null,
    );
  }

  /// Maps an FSRS card to 5 memory levels (L1-L5; x4 = 20-bar gauge on Screen 09).
  static int memoryLevelFromCard(fsrs.Card card) {
    if (card.lastReview == null) return 1;
    final stability = card.stability ?? 0;
    if (card.state == fsrs.State.relearning || stability < 2.0) return 2;
    if (stability < 7.0) return 3;
    if (stability < 21.0) return 4;
    return 5;
  }

  static double retrievability(fsrs.Card card, {DateTime? now}) {
    if (card.lastReview == null || card.stability == null) return 0.0;
    return scheduler.getCardRetrievability(
      card,
      currentDateTime: (now ?? DateTime.now()).toUtc(),
    );
  }

  /// Golden Time: due now, or retrievability has entered the optimal 0.75..0.90 band.
  static bool isGoldenTime(fsrs.Card card, {DateTime? now}) {
    final t = (now ?? DateTime.now()).toUtc();
    if (!card.due.toUtc().isAfter(t)) return true;
    if (card.lastReview == null) return false;
    final r = retrievability(card, now: t);
    return r >= 0.75 && r <= 0.90;
  }

  static bool isWordDue(VocabCard vocab, {DateTime? now}) =>
      isGoldenTime(cardFromMap(vocab.fsrsCard), now: now);

  static ({VocabCard updatedCard, ReviewLogEntry log}) reviewWord(
    VocabCard vocab,
    fsrs.Rating rating, {
    required String mode,
    int durationMs = 0,
    DateTime? now,
  }) {
    final ts = (now ?? DateTime.now()).toUtc();
    final current = cardFromMap(vocab.fsrsCard);
    final res = scheduler.reviewCard(
      current,
      rating,
      reviewDateTime: ts,
      reviewDuration: durationMs > 0 ? durationMs : null,
    );

    final isCorrect = rating != fsrs.Rating.again;
    final updated = vocab.copyWith(
      fsrsCard: res.card.toMap(),
      memoryLevel: memoryLevelFromCard(res.card),
      wrongCount: isCorrect
          ? math.max(0, vocab.wrongCount - 1)
          : vocab.wrongCount + 1,
      updatedAt: ts,
    );

    final entry = ReviewLogEntry(
      id: _uuid.v4(),
      wordId: vocab.id,
      mode: mode,
      rating: rating.value,
      isCorrect: isCorrect,
      durationMs: durationMs,
      reviewedAt: ts,
    );

    return (updatedCard: updated, log: entry);
  }

  /// Previews the human-readable Thai next-review interval for a rating button.
  static String previewIntervalTh(
    VocabCard vocab,
    fsrs.Rating rating, {
    DateTime? now,
  }) {
    final ts = (now ?? DateTime.now()).toUtc();
    final res = scheduler.reviewCard(
      cardFromMap(vocab.fsrsCard),
      rating,
      reviewDateTime: ts,
    );
    final diff = res.card.due.toUtc().difference(ts);
    if (diff.inMinutes < 60) {
      return '${math.max(1, diff.inMinutes)} นาที';
    }
    if (diff.inHours < 24) {
      return '${diff.inHours} ชม.';
    }
    return '${math.max(1, (diff.inHours / 24).round())} วัน';
  }

  /// Deterministic replay from Append-Only review_logs for multi-device consistency.
  static fsrs.Card replayLogs(
    List<ReviewLogEntry> logs, {
    int cardId = 1,
    DateTime? initialDue,
  }) {
    final sorted = List<ReviewLogEntry>.from(logs)
      ..sort((a, b) => a.reviewedAt.compareTo(b.reviewedAt));
    var card = newCard(cardId: cardId, now: initialDue ?? DateTime.utc(2026));
    for (final log in sorted) {
      final res = scheduler.reviewCard(
        card,
        fsrs.Rating.fromValue(log.rating),
        reviewDateTime: log.reviewedAt.toUtc(),
        reviewDuration: log.durationMs > 0 ? log.durationMs : null,
      );
      card = res.card;
    }
    return card;
  }
}
