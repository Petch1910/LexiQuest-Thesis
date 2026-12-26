import 'dart:async';
import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:fsrs/fsrs.dart' as fsrs;
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/features/practice/celebration_score_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

class _PairTile {
  const _PairTile({
    required this.tileId,
    required this.word,
    required this.text,
    required this.isTerm,
  });

  final String tileId;
  final VocabCard word;
  final String text;
  final bool isTerm;
}

/// Screen 16: Instant-Match Pairs (No Confirm Button) + 3 Hearts + Timer
class MatchingPairsScreen extends StatefulWidget {
  const MatchingPairsScreen({
    super.key,
    required this.coordinator,
  });

  final ReviewSessionCoordinator coordinator;

  @override
  State<MatchingPairsScreen> createState() => _MatchingPairsScreenState();
}

class _MatchingPairsScreenState extends State<MatchingPairsScreen> {
  final _rng = math.Random();
  late List<_PairTile> _tiles;
  final Set<String> _matchedTileIds = {};
  _PairTile? _firstPicked;
  String? _mismatchBanner;
  int _hearts = 3;
  int _elapsedSec = 0;
  Timer? _clock;

  @override
  void initState() {
    super.initState();
    final seenMeanings = <String>{};
    final batch = <VocabCard>[];
    for (final w in widget.coordinator.words) {
      if (seenMeanings.add(w.meaningTh.trim().toLowerCase())) {
        batch.add(w);
        if (batch.length == 6) break;
      }
    }
    final enTiles = batch
        .map((w) => _PairTile(
              tileId: 'en_${w.id}',
              word: w,
              text: w.term,
              isTerm: true,
            ))
        .toList()
      ..shuffle(_rng);
    final thTiles = batch
        .map((w) => _PairTile(
              tileId: 'th_${w.id}',
              word: w,
              text: w.meaningTh,
              isTerm: false,
            ))
        .toList()
      ..shuffle(_rng);
    // Keep English on the left column and Thai on the right column for faster scanning
    _tiles = [
      for (var i = 0; i < batch.length; i++) ...[enTiles[i], thTiles[i]],
    ];

    _clock = Timer.periodic(const Duration(seconds: 1), (_) {
      if (mounted) setState(() => _elapsedSec++);
    });
  }

  @override
  void dispose() {
    _clock?.cancel();
    super.dispose();
  }

  void _tapTile(_PairTile tile) {
    if (_matchedTileIds.contains(tile.tileId)) return;
    if (_firstPicked == null) {
      setState(() {
        _firstPicked = tile;
        _mismatchBanner = null;
      });
      return;
    }

    if (_firstPicked!.tileId == tile.tileId) {
      setState(() => _firstPicked = null);
      return;
    }

    // Instant match on 2nd tap — zero confirm button!
    final first = _firstPicked!;
    final isPair = first.isTerm != tile.isTerm &&
        (first.word.id == tile.word.id ||
            first.word.meaningTh.trim() == tile.word.meaningTh.trim());

    if (isPair) {
      if (!context.lexi.reduceMotion) HapticFeedback.lightImpact();
      widget.coordinator.recordAnswer(
        word: tile.word,
        rating: fsrs.Rating.good,
        durationMs: 1500,
        subMode: 'matchingPairs',
      );
      setState(() {
        _matchedTileIds.add(first.tileId);
        _matchedTileIds.add(tile.tileId);
        _firstPicked = null;
        _mismatchBanner = null;
      });

      if (_matchedTileIds.length >= _tiles.length) {
        _finish();
      }
    } else {
      if (!context.lexi.reduceMotion) HapticFeedback.heavyImpact();
      widget.coordinator.recordAnswer(
        word: first.word,
        rating: fsrs.Rating.again,
        durationMs: 1500,
        subMode: 'matchingPairs',
      );
      setState(() {
        _hearts--;
        _firstPicked = null;
        _mismatchBanner = 'ยังไม่ตรงคู่! เสีย 1 หัวใจ';
      });
      if (_hearts <= 0) {
        _finish();
      }
    }
  }

  void _finish() {
    _clock?.cancel();
    widget.coordinator.finishEarly();
    Navigator.of(context).pushReplacement(
      MaterialPageRoute(
        builder: (_) => CelebrationScoreScreen(coordinator: widget.coordinator),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return SessionExitGuard(
      isAssessment: widget.coordinator.isAssessment,
      child: Scaffold(
      appBar: AppBar(
        title: const Text('จับคู่คำศัพท์ (แตะจับคู่ทันที)'),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 14),
            child: Row(
              children: [
                ...List.generate(
                  3,
                  (i) => Icon(
                    i < _hearts ? Icons.favorite_rounded : Icons.favorite_border,
                    color: c.error,
                    size: 20,
                  ),
                ),
                const SizedBox(width: 8),
                Text(
                  '$_elapsedSec วิ',
                  style: TextStyle(
                    fontWeight: FontWeight.w800,
                    color: c.mutedInk,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
      body: SafeArea(
        child: Column(
          children: [
            if (_mismatchBanner != null)
              Container(
                width: double.infinity,
                color: c.errorBg,
                padding: const EdgeInsets.symmetric(vertical: 8),
                child: Text(
                  _mismatchBanner!,
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    color: c.error,
                    fontWeight: FontWeight.w700,
                  ),
                ),
              ),
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 4),
              child: Column(
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        'จับคู่แล้ว ${_matchedTileIds.length ~/ 2}/${_tiles.length ~/ 2} คู่',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w800,
                          color: c.primary,
                        ),
                      ),
                      const SizedBox(width: 8),
                      Flexible(
                        child: Text(
                          'แตะคำอังกฤษคู่กับความหมายไทย',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(fontSize: 11, color: c.mutedInk),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 6),
                  ClipRRect(
                    borderRadius: BorderRadius.circular(8),
                    child: LinearProgressIndicator(
                      value: _tiles.isEmpty
                          ? 0
                          : _matchedTileIds.length / _tiles.length,
                      minHeight: 6,
                    ),
                  ),
                  const SizedBox(height: 10),
                  Row(
                    children: [
                      Expanded(
                        child: Text(
                          'EN · คำศัพท์',
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            fontSize: 11,
                            fontWeight: FontWeight.w800,
                            color: c.primary,
                          ),
                        ),
                      ),
                      const SizedBox(width: 10),
                      Expanded(
                        child: Text(
                          'TH · ความหมาย',
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            fontSize: 11,
                            fontWeight: FontWeight.w800,
                            color: c.mutedInk,
                          ),
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            Expanded(
              child: GridView.builder(
                padding: const EdgeInsets.fromLTRB(16, 6, 16, 16),
                gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                  crossAxisCount: 2,
                  mainAxisSpacing: 10,
                  crossAxisSpacing: 10,
                  mainAxisExtent: 76,
                ),
                itemCount: _tiles.length,
                itemBuilder: (_, i) {
                  final tile = _tiles[i];
                  final matched = _matchedTileIds.contains(tile.tileId);
                  final selected = _firstPicked?.tileId == tile.tileId;
                  final isDark = c.brightness == Brightness.dark;
                  final baseBg = tile.isTerm
                      ? c.primary.withValues(alpha: isDark ? 0.14 : 0.06)
                      : c.surface;

                  final bg = matched
                      ? c.correctBg
                      : (selected ? c.primary.withValues(alpha: 0.16) : baseBg);
                  final border = matched
                      ? c.correct
                      : (selected ? c.primary : c.border);

                  return InkWell(
                    onTap: matched ? null : () => _tapTile(tile),
                    borderRadius: BorderRadius.circular(14),
                    child: Container(
                      alignment: Alignment.center,
                      padding: const EdgeInsets.all(10),
                      decoration: BoxDecoration(
                        color: bg,
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(
                          color: border,
                          width: selected ? 2 : 1.2,
                        ),
                      ),
                      child: Text(
                        tile.text,
                        textAlign: TextAlign.center,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(
                          fontWeight: FontWeight.w700,
                          color: matched ? c.correct : c.ink,
                        ),
                      ),
                    ),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    ),
    );
  }
}
