import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';

/// Screen 20: Daily Quests (Idempotent Claim) + Level/XP + 4 Honor Badges
class QuestsBadgesScreen extends StatefulWidget {
  const QuestsBadgesScreen({
    super.key,
    required this.uid,
    required this.profile,
    required this.words,
  });

  final String uid;
  final UserProfile profile;
  final List<VocabCard> words;

  @override
  State<QuestsBadgesScreen> createState() => _QuestsBadgesScreenState();
}

class _QuestsBadgesScreenState extends State<QuestsBadgesScreen> {
  final Set<String> _claiming = {};
  late Stream<QuestDay> _questStream;
  late Stream<UserProfile?> _profileStream;

  @override
  void initState() {
    super.initState();
    final fs = context.read<FirestoreService>();
    _questStream = fs.watchTodayQuest(widget.uid);
    _profileStream = fs.watchProfile(widget.uid);
  }

  Future<void> _claim(
    QuestDay quest, {
    required String questId,
    required int rewardPts,
    required int rewardXp,
    required bool isOnline,
  }) async {
    if (!isOnline) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('กรุณาเชื่อมต่ออินเทอร์เน็ตเพื่อรับรางวัลภารกิจ'),
        ),
      );
      return;
    }
    if (_claiming.contains(questId)) return;
    setState(() => _claiming.add(questId));
    try {
      final ok = await context.read<FirestoreService>().claimQuestRewardAtomic(
            widget.uid,
            dateKey: quest.dateKey,
            questId: questId,
            rewardPoints: rewardPts,
            rewardXp: rewardXp,
          );
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(
              ok
                  ? 'รับรางวัล +$rewardPts แต้ม และ +$rewardXp XP แล้ว!'
                  : 'คุณรับรางวัลภารกิจนี้ไปแล้ววันนี้',
            ),
          ),
        );
      }
    } catch (_) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('ไม่สามารถรับรางวัลได้ชั่วคราว กรุณาลองใหม่อีกครั้ง'),
          ),
        );
      }
    } finally {
      if (mounted) setState(() => _claiming.remove(questId));
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final isOnline = context.watch<SyncController>().isOnline;
    final masteredL5 = widget.words.where((w) => w.memoryLevel == 5).length;

    return StreamBuilder<UserProfile?>(
      stream: _profileStream,
      initialData: widget.profile,
      builder: (_, profSnap) {
        final liveProfile = profSnap.data ?? widget.profile;
        final xpInLevel = liveProfile.xp % 100;

        final badges = [
          (
            title: 'ก้าวแรกสู่การเรียนรู้',
            desc: 'สะสมครบ 10 คำในคลัง',
            unlocked: widget.words.length >= 10,
            icon: Icons.auto_awesome_rounded,
          ),
          (
            title: 'ความสม่ำเสมอ 7 วัน',
            desc: 'ทบทวนต่อเนื่อง 7 วัน',
            unlocked: liveProfile.streakDays >= 7,
            icon: Icons.local_fire_department_rounded,
          ),
          (
            title: 'ผู้พิชิตความจำระยะยาว',
            desc: 'จำแม่นระดับ 5 ครบ 5 คำ',
            unlocked: masteredL5 >= 5,
            icon: Icons.psychology_rounded,
          ),
          (
            title: 'นักสะสมคลังคำศัพท์',
            desc: 'สะสมครบ 50 คำในคลัง',
            unlocked: widget.words.length >= 50,
            icon: Icons.workspace_premium_rounded,
          ),
        ];

        return Scaffold(
          appBar: AppBar(title: const Text('ภารกิจและเหรียญรางวัล')),
          body: StreamBuilder<QuestDay>(
            stream: _questStream,
        builder: (_, snap) {
          final q = snap.data ?? QuestDay(dateKey: FirestoreService.todayDateKey());
          final dailyQuests = [
            (
              id: 'q_review_10',
              title: 'ทบทวนคำศัพท์ครบ 10 คำวันนี้',
              progress: q.reviewsDone,
              target: 10,
              pts: 30,
              xp: 40,
            ),
            (
              id: 'q_correct_8',
              title: 'ตอบถูกต้องสะสม 8 ข้อวันนี้',
              progress: q.correctDone,
              target: 8,
              pts: 25,
              xp: 35,
            ),
            (
              id: 'q_modes_2',
              title: 'ฝึกอย่างน้อย 2 โหมดที่ต่างกัน',
              progress: q.modesUsed.length,
              target: 2,
              pts: 35,
              xp: 50,
            ),
          ];

          return ListView(
            padding: const EdgeInsets.all(16),
            children: [
              // Lv / XP Header
              AppCard(
                child: Row(
                  children: [
                    LexiMascot(
                      outfit: liveProfile.equippedLexiOutfit,
                      size: 56,
                      cheer: true,
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'เลเวล ${liveProfile.level} · ${liveProfile.xp} XP',
                            style: const TextStyle(
                              fontWeight: FontWeight.w800,
                              fontSize: 16,
                            ),
                          ),
                          const SizedBox(height: 6),
                          LinearProgressIndicator(
                            value: xpInLevel / 100.0,
                            borderRadius: BorderRadius.circular(8),
                            minHeight: 8,
                          ),
                          const SizedBox(height: 4),
                          Text(
                            'อีก ${100 - xpInLevel} XP เพื่อขึ้นเลเวล ${liveProfile.level + 1}',
                            style: TextStyle(color: c.mutedInk, fontSize: 12),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 16),
              Text(
                'ภารกิจรายวัน (${q.dateKey})',
                style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 15),
              ),
              const SizedBox(height: 8),
              ...dailyQuests.map((dq) {
                final done = dq.progress >= dq.target;
                final claimed = q.claimedIds.contains(dq.id);
                return Padding(
                  padding: const EdgeInsets.only(bottom: 10),
                  child: AppCard(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          children: [
                            Expanded(
                              child: Text(
                                dq.title,
                                style: const TextStyle(
                                  fontWeight: FontWeight.w700,
                                  fontSize: 14,
                                ),
                              ),
                            ),
                            Text(
                              '+${dq.pts} แต้ม',
                              style: TextStyle(
                                fontWeight: FontWeight.w800,
                                color: c.primary,
                                fontSize: 12,
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 8),
                        LinearProgressIndicator(
                          value: (dq.progress / dq.target).clamp(0.0, 1.0),
                          borderRadius: BorderRadius.circular(8),
                        ),
                        const SizedBox(height: 8),
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            Text(
                              '${dq.progress}/${dq.target}',
                              style: TextStyle(color: c.mutedInk, fontSize: 12),
                            ),
                            if (claimed)
                              Container(
                                padding: const EdgeInsets.symmetric(
                                  horizontal: 10,
                                  vertical: 6,
                                ),
                                decoration: BoxDecoration(
                                  color: c.correctBg,
                                  borderRadius: BorderRadius.circular(999),
                                ),
                                child: Row(
                                  mainAxisSize: MainAxisSize.min,
                                  children: [
                                    Icon(
                                      Icons.check_rounded,
                                      size: 14,
                                      color: c.correct,
                                    ),
                                    const SizedBox(width: 4),
                                    Text(
                                      'รับแล้ว',
                                      style: TextStyle(
                                        color: c.correct,
                                        fontWeight: FontWeight.w700,
                                        fontSize: 12,
                                      ),
                                    ),
                                  ],
                                ),
                              )
                            else if (done)
                              FilledButton(
                                onPressed: _claiming.contains(dq.id)
                                    ? null
                                    : () => _claim(
                                          q,
                                          questId: dq.id,
                                          rewardPts: dq.pts,
                                          rewardXp: dq.xp,
                                          isOnline: isOnline,
                                        ),
                                child: const Text('รับรางวัล'),
                              )
                            else
                              Container(
                                padding: const EdgeInsets.symmetric(
                                  horizontal: 12,
                                  vertical: 6,
                                ),
                                decoration: BoxDecoration(
                                  color: c.canvas,
                                  borderRadius: BorderRadius.circular(999),
                                  border: Border.all(color: c.border),
                                ),
                                child: Text(
                                  'กำลังทำ',
                                  style: TextStyle(
                                    color: c.mutedInk,
                                    fontWeight: FontWeight.w700,
                                    fontSize: 12,
                                  ),
                                ),
                              ),
                          ],
                        ),
                      ],
                    ),
                  ),
                );
              }),
              const SizedBox(height: 12),
              const Text(
                'เหรียญเกียรติยศ (4 เหรียญ)',
                style: TextStyle(fontWeight: FontWeight.w800, fontSize: 15),
              ),
              const SizedBox(height: 8),
              GridView.count(
                crossAxisCount: 2,
                shrinkWrap: true,
                physics: const NeverScrollableScrollPhysics(),
                mainAxisSpacing: 10,
                crossAxisSpacing: 10,
                childAspectRatio: 1.05,
                children: badges
                    .map(
                      (b) => AppCard(
                        color: b.unlocked ? c.correctBg : c.surface,
                        padding: const EdgeInsets.all(12),
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Container(
                              width: 44,
                              height: 44,
                              decoration: BoxDecoration(
                                shape: BoxShape.circle,
                                color: b.unlocked
                                    ? c.correct.withValues(alpha: 0.16)
                                    : c.canvas,
                                border: Border.all(
                                  color: b.unlocked
                                      ? c.correct.withValues(alpha: 0.35)
                                      : c.border,
                                ),
                              ),
                              child: Icon(
                                b.icon,
                                size: 22,
                                color: b.unlocked ? c.correct : c.mutedInk,
                              ),
                            ),
                            const SizedBox(height: 6),
                            Text(
                              b.title,
                              textAlign: TextAlign.center,
                              maxLines: 2,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(
                                fontWeight: FontWeight.w800,
                                fontSize: 13,
                                color: b.unlocked ? c.correct : c.ink,
                              ),
                            ),
                            const SizedBox(height: 2),
                            Text(
                              b.desc,
                              textAlign: TextAlign.center,
                              maxLines: 2,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(
                                fontSize: 11,
                                color: c.mutedInk,
                              ),
                            ),
                          ],
                        ),
                      ),
                    )
                    .toList(),
              ),
            ],
          );
        },
      ),
    );
      },
    );
  }
}
