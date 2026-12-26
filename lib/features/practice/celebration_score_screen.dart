import 'dart:io';
import 'dart:ui' as ui;
import 'package:confetti/confetti.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:share_plus/share_plus.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/features/practice/meaning_quiz_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 18: Celebration Score + Real PB Comparison + 9:16 Share + 1-Tap Wrong-Word Fix
class CelebrationScoreScreen extends StatefulWidget {
  const CelebrationScoreScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<CelebrationScoreScreen> createState() => _CelebrationScoreScreenState();
}

class _CelebrationScoreScreenState extends State<CelebrationScoreScreen> {
  final _shareKey = GlobalKey();
  late final ConfettiController _confetti;
  String? _commitError;
  bool _committing = true;

  @override
  void initState() {
    super.initState();
    _confetti = ConfettiController(duration: const Duration(seconds: 2));
    WidgetsBinding.instance.addPostFrameCallback((_) => _initCommit());
  }

  Future<void> _initCommit() async {
    if (!mounted) return;
    setState(() {
      _committing = true;
      _commitError = null;
    });
    if (!context.lexi.reduceMotion && !widget.coordinator.isAssessment) {
      _confetti.play();
    }
    try {
      await widget.coordinator.commitOnce();
    } catch (e) {
      if (mounted) setState(() => _commitError = e.toString());
    } finally {
      if (mounted) setState(() => _committing = false);
    }
  }

  @override
  void dispose() {
    _confetti.dispose();
    super.dispose();
  }

  String _fmtSec(int sec) {
    final m = (sec ~/ 60).toString().padLeft(2, '0');
    final s = (sec % 60).toString().padLeft(2, '0');
    return '$m:$s';
  }

  Future<void> _share9x16Card() async {
    final coord = widget.coordinator;
    final textSummary =
        'LexiQuest: ฉันทำได้ ${coord.correctCount}/${coord.total} ข้อ ในเวลา ${_fmtSec(coord.elapsedSeconds)} (+${coord.earnedPoints} แต้ม)';
    try {
      final boundary =
          _shareKey.currentContext?.findRenderObject() as RenderRepaintBoundary?;
      if (boundary != null) {
        final image = await boundary.toImage(pixelRatio: 2.0);
        final byteData = await image.toByteData(format: ui.ImageByteFormat.png);
        if (byteData != null) {
          final file = File('${Directory.systemTemp.path}/lexiquest_score_9x16.png');
          await file.writeAsBytes(byteData.buffer.asUint8List());
          await SharePlus.instance.share(
            ShareParams(
              files: [XFile(file.path)],
              text: textSummary,
            ),
          );
          return;
        }
      }
    } catch (_) {}
    await SharePlus.instance.share(ShareParams(text: textSummary));
  }

  void _startWrongWordClinic() {
    final coord = widget.coordinator;
    if (coord.wrongWords.isEmpty) return;
    final nextCoord = ReviewSessionCoordinator(
      uid: coord.uid,
      kind: SessionKind.wrongClinic,
      mode: PracticeMode.meaningQuiz,
      words: coord.wrongWords,
      allPoolWords: coord.allPoolWords,
      profile: coord.updatedProfile,
      firestoreService: coord.firestoreService,
    );
    Navigator.of(context).pushReplacement(
      MaterialPageRoute(
        builder: (_) => MeaningQuizScreen(coordinator: nextCoord),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final coord = widget.coordinator;
    final prevBest = coord.profile.bestSessionSeconds;
    final elapsed = coord.elapsedSeconds;
    final fasterBy = (prevBest != null && elapsed < prevBest)
        ? prevBest - elapsed
        : null;
    final isPerfect = coord.total > 0 && coord.wrongWords.isEmpty;

    return Scaffold(
      appBar: AppBar(
        title: Text(
          coord.isAssessment ? 'บันทึกผลแบบทดสอบ' : 'สรุปผลการฝึกฝน',
        ),
        automaticallyImplyLeading: false,
      ),
      body: Stack(
        alignment: Alignment.topCenter,
        children: [
          ListView(
            padding: const EdgeInsets.all(20),
            children: [
              if (_commitError != null) ...[
                AppCard(
                  color: c.errorBg,
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(_commitError!, style: TextStyle(color: c.error)),
                      const SizedBox(height: 8),
                      TextButton.icon(
                        onPressed: _committing ? null : _initCommit,
                        icon: const Icon(Icons.refresh_rounded),
                        label: const Text('ลองบันทึกใหม่'),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 12),
              ],
              RepaintBoundary(
                key: _shareKey,
                child: AppCard(
                  child: Column(
                    children: [
                      LexiMascot(
                        outfit: coord.profile.equippedLexiOutfit,
                        size: 78,
                        cheer: true,
                      ),
                      const SizedBox(height: 10),
                      if (coord.isAssessment) ...[
                        Text(
                          coord.kind == SessionKind.preTest
                              ? 'บันทึก Pre-test เรียบร้อยแล้ว'
                              : 'บันทึก Post-test เรียบร้อยแล้ว',
                          style: Theme.of(context)
                              .textTheme
                              .titleLarge
                              ?.copyWith(fontWeight: FontWeight.w800),
                        ),
                        const SizedBox(height: 6),
                        Text(
                          'คะแนน ${coord.correctCount}/${coord.total} · เวลา ${_fmtSec(elapsed)}\nผลคะแนนแบบทดสอบถูกบันทึกแยกจากประวัติการฝึกทบทวนตามระเบียบวิธีวิจัย',
                          textAlign: TextAlign.center,
                          style: TextStyle(color: c.mutedInk, fontSize: 13),
                        ),
                      ] else ...[
                        if (isPerfect)
                          Container(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 12,
                              vertical: 5,
                            ),
                            decoration: BoxDecoration(
                              color: c.correctBg,
                              borderRadius: BorderRadius.circular(999),
                            ),
                            child: Text(
                              'ยอดเยี่ยม! ตอบถูกครบทุกข้อ',
                              style: TextStyle(
                                color: c.correct,
                                fontWeight: FontWeight.w800,
                              ),
                            ),
                          ),
                        const SizedBox(height: 8),
                        Text(
                          '${coord.correctCount} / ${coord.total} ข้อถูกต้อง',
                          style: Theme.of(context)
                              .textTheme
                              .headlineSmall
                              ?.copyWith(fontWeight: FontWeight.w800),
                        ),
                        const SizedBox(height: 8),
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                          children: [
                            _StatChip(
                              label: 'แต้มที่ได้',
                              value: '+${coord.earnedPoints}',
                              color: c.primary,
                            ),
                            _StatChip(
                              label: 'XP',
                              value: '+${coord.earnedXp}',
                              color: c.correct,
                            ),
                            _StatChip(
                              label: 'คอมโบสูงสุด',
                              value: '${coord.maxCombo}x',
                              color: c.warning,
                            ),
                          ],
                        ),
                        const SizedBox(height: 14),
                        Container(
                          width: double.infinity,
                          padding: const EdgeInsets.all(12),
                          decoration: BoxDecoration(
                            color: c.canvas,
                            borderRadius: BorderRadius.circular(12),
                          ),
                          child: Text(
                            fasterBy != null
                                ? 'ทำสถิติเวลาใหม่! ${_fmtSec(prevBest!)} → ${_fmtSec(elapsed)} (เร็วขึ้น $fasterBy วินาที)'
                                : 'เวลาที่ใช้ในรอบนี้: ${_fmtSec(elapsed)}',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              fontWeight: FontWeight.w700,
                              color: fasterBy != null ? c.correct : c.ink,
                              fontSize: 13,
                            ),
                          ),
                        ),
                      ],
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 16),
              if (!coord.isAssessment && coord.wrongWords.isNotEmpty) ...[
                FilledButton.icon(
                  style: FilledButton.styleFrom(
                    backgroundColor: c.error,
                    foregroundColor: c.onPrimary,
                  ),
                  onPressed: _committing ? null : _startWrongWordClinic,
                  icon: const Icon(Icons.healing_rounded),
                  label: Text(
                    'ซ่อม ${coord.wrongWords.length} คำที่ตอบผิดทันที',
                  ),
                ),
                const SizedBox(height: 10),
              ],
              if (!coord.isAssessment) ...[
                OutlinedButton.icon(
                  onPressed: _share9x16Card,
                  icon: const Icon(Icons.share_rounded),
                  label: const Text('แชร์ผลการฝึกฝน'),
                ),
                const SizedBox(height: 10),
              ],
              FilledButton(
                onPressed: _committing
                    ? null
                    : () =>
                        Navigator.of(context).popUntil((route) => route.isFirst),
                child: const Text('กลับหน้าหลัก'),
              ),
            ],
          ),
          if (!c.reduceMotion)
            ConfettiWidget(
              confettiController: _confetti,
              blastDirectionality: BlastDirectionality.explosive,
              shouldLoop: false,
            ),
        ],
      ),
    );
  }
}

class _StatChip extends StatelessWidget {
  const _StatChip({
    required this.label,
    required this.value,
    required this.color,
  });

  final String label;
  final String value;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return Column(
      children: [
        Text(
          value,
          style: TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w800,
            color: color,
          ),
        ),
        Text(label, style: TextStyle(fontSize: 11, color: c.mutedInk)),
      ],
    );
  }
}
