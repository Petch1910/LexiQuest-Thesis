import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/utils/text_matching.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Real 4-Skill Mixed Mode: rotates Flashcard -> Meaning Quiz -> Dictation -> Sentence Builder
/// through a single ReviewSessionCoordinator with Single-Commit Guard.
class MixedSkillsScreen extends StatefulWidget {
  const MixedSkillsScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<MixedSkillsScreen> createState() => _MixedSkillsScreenState();
}

class _MixedSkillsScreenState extends State<MixedSkillsScreen> {
  final _rng = math.Random();
  final _dictCtrl = TextEditingController();
  SpeechService? _speech;

  bool _fcFlipped = false;
  List<String> _quizChoices = const [];
  String? _quizSelected;
  List<CharDiffToken>? _dictDiff;
  List<SentenceToken> _sentTarget = const [];
  List<SentenceToken> _sentBank = [];
  final List<SentenceToken> _sentPlaced = [];
  bool? _sentCorrect;
  DateTime _shownAt = DateTime.now();

  int get _skillSlot => widget.coordinator.currentIndex % 4;

  static const _skillLabels = [
    'แฟลชการ์ด',
    'ทดสอบความหมาย',
    'ฟังและสะกดคำ',
    'เรียงประโยค',
  ];

  @override
  void initState() {
    super.initState();
    _prepareCurrent();
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _speech = Provider.of<SpeechService?>(context, listen: false);
  }

  @override
  void dispose() {
    _speech?.stopSpeaking();
    _dictCtrl.dispose();
    super.dispose();
  }

  void _prepareCurrent() {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return;

    _fcFlipped = false;
    _quizSelected = null;
    _dictDiff = null;
    _dictCtrl.clear();
    _sentCorrect = null;
    _sentPlaced.clear();
    _shownAt = DateTime.now();

    if (_skillSlot == 1) {
      final distractors = coord.allPoolWords
          .where((w) => w.id != word.id && w.meaningTh != word.meaningTh)
          .map((w) => w.meaningTh)
          .toSet()
          .toList()
        ..shuffle(_rng);
      _quizChoices = [word.meaningTh, ...distractors.take(3)]..shuffle(_rng);
    } else if (_skillSlot == 3) {
      final tokens = word.sentenceTokens.isNotEmpty
          ? word.sentenceTokens
          : (word.exampleEn.trim().isNotEmpty
                  ? word.exampleEn.trim()
                  : 'I practice ${word.term} today')
              .split(RegExp(r'\s+'))
              .map((t) => SentenceToken(text: t, pos: 'other'))
              .toList();
      _sentTarget = tokens;
      _sentBank = List<SentenceToken>.from(tokens)..shuffle(_rng);
    }
  }

  void _recordAndAdvance(fsrs.Rating rating, String subMode) {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return;
    coord.recordAnswer(
      word: word,
      rating: rating,
      durationMs: DateTime.now().difference(_shownAt).inMilliseconds,
      subMode: subMode,
    );
    _goNext();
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
    setState(_prepareCurrent);
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return const SizedBox.shrink();

    final speech = context.read<SpeechService>();

    return SessionExitGuard(
      isAssessment: coord.isAssessment,
      child: Scaffold(
      appBar: AppBar(
        title: Text(
          'ผสม 4 ทักษะ: ${_skillLabels[_skillSlot]} (${coord.currentIndex + 1}/${coord.total})',
        ),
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
            if (_skillSlot == 0) _buildFlashcard(c, word, speech),
            if (_skillSlot == 1) _buildQuiz(c, word),
            if (_skillSlot == 2) _buildDictation(c, word, speech),
            if (_skillSlot == 3) _buildSentence(c, word),
          ],
        ),
      ),
    ),
    );
  }

  Widget _buildFlashcard(LexiColors c, VocabCard word, SpeechService speech) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        AppCard(
          onTap: () => setState(() => _fcFlipped = !_fcFlipped),
          padding: const EdgeInsets.all(24),
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 300),
            child: Center(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    word.pos.toUpperCase(),
                    style: TextStyle(
                      color: c.primary,
                      fontWeight: FontWeight.w800,
                      fontSize: 12,
                      letterSpacing: 0.8,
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
                  if (word.ipa.isNotEmpty)
                    Text(word.ipa, style: TextStyle(color: c.mutedInk)),
                  const SizedBox(height: 16),
                  if (_fcFlipped)
                    Text(
                      word.meaningTh,
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontSize: 20,
                        fontWeight: FontWeight.w800,
                        color: c.primary,
                      ),
                    )
                  else
                    Text(
                      'แตะการ์ดเพื่อเฉลยความหมาย',
                      style: TextStyle(color: c.mutedInk, fontSize: 13),
                    ),
                  const SizedBox(height: 16),
                  IconButton.filledTonal(
                    onPressed: () => speech.speak(word.term),
                    icon: const Icon(Icons.volume_up_rounded),
                  ),
                ],
              ),
            ),
          ),
        ),
        const SizedBox(height: 16),
        Row(
          children: [
            Expanded(
              child: OutlinedButton(
                onPressed: () =>
                    _recordAndAdvance(fsrs.Rating.again, 'flashcard'),
                child: const Text('ลืม'),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: FilledButton(
                onPressed: () =>
                    _recordAndAdvance(fsrs.Rating.good, 'flashcard'),
                child: const Text('พอได้'),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: FilledButton.tonal(
                onPressed: () =>
                    _recordAndAdvance(fsrs.Rating.easy, 'flashcard'),
                child: const Text('ง่าย'),
              ),
            ),
          ],
        ),
      ],
    );
  }

  Widget _buildQuiz(LexiColors c, VocabCard word) {
    final answered = _quizSelected != null;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        AppCard(
          padding: const EdgeInsets.all(22),
          child: Text(
            word.term,
            textAlign: TextAlign.center,
            style: Theme.of(context)
                .textTheme
                .headlineMedium
                ?.copyWith(fontWeight: FontWeight.w800),
          ),
        ),
        const SizedBox(height: 14),
        ..._quizChoices.map((opt) {
          Color bg = c.surface;
          Color border = c.border;
          if (answered) {
            if (opt == word.meaningTh) {
              bg = c.correctBg;
              border = c.correct;
            } else if (opt == _quizSelected) {
              bg = c.errorBg;
              border = c.error;
            }
          }
          return Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: InkWell(
              onTap: answered
                  ? null
                  : () {
                      final ok = opt == word.meaningTh;
                      widget.coordinator.recordAnswer(
                        word: word,
                        rating: ok ? fsrs.Rating.good : fsrs.Rating.again,
                        durationMs:
                            DateTime.now().difference(_shownAt).inMilliseconds,
                        subMode: 'meaningQuiz',
                      );
                      setState(() => _quizSelected = opt);
                    },
              borderRadius: BorderRadius.circular(14),
              child: Container(
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: bg,
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: border),
                ),
                child: Text(opt, style: const TextStyle(fontWeight: FontWeight.w700)),
              ),
            ),
          );
        }),
        if (answered) ...[
          const SizedBox(height: 10),
          FilledButton(
            onPressed: _goNext,
            child: Text(
              'ข้อถัดไป (${widget.coordinator.currentIndex + 1}/${widget.coordinator.total}) →',
            ),
          ),
        ],
      ],
    );
  }

  Widget _buildDictation(LexiColors c, VocabCard word, SpeechService speech) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        AppCard(
          child: Column(
            children: [
              Wrap(
                alignment: WrapAlignment.center,
                spacing: 8,
                runSpacing: 8,
                children: [
                  FilledButton.icon(
                    onPressed: () => speech.speak(word.term),
                    icon: const Icon(Icons.volume_up_rounded),
                    label: const Text('ฟัง 1.0x'),
                  ),
                  OutlinedButton.icon(
                    onPressed: () => speech.speak(word.term, rate: 0.35),
                    icon: const Icon(Icons.slow_motion_video_rounded),
                    label: const Text('ช้า 0.8x'),
                  ),
                ],
              ),
              const SizedBox(height: 10),
              Text(
                'ความหมาย: ${word.meaningTh}',
                style: const TextStyle(fontWeight: FontWeight.w800),
              ),
            ],
          ),
        ),
        const SizedBox(height: 12),
        TextField(
          controller: _dictCtrl,
          enabled: _dictDiff == null,
          autocorrect: false,
          onChanged: (_) => setState(() {}),
          decoration: const InputDecoration(labelText: 'พิมพ์คำศัพท์ที่ได้ยิน'),
        ),
        if (_dictDiff != null) ...[
          const SizedBox(height: 10),
          AppCard(
            color: _dictCtrl.text.trim().toLowerCase() ==
                    word.term.trim().toLowerCase()
                ? c.correctBg
                : c.errorBg,
            child: Text(
              'คำที่ถูกต้อง: ${word.term}',
              style: const TextStyle(fontWeight: FontWeight.w800),
            ),
          ),
        ],
        const SizedBox(height: 14),
        FilledButton(
          onPressed: _dictDiff == null
              ? (_dictCtrl.text.trim().isEmpty
                  ? null
                  : () {
                      final typed = _dictCtrl.text.trim();
                      final ok =
                          typed.toLowerCase() == word.term.trim().toLowerCase();
                      widget.coordinator.recordAnswer(
                        word: word,
                        rating: ok ? fsrs.Rating.good : fsrs.Rating.again,
                        durationMs:
                            DateTime.now().difference(_shownAt).inMilliseconds,
                        subMode: 'audioDictation',
                      );
                      setState(() => _dictDiff = alignCharacterDiff(word.term, typed));
                    })
              : _goNext,
          child: Text(_dictDiff == null ? 'ตรวจคำสะกด' : 'ข้อถัดไป →'),
        ),
      ],
    );
  }

  Widget _buildSentence(LexiColors c, VocabCard word) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        AppCard(
          child: Text(
            'เรียงประโยคสำหรับ "${word.term}" (${word.exampleTh.isNotEmpty ? word.exampleTh : word.meaningTh})',
            style: const TextStyle(fontWeight: FontWeight.w700),
          ),
        ),
        const SizedBox(height: 12),
        AppCard(
          color: c.canvas,
          child: Wrap(
            spacing: 8,
            runSpacing: 8,
            children: _sentPlaced.isEmpty
                ? [Text('แตะคำด้านล่างเพื่อเรียงประโยค', style: TextStyle(color: c.mutedInk))]
                : List.generate(_sentPlaced.length, (i) {
                    final t = _sentPlaced[i];
                    return InputChip(
                      label: Text(t.text),
                      onPressed: _sentCorrect != null
                          ? null
                          : () => setState(() {
                                _sentPlaced.removeAt(i);
                                _sentBank.add(t);
                              }),
                    );
                  }),
          ),
        ),
        const SizedBox(height: 12),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: List.generate(_sentBank.length, (i) {
            final t = _sentBank[i];
            return ActionChip(
              label: Text(t.text),
              onPressed: _sentCorrect != null
                  ? null
                  : () => setState(() {
                        _sentBank.removeAt(i);
                        _sentPlaced.add(t);
                      }),
            );
          }),
        ),
        if (_sentCorrect != null) ...[
          const SizedBox(height: 12),
          AppCard(
            color: _sentCorrect! ? c.correctBg : c.errorBg,
            child: Text(
              _sentCorrect!
                  ? 'เรียงประโยคถูกต้อง!'
                  : 'เฉลย: ${_sentTarget.map((e) => e.text).join(' ')}',
              style: const TextStyle(fontWeight: FontWeight.w700),
            ),
          ),
        ],
        const SizedBox(height: 14),
        FilledButton(
          onPressed: _sentCorrect == null
              ? (_sentBank.isEmpty && _sentPlaced.isNotEmpty
                  ? () {
                      final ok = _sentPlaced.map((e) => e.text).join(' ').toLowerCase() ==
                          _sentTarget.map((e) => e.text).join(' ').toLowerCase();
                      widget.coordinator.recordAnswer(
                        word: word,
                        rating: ok ? fsrs.Rating.good : fsrs.Rating.again,
                        durationMs:
                            DateTime.now().difference(_shownAt).inMilliseconds,
                        subMode: 'sentenceBuilder',
                      );
                      setState(() => _sentCorrect = ok);
                    }
                  : null)
              : _goNext,
          child: Text(_sentCorrect == null ? 'ตรวจประโยค' : 'ข้อถัดไป →'),
        ),
      ],
    );
  }
}
