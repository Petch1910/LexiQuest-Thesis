import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/home/home_empty_state.dart';
import 'package:vocab_learning_app/features/motivation/analytics_screen.dart';
import 'package:vocab_learning_app/features/motivation/quests_badges_screen.dart';
import 'package:vocab_learning_app/features/motivation/reward_shop_screen.dart';
import 'package:vocab_learning_app/features/practice/flashcard_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';

/// Screen 05: Unified Today Home (FigCraft V6.4 Parity)
/// - Compact header + Goal Ring + SyncPill
/// - Mon-Sun 7-day Streak Bar
/// - Dark Indigo Hero CTA strictly above the fold on 360x800
/// - Word of the Day with 1-tap TTS
/// - 2x2 Bento with live Mini 5-Level FSRS Bar Chart
class UnifiedHomeScreen extends StatelessWidget {
  const UnifiedHomeScreen({
    super.key,
    required this.uid,
    required this.profile,
    required this.words,
    required this.logs,
    required this.onSwitchTab,
  });

  final String uid;
  final UserProfile profile;
  final List<VocabCard> words;
  final List<ReviewLogEntry> logs;
  final ValueChanged<int> onSwitchTab;

  void _startQuickReview(BuildContext context, List<VocabCard> batch) {
    final coord = ReviewSessionCoordinator(
      uid: uid,
      kind: SessionKind.practice,
      mode: PracticeMode.flashcard,
      words: batch,
      allPoolWords: words,
      profile: profile,
      firestoreService: context.read<FirestoreService>(),
    );
    Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => FlashcardScreen(coordinator: coord)),
    );
  }

  @override
  Widget build(BuildContext context) {
    if (words.isEmpty) {
      return HomeEmptyState(
        uid: uid,
        outfit: profile.equippedLexiOutfit,
      );
    }

    final c = context.lexi;
    final sync = context.watch<SyncController>();
    final speech = Provider.of<SpeechService?>(context, listen: false);

    final dueWords = words.where((w) => FsrsHelper.isWordDue(w)).toList();
    final reviewBatch = (dueWords.isNotEmpty ? dueWords : words)
        .take(math.min(profile.dailyGoal, 15))
        .toList();
    final estMinutes = math.max(1, (reviewBatch.length * 25 / 60).ceil());
    final todayKey = FirestoreService.todayDateKey();
    final todayCount = logs
        .where((l) => FirestoreService.todayDateKey(l.reviewedAt) == todayKey)
        .length;
    final goalProgress =
        (todayCount / math.max(1, profile.dailyGoal)).clamp(0.0, 1.0);

    // Mon-Sun active days in current week
    final now = DateTime.now();
    final monday = now.subtract(Duration(days: now.weekday - 1));
    final logDateKeys =
        logs.map((l) => FirestoreService.todayDateKey(l.reviewedAt)).toSet();
    const dayLabels = ['จ', 'อ', 'พ', 'พฤ', 'ศ', 'ส', 'อา'];

    // Word of the Day (deterministic per day)
    final wordOfDay = words[now.day % words.length];

    // 5-level distribution for Mini Chart
    final lvlCounts = List<int>.filled(5, 0);
    for (final w in words) {
      lvlCounts[(w.memoryLevel - 1).clamp(0, 4)]++;
    }
    final maxLvl = lvlCounts.fold<int>(1, math.max);
    final masteredPct = words.isEmpty
        ? 0
        : ((words.where((w) => w.memoryLevel >= 4).length / words.length) * 100)
            .round();
    final wrongCount = words.where((w) => w.wrongCount > 0).length;

    final isDark = c.brightness == Brightness.dark;
    final heroStart = c.heroStart;
    final heroEnd = c.heroEnd;

    return SafeArea(
      child: ListView(
        padding: const EdgeInsets.fromLTRB(16, 10, 16, 20),
        children: [
          // 1. Compact Header: Lexi + Name + SyncPill + Daily Goal Ring
          Row(
            children: [
              LexiMascot(
                outfit: profile.equippedLexiOutfit,
                size: 38,
                cheer: dueWords.isEmpty,
              ),
              const SizedBox(width: 8),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'สวัสดี, ${profile.displayName}',
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: Theme.of(context)
                          .textTheme
                          .titleSmall
                          ?.copyWith(fontWeight: FontWeight.w800),
                    ),
                    const SizedBox(height: 2),
                    Wrap(
                      spacing: 6,
                      runSpacing: 4,
                      crossAxisAlignment: WrapCrossAlignment.center,
                      children: [
                        Text(
                          'Lv.${profile.level} · ${profile.spendablePoints} แต้ม',
                          style: TextStyle(color: c.mutedInk, fontSize: 11),
                        ),
                        SyncPill(status: sync.status, label: sync.labelTh),
                      ],
                    ),
                  ],
                ),
              ),
              const SizedBox(width: 8),
              SizedBox(
                width: 44,
                height: 44,
                child: Stack(
                  alignment: Alignment.center,
                  children: [
                    CircularProgressIndicator(
                      value: goalProgress,
                      strokeWidth: 4,
                      backgroundColor: c.border,
                      color: c.primary,
                    ),
                    Text(
                      '$todayCount/${profile.dailyGoal}',
                      style: TextStyle(
                        fontSize: 9,
                        fontWeight: FontWeight.w800,
                        color: c.ink,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),

          // 2. Mon-Sun 7-Day Streak Strip
          AppCard(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
            child: Row(
              children: [
                Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Icon(
                      Icons.local_fire_department_rounded,
                      size: 16,
                      color: c.warning,
                    ),
                    const SizedBox(width: 2),
                    Text(
                      '${profile.streakDays} วัน',
                      style: TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.w800,
                        color: c.warning,
                      ),
                    ),
                  ],
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: List.generate(7, (i) {
                      final d = monday.add(Duration(days: i));
                      final key = FirestoreService.todayDateKey(d);
                      final active = logDateKeys.contains(key);
                      final isToday = key == todayKey;
                      return Container(
                        width: 26,
                        height: 24,
                        alignment: Alignment.center,
                        decoration: BoxDecoration(
                          color: active
                              ? c.warning
                              : (isToday
                                  ? c.warningBg
                                  : c.canvas),
                          borderRadius: BorderRadius.circular(999),
                          border: isToday
                              ? Border.all(color: c.warning, width: 1.4)
                              : null,
                        ),
                        child: Text(
                          dayLabels[i],
                          style: TextStyle(
                            fontSize: 10,
                            fontWeight: FontWeight.w800,
                            color: active ? Colors.white : c.mutedInk,
                          ),
                        ),
                      );
                    }),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 10),

          // 3. Dark Indigo Dominant Hero CTA (Strictly above the fold on 360x800)
          Container(
            key: const Key('hero_review_card'),
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              gradient: LinearGradient(
                colors: [heroStart, heroEnd],
                begin: Alignment.topLeft,
                end: Alignment.bottomRight,
              ),
              borderRadius: BorderRadius.circular(18),
              border: isDark ? Border.all(color: c.primary) : null,
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Align(
                  alignment: Alignment.centerLeft,
                  child: Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                    decoration: BoxDecoration(
                      color: const Color(0xFFF59E0B).withValues(alpha: 0.22),
                      borderRadius: BorderRadius.circular(999),
                    ),
                    child: Text(
                      dueWords.isNotEmpty
                          ? 'ช่วงเวลาที่เหมาะสมสำหรับการทบทวน · ถึงรอบ ${dueWords.length} คำ'
                          : 'ทบทวนเพื่อเสริมสร้างความจำระยะยาว',
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.w800,
                        color: Color(0xFFFDE68A),
                      ),
                    ),
                  ),
                ),
                const SizedBox(height: 8),
                Text(
                  'ทบทวน ${reviewBatch.length} คำที่ถึงรอบวันนี้',
                  style: const TextStyle(
                    color: Colors.white,
                    fontSize: 18,
                    fontWeight: FontWeight.w800,
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  'ทบทวนก่อนลืม ใช้เวลาประมาณ $estMinutes นาที · รับเพิ่ม ${reviewBatch.length * 10} คะแนน',
                  style: const TextStyle(
                    color: Color(0xFFCBD5E1),
                    fontSize: 12,
                  ),
                ),
                const SizedBox(height: 12),
                FilledButton.icon(
                  key: const Key('hero_review_cta'),
                  style: FilledButton.styleFrom(
                    backgroundColor: const Color(0xFF047857),
                    foregroundColor: Colors.white,
                  ),
                  onPressed: () => _startQuickReview(context, reviewBatch),
                  icon: const Icon(Icons.play_arrow_rounded),
                  label: Text(
                    'เริ่มทบทวนวันนี้ (${reviewBatch.length} คำ · ประมาณ $estMinutes นาที)',
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 10),

          // 4. Word of the Day ("คำแนะนำวันนี้") with 1-tap TTS
          AppCard(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            child: Row(
              children: [
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'คำแนะนำวันนี้',
                        style: TextStyle(
                          fontSize: 11,
                          fontWeight: FontWeight.w800,
                          color: c.primary,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        '${wordOfDay.term} · ${wordOfDay.meaningTh}',
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: const TextStyle(
                          fontWeight: FontWeight.w800,
                          fontSize: 14,
                        ),
                      ),
                      if (wordOfDay.exampleEn.isNotEmpty)
                        Text(
                          wordOfDay.exampleEn,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(color: c.mutedInk, fontSize: 11),
                        ),
                    ],
                  ),
                ),
                IconButton.filledTonal(
                  tooltip: 'ฟังเสียงคำแนะนำวันนี้',
                  onPressed: speech == null
                      ? null
                      : () => speech.speak(
                            wordOfDay.term,
                            accent: profile.ttsAccent,
                          ),
                  icon: const Icon(Icons.volume_up_rounded, size: 20),
                ),
              ],
            ),
          ),
          const SizedBox(height: 10),

          // 5. 2x2 Bento Grid (Mini 5-Level Chart + Exam Hub + Quests + Shop)
          GridView.count(
            crossAxisCount: 2,
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            mainAxisSpacing: 10,
            crossAxisSpacing: 10,
            childAspectRatio: 1.35,
            children: [
              // Top-left: Mini 5-Bar Memory Chart -> Analytics (19)
              AppCard(
                onTap: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => AnalyticsScreen(
                      words: words,
                      logs: logs,
                      profile: profile,
                    ),
                  ),
                ),
                padding: const EdgeInsets.all(12),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'ระดับความจำ',
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style:
                          TextStyle(fontWeight: FontWeight.w800, fontSize: 13),
                    ),
                    Text(
                      'จำแม่น $masteredPct% · ดูกราฟ',
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: TextStyle(color: c.mutedInk, fontSize: 10),
                    ),
                    const Spacer(),
                    SizedBox(
                      height: 36,
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.end,
                        children: List.generate(5, (i) {
                          final frac = (lvlCounts[i] / maxLvl).clamp(0.18, 1.0);
                          return Expanded(
                            child: Padding(
                              padding: const EdgeInsets.symmetric(horizontal: 2),
                              child: FractionallySizedBox(
                                heightFactor: frac,
                                child: Container(
                                  decoration: BoxDecoration(
                                    color: c.memoryColor(i + 1),
                                    borderRadius: BorderRadius.circular(4),
                                  ),
                                ),
                              ),
                            ),
                          );
                        }),
                      ),
                    ),
                  ],
                ),
              ),
              _BentoCard(
                icon: Icons.sports_esports_outlined,
                title: 'คลังแบบฝึกหัด',
                subtitle: wrongCount > 0
                    ? '6 โหมดฝึก · ซ่อม $wrongCount คำ'
                    : '6 โหมดฝึก · แบบทดสอบ',
                accent: c.primary,
                onTap: () => onSwitchTab(2),
              ),
              _BentoCard(
                icon: Icons.emoji_events_outlined,
                title: 'ภารกิจ & เหรียญ',
                subtitle: 'Lv.${profile.level} · ${profile.xp} XP',
                accent: c.warning,
                onTap: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => QuestsBadgesScreen(
                      uid: uid,
                      profile: profile,
                      words: words,
                    ),
                  ),
                ),
              ),
              _BentoCard(
                icon: Icons.storefront_outlined,
                title: 'ร้านค้ารางวัล',
                subtitle: '${profile.spendablePoints} แต้มใช้แลก',
                accent: c.correct,
                onTap: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => RewardShopScreen(
                      uid: uid,
                      profile: profile,
                    ),
                  ),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}

class _BentoCard extends StatelessWidget {
  const _BentoCard({
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.onTap,
    this.accent,
  });

  final IconData icon;
  final String title;
  final String subtitle;
  final VoidCallback onTap;
  final Color? accent;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final tint = accent ?? c.primary;
    final isDark = c.brightness == Brightness.dark;
    return AppCard(
      onTap: onTap,
      padding: const EdgeInsets.all(12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Container(
            width: 40,
            height: 40,
            decoration: BoxDecoration(
              color: tint.withValues(alpha: isDark ? 0.22 : 0.14),
              borderRadius: BorderRadius.circular(11),
            ),
            child: Icon(icon, color: tint, size: 22),
          ),
          Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style:
                    const TextStyle(fontWeight: FontWeight.w800, fontSize: 13),
              ),
              Text(
                subtitle,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(color: c.mutedInk, fontSize: 11),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
