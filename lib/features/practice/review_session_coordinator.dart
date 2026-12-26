import 'dart:math' as math;
import 'package:flutter/foundation.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';

enum SessionKind { practice, wrongClinic, preTest, postTest }

enum PracticeMode {
  flashcard,
  meaningQuiz,
  audioDictation,
  matchingPairs,
  speakPractice,
  sentenceBuilder,
  mixed4Skills,
}

class ReviewSessionCoordinator extends ChangeNotifier {
  ReviewSessionCoordinator({
    required this.uid,
    required this.kind,
    required this.mode,
    required this.words,
    required this.allPoolWords,
    required this.profile,
    required this.firestoreService,
  }) : _stopwatch = Stopwatch()..start();

  final String uid;
  final SessionKind kind;
  final PracticeMode mode;
  final List<VocabCard> words;
  final List<VocabCard> allPoolWords;
  final UserProfile profile;
  final FirestoreService firestoreService;

  final Stopwatch _stopwatch;
  int _currentIndex = 0;
  int _combo = 0;
  int _maxCombo = 0;
  int _correctCount = 0;
  int _earnedPoints = 0;
  int _earnedXp = 0;

  final Map<String, VocabCard> _updatedById = {};
  final List<ReviewLogEntry> _logs = [];
  final Map<String, VocabCard> _wrongById = {};
  final List<Map<String, dynamic>> _assessmentAnswers = [];

  bool _committed = false;
  bool _committing = false;
  int _commitCallCount = 0;

  bool get isAssessment =>
      kind == SessionKind.preTest || kind == SessionKind.postTest;
  int get currentIndex => _currentIndex;
  int get total => words.length;
  bool get isFinished => _currentIndex >= words.length;
  VocabCard? get currentWord => isFinished ? null : words[_currentIndex];

  int get combo => _combo;
  bool get isComboMultiplierActive => _combo >= 3;
  int get maxCombo => _maxCombo;
  int get correctCount => _correctCount;
  int get earnedPoints => _earnedPoints;
  int get earnedXp => _earnedXp;
  int get elapsedSeconds => math.max(1, _stopwatch.elapsed.inSeconds);
  bool get isCommitted => _committed;
  int get commitCallCount => _commitCallCount;

  List<VocabCard> get wrongWords => _wrongById.values.toList();
  List<VocabCard> get updatedCards => _updatedById.values.toList();
  List<ReviewLogEntry> get logs => List.unmodifiable(_logs);

  UserProfile get updatedProfile => profile.copyWith(
        spendablePoints: profile.spendablePoints + _earnedPoints,
        cumulativeScore: profile.cumulativeScore + _earnedPoints,
        xp: profile.xp + _earnedXp,
        bestSessionSeconds: (profile.bestSessionSeconds == null ||
                elapsedSeconds < profile.bestSessionSeconds!)
            ? elapsedSeconds
            : profile.bestSessionSeconds,
      );

  void recordAnswer({
    required VocabCard word,
    required fsrs.Rating rating,
    int durationMs = 0,
    String? subMode,
  }) {
    final isCorrect = rating != fsrs.Rating.again;

    // Strict Assessment Isolation: Pre/Post-test never mutates FSRS, wrong clinic, or review_logs
    if (isAssessment) {
      if (isCorrect) _correctCount++;
      _assessmentAnswers.add({
        'wordId': word.id,
        'term': word.term,
        'isCorrect': isCorrect,
        'durationMs': durationMs,
      });
      notifyListeners();
      return;
    }

    final result = FsrsHelper.reviewWord(
      _updatedById[word.id] ?? word,
      rating,
      mode: subMode ?? mode.name,
      durationMs: durationMs,
    );
    _updatedById[word.id] = result.updatedCard;
    _logs.add(result.log);

    if (isCorrect) {
      _correctCount++;
      _combo++;
      _maxCombo = math.max(_maxCombo, _combo);
      final pts = _combo >= 3 ? 15 : 10; // x1.5 combo bonus
      _earnedPoints += pts;
      _earnedXp += 10;
    } else {
      _combo = 0;
      _wrongById[word.id] = result.updatedCard;
      _earnedXp += 3;
    }
    notifyListeners();
  }

  void advance() {
    if (_currentIndex < words.length) {
      _currentIndex++;
      if (isFinished) {
        _stopwatch.stop();
      }
      notifyListeners();
    }
  }

  void finishEarly() {
    _currentIndex = words.length;
    _stopwatch.stop();
    notifyListeners();
  }

  /// Single-Commit Guard: guarantees points, FSRS cards, logs, and assessments
  /// are written at most ONCE even if the summary screen rebuilds repeatedly.
  Future<bool> commitOnce() async {
    if (_committed || _committing) return false;
    _committing = true;
    _stopwatch.stop();

    try {
      if (isAssessment) {
        await firestoreService.recordAssessment(
          uid,
          kind: kind == SessionKind.preTest ? 'pre_test' : 'post_test',
          score: _correctCount,
          total: words.length,
          elapsedSeconds: elapsedSeconds,
          answers: _assessmentAnswers,
        );
      } else if (_logs.isNotEmpty) {
        await firestoreService.commitPracticeSession(
          uid,
          updatedCards: _updatedById.values.toList(),
          logs: _logs,
          earnedPoints: _earnedPoints,
          earnedXp: _earnedXp,
          mode: mode.name,
          elapsedSeconds: elapsedSeconds,
          canCollectTelemetry: profile.canCollectTelemetry,
          currentProfile: profile,
        );
      }
      _committed = true;
      _commitCallCount++;
      notifyListeners();
      return true;
    } finally {
      _committing = false;
    }
  }
}
