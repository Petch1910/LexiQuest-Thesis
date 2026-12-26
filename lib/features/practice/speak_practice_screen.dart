import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/utils/text_matching.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/practice/audio_dictation_screen.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 12: Word-Level Speak STT Practice + 1-Tap Dictation Fallback
class SpeakPracticeScreen extends StatefulWidget {
  const SpeakPracticeScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<SpeakPracticeScreen> createState() => _SpeakPracticeScreenState();
}

class _SpeakPracticeScreenState extends State<SpeakPracticeScreen> {
  String _recognized = '';
  SpeakMatchResult? _result;
  bool _sttUnavailable = false;
  DateTime _shownAt = DateTime.now();

  void _switchToDictation() {
    context.read<SpeechService>().stopListening();
    Navigator.of(context).pushReplacement(
      MaterialPageRoute(
        builder: (_) => AudioDictationScreen(coordinator: widget.coordinator),
      ),
    );
  }

  Future<void> _toggleListen() async {
    final speech = context.read<SpeechService>();
    final word = widget.coordinator.currentWord;
    if (word == null) return;

    if (speech.isListening) {
      await speech.stopListening();
      return;
    }

    setState(() {
      _recognized = '';
      _result = null;
    });

    final ok = await speech.startListening(
      localeId: widget.coordinator.profile.ttsAccent.replaceAll('-', '_'),
      onResult: (rec, alts, isFinal) {
        if (!mounted) return;
        final eval = evaluateWordMatch(word.term, rec, alts);
        if (isFinal && !context.lexi.reduceMotion) {
          if (eval.verdict == SpeakMatchVerdict.retry) {
            HapticFeedback.heavyImpact();
          } else {
            HapticFeedback.lightImpact();
          }
        }
        setState(() {
          _recognized = rec;
          _result = eval;
        });
      },
    );

    if (!ok && mounted) {
      setState(() => _sttUnavailable = true);
    }
  }

  void _skipWord() {
    context.read<SpeechService>().stopListening();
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
    setState(() {
      _recognized = '';
      _result = null;
      _shownAt = DateTime.now();
    });
  }

  void _commitAndNext() {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return;

    final rating = switch (_result?.verdict) {
      SpeakMatchVerdict.exact => fsrs.Rating.easy,
      SpeakMatchVerdict.close => fsrs.Rating.good,
      _ => fsrs.Rating.again,
    };
    final ms = DateTime.now().difference(_shownAt).inMilliseconds;
    coord.recordAnswer(
      word: word,
      rating: rating,
      durationMs: ms,
      subMode: 'speakPractice',
    );
    coord.advance();

    if (coord.isFinished) {
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(
          builder: (_) => CelebrationScoreScreen(coordinator: coord),
        ),
      );
      return;
    }

    setState(() {
      _recognized = '';
      _result = null;
      _shownAt = DateTime.now();
    });
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return const SizedBox.shrink();

    final speech = context.watch<SpeechService>();
    final isOnline = context.watch<SyncController>().isOnline;

    return SessionExitGuard(
      isAssessment: coord.isAssessment,
      child: Scaffold(
      appBar: AppBar(
        title: Text('ฝึกพูดและออกเสียง (${coord.currentIndex + 1}/${coord.total})'),
      ),
      body: SafeArea(
        child: ListView(
          padding: const EdgeInsets.all(20),
          children: [
            LinearProgressIndicator(
              value: (coord.currentIndex + 1) / coord.total,
              borderRadius: BorderRadius.circular(8),
            ),
            if (!isOnline || _sttUnavailable) ...[
              const SizedBox(height: 12),
              AppCard(
                color: c.warningBg,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(
                      _sttUnavailable
                          ? 'ไม่พบสิทธิ์การใช้งานไมโครโฟนหรือชุดข้อมูลรู้จำเสียงภาษาอังกฤษบนอุปกรณ์'
                          : 'ขณะนี้ไม่ได้เชื่อมต่ออินเทอร์เน็ต หากอุปกรณ์ไม่มีชุดข้อมูลรู้จำเสียงแบบออฟไลน์ ระบบอาจไม่สามารถตรวจเสียงพูดได้',
                      style: TextStyle(
                        color: c.warning,
                        fontWeight: FontWeight.w700,
                        fontSize: 12,
                      ),
                    ),
                    const SizedBox(height: 8),
                    FilledButton.tonal(
                      onPressed: _switchToDictation,
                      child: const Text('สลับไปโหมดสะกดคำ (ใช้งานออฟไลน์)'),
                    ),
                    if (_sttUnavailable) ...[
                      const SizedBox(height: 6),
                      OutlinedButton.icon(
                        onPressed: () async {
                          final ok = await launchUrl(
                            Uri.parse('package:com.example.vocab_learning_app'),
                            mode: LaunchMode.externalApplication,
                          );
                          if (!ok && context.mounted) {
                            ScaffoldMessenger.of(context).showSnackBar(
                              const SnackBar(
                                content: Text(
                                  'กรุณาไปที่ การตั้งค่าของเครื่อง → แอป → LexiQuest → การอนุญาต เพื่อเปิดสิทธิ์ไมโครโฟน',
                                ),
                              ),
                            );
                          }
                        },
                        icon: const Icon(Icons.settings_outlined, size: 18),
                        label: const Text('เปิดตั้งค่าสิทธิ์ไมโครโฟน'),
                      ),
                    ],
                  ],
                ),
              ),
            ],
            const SizedBox(height: 16),
            AppCard(
              padding: const EdgeInsets.all(22),
              child: Column(
                children: [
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
                  const SizedBox(height: 6),
                  Text(
                    word.meaningTh,
                    style: TextStyle(
                      color: c.primary,
                      fontWeight: FontWeight.w700,
                      fontSize: 16,
                    ),
                  ),
                  const SizedBox(height: 14),
                  Wrap(
                    alignment: WrapAlignment.center,
                    spacing: 8,
                    runSpacing: 8,
                    children: [
                      OutlinedButton.icon(
                        onPressed: () => speech.speak(
                          word.term,
                          accent: coord.profile.ttsAccent,
                          rate: 0.5,
                        ),
                        icon: const Icon(Icons.volume_up_rounded, size: 18),
                        label: const Text('ฟัง 1.0x'),
                      ),
                      OutlinedButton.icon(
                        onPressed: () => speech.speak(
                          word.term,
                          accent: coord.profile.ttsAccent,
                          rate: 0.35,
                        ),
                        icon: const Icon(Icons.slow_motion_video_rounded,
                            size: 18),
                        label: const Text('ช้า 0.8x'),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            const SizedBox(height: 22),
            Center(
              child: Container(
                width: 108,
                height: 108,
                alignment: Alignment.center,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: (speech.isListening ? c.error : c.primary)
                      .withValues(alpha: 0.14),
                ),
                child: SizedBox(
                  width: 80,
                  height: 80,
                  child: FilledButton(
                    style: FilledButton.styleFrom(
                      shape: const CircleBorder(),
                      backgroundColor: speech.isListening ? c.error : c.primary,
                    ),
                    onPressed: _toggleListen,
                    child: Icon(
                      speech.isListening
                          ? Icons.stop_rounded
                          : Icons.mic_rounded,
                      size: 34,
                    ),
                  ),
                ),
              ),
            ),
            const SizedBox(height: 8),
            Text(
              speech.isListening
                  ? 'กำลังรับฟังเสียง... กรุณาออกเสียงคำว่า "${word.term}"'
                  : 'แตะไมโครโฟนเพื่อเริ่มพูด',
              textAlign: TextAlign.center,
              style: TextStyle(color: c.mutedInk, fontSize: 12),
            ),
            if (_result != null) ...[
              const SizedBox(height: 16),
              AppCard(
                color: switch (_result!.verdict) {
                  SpeakMatchVerdict.exact => c.correctBg,
                  SpeakMatchVerdict.close => c.warningBg,
                  SpeakMatchVerdict.retry => c.errorBg,
                },
                child: Column(
                  children: [
                    Text(
                      switch (_result!.verdict) {
                        SpeakMatchVerdict.exact => 'ตรงคำเป้าหมาย! ยอดเยี่ยมมาก',
                        SpeakMatchVerdict.close =>
                          'ใกล้เคียงมาก! (ได้ยิน: "$_recognized")',
                        SpeakMatchVerdict.retry =>
                          'ลองพูดอีกครั้ง (ได้ยิน: "$_recognized")',
                      },
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontWeight: FontWeight.w800,
                        color: switch (_result!.verdict) {
                          SpeakMatchVerdict.exact => c.correct,
                          SpeakMatchVerdict.close => c.warning,
                          SpeakMatchVerdict.retry => c.error,
                        },
                      ),
                    ),
                    const SizedBox(height: 10),
                    FilledButton(
                      onPressed: _commitAndNext,
                      child: Text(
                        'ข้อถัดไป (${coord.currentIndex + 1}/${coord.total}) →',
                      ),
                    ),
                  ],
                ),
              ),
            ],
            const SizedBox(height: 20),
            OutlinedButton.icon(
              onPressed: _switchToDictation,
              icon: const Icon(Icons.keyboard_alt_outlined),
              label: const Text('ไม่สะดวกใช้เสียง? สลับไปโหมดสะกดคำ'),
            ),
            const SizedBox(height: 8),
            TextButton.icon(
              onPressed: _skipWord,
              icon: const Icon(Icons.skip_next_rounded, size: 18),
              label: const Text('ข้ามคำนี้ไปก่อน'),
            ),
          ],
        ),
      ),
    ),
    );
  }
}
