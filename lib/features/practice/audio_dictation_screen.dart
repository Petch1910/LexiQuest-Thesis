import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/utils/text_matching.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 15: Audio Dictation + Auto-Scale/Wrap Keycaps (12-15 chars on 360px)
/// + LCS Alignment Character Diff + Floating Check CTA above keyboard.
class AudioDictationScreen extends StatefulWidget {
  const AudioDictationScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<AudioDictationScreen> createState() => _AudioDictationScreenState();
}

class _AudioDictationScreenState extends State<AudioDictationScreen> {
  final _inputCtrl = TextEditingController();
  bool _skipAudioMode = false;
  List<CharDiffToken>? _diff;
  bool? _isCorrect;
  late int _hintsLeft;
  bool _hintUsedThisWord = false;
  DateTime _shownAt = DateTime.now();
  SpeechService? _speech;

  @override
  void initState() {
    super.initState();
    _hintsLeft = widget.coordinator.profile.hintCount;
    WidgetsBinding.instance.addPostFrameCallback((_) => _playWord(slow: false));
  }

  Future<void> _useHint() async {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null || _diff != null || _hintsLeft <= 0 || _hintUsedThisWord) {
      return;
    }
    final ok = await coord.firestoreService.consumeHint(coord.uid);
    if (!ok || !mounted) return;
    final revealLen = word.term.length >= 4 ? 2 : 1;
    final prefix = word.term.substring(0, revealLen);
    _inputCtrl.text = prefix;
    _inputCtrl.selection = TextSelection.collapsed(offset: prefix.length);
    setState(() {
      _hintsLeft--;
      _hintUsedThisWord = true;
    });
  }

  @override
  void dispose() {
    _speech?.stopSpeaking();
    _inputCtrl.dispose();
    super.dispose();
  }

  void _playWord({required bool slow}) {
    final word = widget.coordinator.currentWord;
    if (word == null || _skipAudioMode || !mounted) return;
    _speech = context.read<SpeechService>();
    _speech!.speak(
          word.term,
          accent: widget.coordinator.profile.ttsAccent,
          rate: slow ? 0.35 : 0.5,
        );
  }

  void _check() {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null || _diff != null) return;

    final typed = _inputCtrl.text.trim();
    final diff = alignCharacterDiff(word.term, typed);
    final exact = typed.toLowerCase() == word.term.trim().toLowerCase();
    if (!context.lexi.reduceMotion) {
      if (exact) {
        HapticFeedback.lightImpact();
      } else {
        HapticFeedback.heavyImpact();
      }
    }
    final ms = DateTime.now().difference(_shownAt).inMilliseconds;

    coord.recordAnswer(
      word: word,
      rating: exact ? fsrs.Rating.good : fsrs.Rating.again,
      durationMs: ms,
      subMode: 'audioDictation',
    );
    setState(() {
      _diff = diff;
      _isCorrect = exact;
    });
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
    _inputCtrl.clear();
    setState(() {
      _diff = null;
      _isCorrect = null;
      _hintUsedThisWord = false;
      _shownAt = DateTime.now();
    });
    _playWord(slow: false);
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return const SizedBox.shrink();

    final typed = _inputCtrl.text.trim();
    final targetLen = word.term.length;
    final boxSize = targetLen >= 12 ? 24.0 : (targetLen >= 9 ? 28.0 : 34.0);

    return SessionExitGuard(
      isAssessment: coord.isAssessment,
      child: Scaffold(
      resizeToAvoidBottomInset: true,
      appBar: AppBar(
        title: Text('ฝึกฟังและสะกดคำ (${coord.currentIndex + 1}/${coord.total})'),
        actions: [
          if (!coord.isAssessment && _hintsLeft > 0 && _diff == null && !_hintUsedThisWord)
            TextButton.icon(
              onPressed: _useHint,
              icon: const Icon(Icons.lightbulb_outline, size: 18),
              label: Text('ใบ้ ($_hintsLeft)'),
            ),
          TextButton(
            onPressed: () => setState(() => _skipAudioMode = !_skipAudioMode),
            child: Text(_skipAudioMode ? 'เปิดเสียง' : 'ข้ามเสียง'),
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
            if (!_skipAudioMode) ...[
              Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  gradient: const LinearGradient(
                    colors: [Color(0xFF1E1B4B), Color(0xFF312E81)],
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                  ),
                  borderRadius: BorderRadius.circular(18),
                ),
                child: Column(
                  children: [
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        const Expanded(
                          child: Text(
                            'ฟังเสียงแล้วสะกดให้ถูกต้อง',
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: TextStyle(
                              color: Colors.white,
                              fontWeight: FontWeight.w700,
                              fontSize: 13,
                            ),
                          ),
                        ),
                        const SizedBox(width: 8),
                        Material(
                          color: const Color(0xFF065F46),
                          borderRadius: BorderRadius.circular(999),
                          child: InkWell(
                            borderRadius: BorderRadius.circular(999),
                            onTap: () => _playWord(slow: true),
                            child: Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 12,
                                vertical: 6,
                              ),
                              decoration: BoxDecoration(
                                borderRadius: BorderRadius.circular(999),
                                border: Border.all(
                                  color: const Color(0xFF34D399),
                                ),
                              ),
                              child: const Row(
                                mainAxisSize: MainAxisSize.min,
                                children: [
                                  Icon(
                                    Icons.slow_motion_video_rounded,
                                    size: 14,
                                    color: Colors.white,
                                  ),
                                  SizedBox(width: 4),
                                  Text(
                                    'ช้า 0.8x',
                                    style: TextStyle(
                                      color: Colors.white,
                                      fontWeight: FontWeight.w800,
                                      fontSize: 12,
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 12),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        for (final h in const [12.0, 22.0, 16.0, 26.0])
                          Container(
                            width: 4,
                            height: h,
                            margin: const EdgeInsets.symmetric(horizontal: 3),
                            decoration: BoxDecoration(
                              color: const Color(0xFF818CF8),
                              borderRadius: BorderRadius.circular(99),
                            ),
                          ),
                        const SizedBox(width: 12),
                        FilledButton(
                          style: FilledButton.styleFrom(
                            shape: const CircleBorder(),
                            padding: const EdgeInsets.all(14),
                            backgroundColor: const Color(0xFF4F46E5),
                          ),
                          onPressed: () => _playWord(slow: false),
                          child: const Icon(
                            Icons.volume_up_rounded,
                            color: Colors.white,
                            size: 26,
                          ),
                        ),
                        const SizedBox(width: 12),
                        for (final h in const [26.0, 16.0, 22.0, 12.0])
                          Container(
                            width: 4,
                            height: h,
                            margin: const EdgeInsets.symmetric(horizontal: 3),
                            decoration: BoxDecoration(
                              color: const Color(0xFF34D399),
                              borderRadius: BorderRadius.circular(99),
                            ),
                          ),
                      ],
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      'แตะปุ่มกลางเพื่อฟังซ้ำได้ไม่จำกัด',
                      style: TextStyle(color: Color(0xFFCBD5E1), fontSize: 11),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 12),
            ],
            AppCard(
              child: Column(
                children: [
                  Text(
                    'คำใบ้ความหมาย: "${word.meaningTh}" (${word.term.length} ตัวอักษร)',
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      fontWeight: FontWeight.w800,
                      fontSize: 15,
                    ),
                  ),
                  const SizedBox(height: 14),
                  // Auto-Scale / Wrap Keycap Box (12-15 chars safe on 360px)
                  Wrap(
                    alignment: WrapAlignment.center,
                    spacing: 4,
                    runSpacing: 6,
                    children: _diff == null
                        ? List.generate(targetLen, (i) {
                            final ch = i < typed.length ? typed[i] : '';
                            return Container(
                              width: boxSize,
                              height: boxSize + 6,
                              alignment: Alignment.center,
                              decoration: BoxDecoration(
                                color: c.canvas,
                                borderRadius: BorderRadius.circular(8),
                                border: Border.all(
                                  color: ch.isNotEmpty ? c.primary : c.border,
                                  width: 1.4,
                                ),
                              ),
                              child: Text(
                                ch,
                                style: TextStyle(
                                  fontWeight: FontWeight.w800,
                                  fontSize: boxSize * 0.56,
                                  color: c.ink,
                                ),
                              ),
                            );
                          })
                        : _diff!.map((tok) {
                            final (bg, fg) = switch (tok.op) {
                              DiffOp.match => (c.correctBg, c.correct),
                              DiffOp.missing => (c.warningBg, c.warning),
                              DiffOp.wrong || DiffOp.extra => (c.errorBg, c.error),
                            };
                            return Container(
                              width: boxSize,
                              height: boxSize + 6,
                              alignment: Alignment.center,
                              decoration: BoxDecoration(
                                color: bg,
                                borderRadius: BorderRadius.circular(8),
                                border: Border.all(color: fg),
                              ),
                              child: Text(
                                tok.op == DiffOp.missing
                                    ? '_${tok.char}'
                                    : tok.char,
                                style: TextStyle(
                                  fontWeight: FontWeight.w800,
                                  fontSize: boxSize * 0.48,
                                  color: fg,
                                  decoration: tok.op == DiffOp.extra
                                      ? TextDecoration.lineThrough
                                      : null,
                                ),
                              ),
                            );
                          }).toList(),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),
            TextField(
              controller: _inputCtrl,
              enabled: _diff == null,
              autocorrect: false,
              enableSuggestions: false,
              textInputAction: TextInputAction.done,
              onChanged: (_) => setState(() {}),
              onSubmitted: (_) => _check(),
              decoration: const InputDecoration(
                labelText: 'พิมพ์คำศัพท์ที่ได้ยิน',
                hintText: 'สะกดคำภาษาอังกฤษที่นี่',
              ),
            ),
            if (_diff != null) ...[
              const SizedBox(height: 12),
              AppCard(
                color: _isCorrect == true ? c.correctBg : c.errorBg,
                child: Text(
                  _isCorrect == true
                      ? 'สะกดคำถูกต้อง (${word.term})'
                      : 'คำที่ถูกต้องคือ "${word.term}" (สีเหลือง: ตัวอักษรตกหล่น · สีแดง: สะกดผิดหรือเกิน)',
                  style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: _isCorrect == true ? c.correct : c.error,
                  ),
                ),
              ),
            ],
          ],
        ),
      ),
      bottomNavigationBar: Padding(
        padding: EdgeInsets.fromLTRB(
          20,
          8,
          20,
          MediaQuery.of(context).viewInsets.bottom + 14,
        ),
        child: FilledButton(
          onPressed: _diff == null
              ? (typed.isEmpty ? null : _check)
              : _goNext,
          child: Text(
            _diff == null
                ? 'ตรวจคำสะกด'
                : 'ข้อถัดไป (${coord.currentIndex + 1}/${coord.total}) →',
          ),
        ),
      ),
    ),
    );
  }
}
