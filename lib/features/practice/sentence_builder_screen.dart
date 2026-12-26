import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 17: 100% Offline Sentence Builder (POS-colored chips from starter_a1.json, zero ngrok)
class SentenceBuilderScreen extends StatefulWidget {
  const SentenceBuilderScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<SentenceBuilderScreen> createState() => _SentenceBuilderScreenState();
}

class _SentenceBuilderScreenState extends State<SentenceBuilderScreen> {
  final _rng = math.Random();
  List<SentenceToken> _targetTokens = const [];
  List<SentenceToken> _bank = [];
  final List<SentenceToken> _placed = [];
  bool? _isCorrect;
  DateTime _shownAt = DateTime.now();

  @override
  void initState() {
    super.initState();
    _loadCurrent();
  }

  void _loadCurrent() {
    final word = widget.coordinator.currentWord;
    if (word == null) return;
    final tokens = word.sentenceTokens.isNotEmpty
        ? word.sentenceTokens
        : _fallbackTokens(word);
    _targetTokens = tokens;
    _bank = List<SentenceToken>.from(tokens)..shuffle(_rng);
    _placed.clear();
    _isCorrect = null;
    _shownAt = DateTime.now();
  }

  List<SentenceToken> _fallbackTokens(VocabCard w) {
    final sentence = w.exampleEn.trim().isNotEmpty
        ? w.exampleEn.trim()
        : 'I learn the word ${w.term} today';
    return sentence
        .split(RegExp(r'\s+'))
        .where((s) => s.isNotEmpty)
        .map((s) => SentenceToken(
              text: s,
              pos: s.toLowerCase() == w.term.toLowerCase() ? w.pos : 'other',
            ))
        .toList();
  }

  Color _posColor(LexiColors c, String pos) => switch (pos) {
        'noun' => c.primary,
        'verb' => c.correct,
        'adj' || 'adv' => c.warning,
        'prep' => c.error,
        _ => c.mutedInk,
      };

  void _checkSentence() {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null || _isCorrect != null) return;

    final built = _placed.map((e) => e.text).join(' ').trim().toLowerCase();
    final target =
        _targetTokens.map((e) => e.text).join(' ').trim().toLowerCase();
    final ok = built == target;
    if (!context.lexi.reduceMotion) {
      if (ok) {
        HapticFeedback.lightImpact();
      } else {
        HapticFeedback.heavyImpact();
      }
    }
    final ms = DateTime.now().difference(_shownAt).inMilliseconds;

    coord.recordAnswer(
      word: word,
      rating: ok ? fsrs.Rating.good : fsrs.Rating.again,
      durationMs: ms,
      subMode: 'sentenceBuilder',
    );
    setState(() => _isCorrect = ok);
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
    setState(_loadCurrent);
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return const SizedBox.shrink();

    return SessionExitGuard(
      isAssessment: coord.isAssessment,
      child: Scaffold(
      appBar: AppBar(
        title: Text('ฝึกเรียงประโยค (${coord.currentIndex + 1}/${coord.total})'),
        actions: [
          TextButton(
            onPressed: _isCorrect != null || _placed.isEmpty
                ? null
                : () => setState(() {
                      _bank.addAll(_placed);
                      _placed.clear();
                    }),
            child: const Text('ล้างประโยค'),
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
            const SizedBox(height: 14),
            AppCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'คำเป้าหมาย: ${word.term} (${word.meaningTh})',
                    style: TextStyle(
                      fontWeight: FontWeight.w800,
                      color: c.primary,
                    ),
                  ),
                  if (word.exampleTh.isNotEmpty) ...[
                    const SizedBox(height: 4),
                    Text(
                      'ความหมายประโยค: ${word.exampleTh}',
                      style: TextStyle(color: c.ink, fontSize: 14),
                    ),
                  ],
                ],
              ),
            ),
            const SizedBox(height: 14),
            AppCard(
              color: c.canvas,
              child: ConstrainedBox(
                constraints: const BoxConstraints(minHeight: 74),
                child: _placed.isEmpty
                    ? Center(
                        child: Text(
                          'แตะเลือกคำศัพท์ด้านล่างเพื่อเรียงให้เป็นประโยคที่ถูกต้อง',
                          style: TextStyle(color: c.mutedInk, fontSize: 13),
                        ),
                      )
                    : Wrap(
                        spacing: 8,
                        runSpacing: 8,
                        children: List.generate(_placed.length, (i) {
                          final tok = _placed[i];
                          final color = _posColor(c, tok.pos);
                          return InputChip(
                            label: Text(
                              tok.text,
                              style: TextStyle(
                                color: color,
                                fontWeight: FontWeight.w700,
                              ),
                            ),
                            side: BorderSide(color: color),
                            onPressed: _isCorrect != null
                                ? null
                                : () => setState(() {
                                      _placed.removeAt(i);
                                      _bank.add(tok);
                                    }),
                          );
                        }),
                      ),
              ),
            ),
            const SizedBox(height: 14),
            Wrap(
              spacing: 12,
              runSpacing: 4,
              children: [
                _PosDotLegend(color: c.primary, label: 'คำนาม'),
                _PosDotLegend(color: c.correct, label: 'กริยา'),
                _PosDotLegend(color: c.warning, label: 'คุณศัพท์/วิเศษณ์'),
                _PosDotLegend(color: c.error, label: 'บุพบท'),
                _PosDotLegend(color: c.mutedInk, label: 'อื่นๆ'),
              ],
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: List.generate(_bank.length, (i) {
                final tok = _bank[i];
                final color = _posColor(c, tok.pos);
                return ActionChip(
                  label: Text(
                    tok.text,
                    style: TextStyle(
                      color: color,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
                  side: BorderSide(color: color.withValues(alpha: 0.6)),
                  onPressed: _isCorrect != null
                      ? null
                      : () => setState(() {
                            _bank.removeAt(i);
                            _placed.add(tok);
                          }),
                );
              }),
            ),
            if (_isCorrect != null) ...[
              const SizedBox(height: 16),
              AppCard(
                color: _isCorrect! ? c.correctBg : c.errorBg,
                child: Text(
                  _isCorrect!
                      ? 'เรียงประโยคถูกต้อง!'
                      : 'ประโยคที่ถูกต้องคือ: "${_targetTokens.map((e) => e.text).join(' ')}"',
                  style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: _isCorrect! ? c.correct : c.error,
                  ),
                ),
              ),
            ],
          ],
        ),
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(20, 8, 20, 14),
          child: FilledButton(
            onPressed: _isCorrect == null
                ? (_bank.isEmpty && _placed.isNotEmpty ? _checkSentence : null)
                : _goNext,
            child: Text(
              _isCorrect == null
                  ? 'ตรวจประโยค'
                  : 'ข้อถัดไป (${coord.currentIndex + 1}/${coord.total}) →',
            ),
          ),
        ),
      ),
    ),
    );
  }
}

class _PosDotLegend extends StatelessWidget {
  const _PosDotLegend({required this.color, required this.label});

  final Color color;
  final String label;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(
          width: 8,
          height: 8,
          decoration: BoxDecoration(color: color, shape: BoxShape.circle),
        ),
        const SizedBox(width: 4),
        Text(label, style: TextStyle(fontSize: 11, color: c.mutedInk)),
      ],
    );
  }
}
