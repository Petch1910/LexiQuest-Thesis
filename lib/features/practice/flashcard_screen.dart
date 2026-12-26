import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 13: Single-Step 3D Flashcard
/// Swipe left = Again, Swipe right = Good, or tap 1 of 4 FSRS ratings to advance immediately.
class FlashcardScreen extends StatefulWidget {
  const FlashcardScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<FlashcardScreen> createState() => _FlashcardScreenState();
}

class _FlashcardScreenState extends State<FlashcardScreen>
    with SingleTickerProviderStateMixin {
  late final AnimationController _flipCtrl;
  bool _isFlipped = false;
  DateTime _cardShownAt = DateTime.now();

  @override
  void initState() {
    super.initState();
    _flipCtrl = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 340),
    );
  }

  @override
  void dispose() {
    _flipCtrl.dispose();
    super.dispose();
  }

  void _toggleFlip() {
    final reduceMotion = context.lexi.reduceMotion;
    if (!reduceMotion) HapticFeedback.selectionClick();
    setState(() => _isFlipped = !_isFlipped);
    if (reduceMotion) {
      _flipCtrl.value = _isFlipped ? 1.0 : 0.0;
    } else if (_isFlipped) {
      _flipCtrl.forward();
    } else {
      _flipCtrl.reverse();
    }
  }

  void _rateAndAdvance(fsrs.Rating rating) {
    final coord = widget.coordinator;
    final word = coord.currentWord;
    if (word == null) return;
    if (!context.lexi.reduceMotion) {
      if (rating == fsrs.Rating.again) {
        HapticFeedback.heavyImpact();
      } else {
        HapticFeedback.lightImpact();
      }
    }

    final elapsedMs = DateTime.now().difference(_cardShownAt).inMilliseconds;
    coord.recordAnswer(
      word: word,
      rating: rating,
      durationMs: elapsedMs,
      subMode: 'flashcard',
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
      _isFlipped = false;
      _flipCtrl.value = 0.0;
      _cardShownAt = DateTime.now();
    });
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
        title: Text('แฟลชการ์ด (${coord.currentIndex + 1}/${coord.total})'),
        actions: [
          if (coord.isComboMultiplierActive)
            Padding(
              padding: const EdgeInsets.only(right: 12),
              child: Chip(
                visualDensity: VisualDensity.compact,
                label: Text(
                  'คอมโบ x1.5',
                  style: TextStyle(
                    color: c.warning,
                    fontWeight: FontWeight.w800,
                    fontSize: 11,
                  ),
                ),
                backgroundColor: c.warningBg,
                side: BorderSide.none,
              ),
            ),
        ],
      ),
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              LinearProgressIndicator(
                value: (coord.currentIndex + 1) / coord.total,
                borderRadius: BorderRadius.circular(8),
              ),
              const SizedBox(height: 10),
              Row(
                children: [
                  Flexible(
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                          horizontal: 10, vertical: 4),
                      decoration: BoxDecoration(
                        color: c.errorBg,
                        borderRadius: BorderRadius.circular(999),
                      ),
                      child: Text(
                        '← ปัดซ้าย = ลืม',
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(
                          color: c.error,
                          fontWeight: FontWeight.w700,
                          fontSize: 11,
                        ),
                      ),
                    ),
                  ),
                  const Spacer(),
                  Flexible(
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                          horizontal: 10, vertical: 4),
                      decoration: BoxDecoration(
                        color: c.correctBg,
                        borderRadius: BorderRadius.circular(999),
                      ),
                      child: Text(
                        'ปัดขวา = พอได้ →',
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(
                          color: c.correct,
                          fontWeight: FontWeight.w700,
                          fontSize: 11,
                        ),
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 14),
              Expanded(
                child: Dismissible(
                  key: ValueKey('fc_${word.id}_${coord.currentIndex}'),
                  background: Container(
                    alignment: Alignment.centerLeft,
                    padding: const EdgeInsets.only(left: 24),
                    decoration: BoxDecoration(
                      color: c.correctBg,
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Text(
                      'พอได้ (Good)',
                      style: TextStyle(
                        color: c.correct,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                  secondaryBackground: Container(
                    alignment: Alignment.centerRight,
                    padding: const EdgeInsets.only(right: 24),
                    decoration: BoxDecoration(
                      color: c.errorBg,
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Text(
                      'ลืม (Again)',
                      style: TextStyle(
                        color: c.error,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                  onDismissed: (dir) {
                    if (dir == DismissDirection.startToEnd) {
                      _rateAndAdvance(fsrs.Rating.good);
                    } else {
                      _rateAndAdvance(fsrs.Rating.again);
                    }
                  },
                  child: GestureDetector(
                    onTap: _toggleFlip,
                    child: AnimatedBuilder(
                      animation: _flipCtrl,
                      builder: (_, _) {
                        final angle = _flipCtrl.value * math.pi;
                        final showBack = angle > math.pi / 2;
                        return Transform(
                          alignment: Alignment.center,
                          transform: Matrix4.identity()
                            ..setEntry(3, 2, 0.001)
                            ..rotateY(angle),
                          child: SizedBox.expand(
                            child: AppCard(
                              padding: const EdgeInsets.all(24),
                              child: Transform(
                                alignment: Alignment.center,
                                transform: Matrix4.identity()
                                  ..rotateY(showBack ? math.pi : 0),
                                child: showBack
                                  ? Column(
                                      mainAxisAlignment:
                                          MainAxisAlignment.center,
                                      children: [
                                        Text(
                                          word.term,
                                          style: TextStyle(
                                            color: c.mutedInk,
                                            fontWeight: FontWeight.w700,
                                          ),
                                        ),
                                        const SizedBox(height: 10),
                                        Text(
                                          word.meaningTh,
                                          textAlign: TextAlign.center,
                                          style: Theme.of(context)
                                              .textTheme
                                              .headlineMedium
                                              ?.copyWith(
                                                fontWeight: FontWeight.w800,
                                                color: c.primary,
                                              ),
                                        ),
                                        if (word.exampleEn.isNotEmpty) ...[
                                          const SizedBox(height: 16),
                                          Text(
                                            word.exampleEn,
                                            textAlign: TextAlign.center,
                                            style: const TextStyle(
                                              fontWeight: FontWeight.w600,
                                            ),
                                          ),
                                          if (word.exampleTh.isNotEmpty)
                                            Text(
                                              word.exampleTh,
                                              textAlign: TextAlign.center,
                                              style: TextStyle(
                                                color: c.mutedInk,
                                                fontSize: 12,
                                              ),
                                            ),
                                        ],
                                      ],
                                    )
                                  : Column(
                                      mainAxisAlignment:
                                          MainAxisAlignment.center,
                                      children: [
                                        Text(
                                          word.pos.toUpperCase(),
                                          style: TextStyle(
                                            color: c.primary,
                                            fontWeight: FontWeight.w800,
                                            fontSize: 12,
                                          ),
                                        ),
                                        const SizedBox(height: 10),
                                        Text(
                                          word.term,
                                          textAlign: TextAlign.center,
                                          style: Theme.of(context)
                                              .textTheme
                                              .headlineLarge
                                              ?.copyWith(
                                                fontWeight: FontWeight.w800,
                                              ),
                                        ),
                                        if (word.ipa.isNotEmpty) ...[
                                          const SizedBox(height: 6),
                                          Text(
                                            word.ipa,
                                            style: TextStyle(color: c.mutedInk),
                                          ),
                                        ],
                                        const SizedBox(height: 18),
                                        IconButton.filledTonal(
                                          tooltip: 'ฟังเสียงคำศัพท์',
                                          onPressed: () => speech.speak(
                                            word.term,
                                            accent: coord.profile.ttsAccent,
                                          ),
                                          icon:
                                              const Icon(Icons.volume_up_rounded),
                                        ),
                                        const SizedBox(height: 16),
                                        Text(
                                          'แตะการ์ดเพื่อพลิกดูความหมาย',
                                          style: TextStyle(
                                            color: c.mutedInk,
                                            fontSize: 12,
                                          ),
                                        ),
                                      ],
                                    ),
                              ),
                            ),
                          ),
                        );
                      },
                    ),
                  ),
                ),
              ),
              const SizedBox(height: 16),
              // Single-step 4 FSRS rating buttons with real FSRS interval preview
              Row(
                children: [
                  _RateButton(
                    label: 'ลืม',
                    interval: FsrsHelper.previewIntervalTh(word, fsrs.Rating.again),
                    color: c.error,
                    bg: c.errorBg,
                    onTap: () => _rateAndAdvance(fsrs.Rating.again),
                  ),
                  const SizedBox(width: 6),
                  _RateButton(
                    label: 'ยาก',
                    interval: FsrsHelper.previewIntervalTh(word, fsrs.Rating.hard),
                    color: c.warning,
                    bg: c.warningBg,
                    onTap: () => _rateAndAdvance(fsrs.Rating.hard),
                  ),
                  const SizedBox(width: 6),
                  _RateButton(
                    label: 'พอได้',
                    interval: FsrsHelper.previewIntervalTh(word, fsrs.Rating.good),
                    color: c.primary,
                    bg: c.surface,
                    onTap: () => _rateAndAdvance(fsrs.Rating.good),
                  ),
                  const SizedBox(width: 6),
                  _RateButton(
                    label: 'ง่าย',
                    interval: FsrsHelper.previewIntervalTh(word, fsrs.Rating.easy),
                    color: c.correct,
                    bg: c.correctBg,
                    onTap: () => _rateAndAdvance(fsrs.Rating.easy),
                  ),
                ],
              ),
            ],
          ),
        ),
      ),
    ),
    );
  }
}

class _RateButton extends StatelessWidget {
  const _RateButton({
    required this.label,
    required this.interval,
    required this.color,
    required this.bg,
    required this.onTap,
  });

  final String label;
  final String interval;
  final Color color;
  final Color bg;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) => Expanded(
        child: InkWell(
          onTap: onTap,
          borderRadius: BorderRadius.circular(12),
          child: Container(
            padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 4),
            decoration: BoxDecoration(
              color: bg,
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: color.withValues(alpha: 0.4)),
            ),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Text(
                  label,
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    color: color,
                    fontWeight: FontWeight.w800,
                    fontSize: 13,
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  interval,
                  textAlign: TextAlign.center,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(
                    color: color.withValues(alpha: 0.85),
                    fontSize: 10,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
        ),
      );
}
