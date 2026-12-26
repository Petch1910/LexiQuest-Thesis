import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 14: Lexi Meaning Quiz (4 choices + context reveal + Combo x1.5 + Next (k/N) ->)
/// Also powers Pre-test & Post-test in Strict Assessment Isolation mode (no answer reveal).
class MeaningQuizScreen extends StatefulWidget {
  const MeaningQuizScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<MeaningQuizScreen> createState() => _MeaningQuizScreenState();
}

class _MeaningQuizScreenState extends State<MeaningQuizScreen> {
  final _rng = math.Random();
  List<String> _choices = const [];
  final Set<String> _eliminated = {};
  String? _selected;
  late int _hintsLeft;
  DateTime _shownAt = DateTime.now();

  @override
  void initState() {
    super.initState();
    _hintsLeft = widget.coordinator.profile.hintCount;
    _prepareChoices();
  }

  void _prepareChoices() {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return;

    final distractors = coord.allPoolWords
        .where((w) => w.id != word.id && w.meaningTh != word.meaningTh)
        .map((w) => w.meaningTh)
        .toSet()
        .toList()
      ..shuffle(_rng);

    final opts = <String>[word.meaningTh, ...distractors.take(3)]..shuffle(_rng);
    _choices = opts;
    _eliminated.clear();
    _selected = null;
    _shownAt = DateTime.now();
  }

  Future<void> _useHint() async {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null || _selected != null || _hintsLeft <= 0 || _eliminated.isNotEmpty) {
      return;
    }
    final ok = await coord.firestoreService.consumeHint(coord.uid);
    if (!ok || !mounted) return;
    final wrongs = _choices.where((o) => o != word.meaningTh).toList()
      ..shuffle(_rng);
    setState(() {
      _hintsLeft--;
      _eliminated.addAll(wrongs.take(2));
    });
  }

  void _pick(String choice) {
    if (_selected != null) return;
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return;

    final isCorrect = choice == word.meaningTh;
    if (!context.lexi.reduceMotion) {
      if (isCorrect) {
        HapticFeedback.lightImpact();
      } else {
        HapticFeedback.heavyImpact();
      }
    }
    final ms = DateTime.now().difference(_shownAt).inMilliseconds;
    coord.recordAnswer(
      word: word,
      rating: isCorrect ? fsrs.Rating.good : fsrs.Rating.again,
      durationMs: ms,
      subMode: 'meaningQuiz',
    );

    // Pre-test / Post-test: strict isolation (no answer reveal, advance immediately)
    if (coord.isAssessment) {
      _goNext();
      return;
    }

    setState(() => _selected = choice);
  }

  void _goNext() {
    final coord = widget.coordinator;
    coord.advance();
    if (coord.isFinished) {
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(
          builder: (_) => CelebrationScoreScreen(coordinator: coord),
        ),
      );
      return;
    }
    setState(_prepareChoices);
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return const SizedBox.shrink();

    final answered = _selected != null;
    final isCorrect = _selected == word.meaningTh;

    return SessionExitGuard(
      isAssessment: coord.isAssessment,
      child: Scaffold(
      appBar: AppBar(
        title: Text(
          coord.isAssessment
              ? '${coord.kind == SessionKind.preTest ? "Pre-test" : "Post-test"} (${coord.currentIndex + 1}/${coord.total})'
              : 'แบบทดสอบความหมาย (${coord.currentIndex + 1}/${coord.total})',
        ),
        actions: [
          if (!coord.isAssessment && _hintsLeft > 0 && !answered && _eliminated.isEmpty)
            TextButton.icon(
              onPressed: _useHint,
              icon: const Icon(Icons.lightbulb_outline, size: 18),
              label: Text('ใบ้ ($_hintsLeft)'),
            ),
          if (!coord.isAssessment && coord.isComboMultiplierActive)
            Padding(
              padding: const EdgeInsets.only(right: 14),
              child: Chip(
                label: Text(
                  'คอมโบ ${coord.combo} · x1.5',
                  style: TextStyle(
                    color: c.warning,
                    fontWeight: FontWeight.w800,
                    fontSize: 12,
                  ),
                ),
                backgroundColor: c.warningBg,
                side: BorderSide.none,
              ),
            ),
        ],
      ),
      body: SafeArea(
        child: ListView(
          padding: const EdgeInsets.all(20),
          children: [
            LinearProgressIndicator(
              value: (coord.currentIndex + 1) / coord.total,
              borderRadius: BorderRadius.circular(8),
            ),
            const SizedBox(height: 16),
            AppCard(
              padding: const EdgeInsets.all(22),
              child: Column(
                children: [
                  Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 10, vertical: 3),
                    decoration: BoxDecoration(
                      color: c.primary.withValues(alpha: 0.12),
                      borderRadius: BorderRadius.circular(999),
                    ),
                    child: Text(
                      word.pos.toUpperCase(),
                      style: TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.w800,
                        color: c.primary,
                      ),
                    ),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    word.term,
                    textAlign: TextAlign.center,
                    style: Theme.of(context)
                        .textTheme
                        .headlineMedium
                        ?.copyWith(fontWeight: FontWeight.w800),
                  ),
                  if (word.ipa.isNotEmpty) ...[
                    const SizedBox(height: 4),
                    Text(word.ipa, style: TextStyle(color: c.mutedInk)),
                  ],
                  const SizedBox(height: 10),
                  Builder(builder: (ctx) {
                    final speech =
                        Provider.of<SpeechService?>(ctx, listen: false);
                    return OutlinedButton.icon(
                      onPressed: speech == null
                          ? null
                          : () => speech.speak(
                                word.term,
                                accent: coord.profile.ttsAccent,
                              ),
                      icon: const Icon(Icons.volume_up_rounded, size: 18),
                      label: const Text('ฟังเสียงออกเสียง'),
                    );
                  }),
                ],
              ),
            ),
            const SizedBox(height: 16),
            ...List.generate(_choices.length, (idx) {
              final opt = _choices[idx];
              const letters = ['A', 'B', 'C', 'D'];
              final letter = idx < letters.length ? letters[idx] : '${idx + 1}';
              final isEliminated = _eliminated.contains(opt);
              Color bg = c.surface;
              Color border = c.border;
              Color fg = isEliminated ? c.mutedInk : c.ink;
              Color badgeBg = c.canvas;
              Color badgeFg = isEliminated ? c.mutedInk : c.primary;
              if (answered && !coord.isAssessment) {
                if (opt == word.meaningTh) {
                  bg = c.correctBg;
                  border = c.correct;
                  fg = c.correct;
                  badgeBg = c.correct;
                  badgeFg = c.onPrimary;
                } else if (opt == _selected) {
                  bg = c.errorBg;
                  border = c.error;
                  fg = c.error;
                  badgeBg = c.error;
                  badgeFg = c.onPrimary;
                }
              }
              return Padding(
                padding: const EdgeInsets.only(bottom: 10),
                child: InkWell(
                  onTap: (answered || isEliminated) ? null : () => _pick(opt),
                  borderRadius: BorderRadius.circular(14),
                  child: Opacity(
                    opacity: isEliminated ? 0.35 : 1.0,
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 14,
                        vertical: 13,
                      ),
                      decoration: BoxDecoration(
                        color: bg,
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: border, width: 1.4),
                      ),
                      child: Row(
                        children: [
                          Container(
                            width: 28,
                            height: 28,
                            alignment: Alignment.center,
                            decoration: BoxDecoration(
                              color: badgeBg,
                              borderRadius: BorderRadius.circular(8),
                              border: Border.all(
                                color: border.withValues(alpha: 0.5),
                              ),
                            ),
                            child: Text(
                              letter,
                              style: TextStyle(
                                fontWeight: FontWeight.w800,
                                fontSize: 12,
                                color: badgeFg,
                              ),
                            ),
                          ),
                          const SizedBox(width: 12),
                          Expanded(
                            child: Text(
                              opt,
                              style: TextStyle(
                                fontWeight: FontWeight.w700,
                                fontSize: 15,
                                color: fg,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                ),
              );
            }),
            if (answered && !coord.isAssessment) ...[
              const SizedBox(height: 8),
              AppCard(
                color: isCorrect ? c.correctBg : c.errorBg,
                child: Row(
                  children: [
                    LexiMascot(
                      outfit: coord.profile.equippedLexiOutfit,
                      size: 46,
                      cheer: isCorrect,
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            isCorrect
                                ? 'เยี่ยมมาก! ตอบถูกต้อง'
                                : 'คำตอบที่ถูกคือ "${word.meaningTh}"',
                            style: TextStyle(
                              fontWeight: FontWeight.w800,
                              color: isCorrect ? c.correct : c.error,
                            ),
                          ),
                          if (word.exampleEn.isNotEmpty) ...[
                            const SizedBox(height: 4),
                            Text(
                              word.exampleEn,
                              style: TextStyle(fontSize: 12, color: c.ink),
                            ),
                          ],
                        ],
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ],
        ),
      ),
      bottomNavigationBar: (answered && !coord.isAssessment)
          ? SafeArea(
              child: Padding(
                padding: const EdgeInsets.fromLTRB(20, 8, 20, 14),
                child: FilledButton(
                  onPressed: _goNext,
                  child: Text(
                    coord.currentIndex + 1 < coord.total
                        ? 'ข้อถัดไป (${coord.currentIndex + 1}/${coord.total}) →'
                        : 'ดูสรุปผล (${coord.total}/${coord.total}) →',
                  ),
                ),
              ),
            )
          : null,
    ),
    );
  }
}
