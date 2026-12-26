import 'dart:convert';
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:share_plus/share_plus.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/utils/csv_vocab_codec.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/motivation/profile_reminder_modal.dart';
import 'package:vocab_learning_app/features/motivation/theme_preview_screen.dart';

/// Screen 23: Profile, 3-State Free Theme Selector (Daylight | Warm Paper | Deep Focus),
/// Personal CSV Export, Pending-Sync Logout Warning, and PDPA Erasure.
class ProfileSettingsScreen extends StatelessWidget {
  const ProfileSettingsScreen({
    super.key,
    required this.uid,
    required this.profile,
    required this.words,
    required this.logs,
  });

  final String uid;
  final UserProfile profile;
  final List<VocabCard> words;
  final List<ReviewLogEntry> logs;

  Future<void> _exportCsv(BuildContext context) async {
    final csvData = CsvVocabCodec.exportPersonalSummaryCsv(
      profile: profile,
      words: words,
      logs: logs,
    );
    try {
      final file = File('${Directory.systemTemp.path}/lexiquest_summary.csv');
      await file.writeAsBytes(utf8.encode(csvData));
      await SharePlus.instance.share(
        ShareParams(
          files: [XFile(file.path)],
          text: 'สรุปคำศัพท์และสถิติส่วนตัวจาก LexiQuest',
        ),
      );
    } catch (_) {
      await SharePlus.instance.share(ShareParams(text: csvData));
    }
  }

  Future<void> _logout(BuildContext context, bool hasPendingWrites) async {
    if (hasPendingWrites) {
      final ok = await showDialog<bool>(
        context: context,
        builder: (ctx) => AlertDialog(
          title: const Text('ยังมีข้อมูลรอซิงก์ขึ้นคลาวด์'),
          content: const Text(
            'ขณะนี้มีข้อมูลการทบทวนที่ยังรอซิงก์อยู่ หากออกจากระบบทันทีอาจทำให้ข้อมูลที่ยังไม่ซิงก์สูญหาย ยืนยันออกจากระบบหรือไม่?',
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.of(ctx).pop(false),
              child: const Text('รอซิงก์ก่อน'),
            ),
            FilledButton(
              onPressed: () => Navigator.of(ctx).pop(true),
              child: const Text('ยืนยันออกจากระบบ'),
            ),
          ],
        ),
      );
      if (ok != true || !context.mounted) return;
    }
    await context.read<AuthService>().signOut();
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final themeCtrl = context.watch<ThemeController>();
    final sync = context.watch<SyncController>();

    const freeThemeIds = {'lumina_daylight', 'warm_paper', 'deep_focus'};
    final isUsingFreeTheme = freeThemeIds.contains(themeCtrl.activeThemeId);
    final selectedFreeSet =
        isUsingFreeTheme ? {themeCtrl.activeThemeId} : const <String>{};
    final fs = context.read<FirestoreService>();

    return Scaffold(
      appBar: AppBar(
        title: const Text('โปรไฟล์และการตั้งค่า'),
        actions: [
          IconButton(
            tooltip: 'แก้โปรไฟล์และแจ้งเตือน',
            onPressed: () => showProfileReminderModal(
              context,
              uid: uid,
              profile: profile,
            ),
            icon: const Icon(Icons.tune_rounded),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          // Lexi Profile Card + Owned Shop Honors
          StreamBuilder<Set<String>>(
            stream: fs.watchInventoryIds(uid),
            builder: (_, invSnap) {
              final owned = invSnap.data ?? const <String>{};
              final honors = kShopCatalog
                  .where((i) =>
                      i.category == ShopCategory.honor && owned.contains(i.id))
                  .toList();
              return AppCard(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        LexiMascot(
                          outfit: profile.equippedLexiOutfit,
                          size: 64,
                          cheer: true,
                        ),
                        const SizedBox(width: 14),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(
                                profile.displayName,
                                style: const TextStyle(
                                  fontWeight: FontWeight.w800,
                                  fontSize: 17,
                                ),
                              ),
                              Text(
                                profile.email,
                                style: TextStyle(color: c.mutedInk, fontSize: 12),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                'Lv.${profile.level} · เป้า ${profile.dailyGoal} คำ/วัน · เตือน ${profile.reminderTime}',
                                style: TextStyle(
                                  color: c.primary,
                                  fontWeight: FontWeight.w700,
                                  fontSize: 12,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                    if (honors.isNotEmpty) ...[
                      const SizedBox(height: 10),
                      Wrap(
                        spacing: 6,
                        runSpacing: 6,
                        children: honors
                            .map((h) => Chip(
                                  visualDensity: VisualDensity.compact,
                                  avatar: Icon(Icons.star_rounded,
                                      size: 16, color: c.warning),
                                  label: Text(h.nameTh,
                                      style: const TextStyle(fontSize: 11)),
                                  backgroundColor: c.warningBg,
                                  side: BorderSide.none,
                                ))
                            .toList(),
                      ),
                    ],
                  ],
                ),
              );
            },
          ),
          const SizedBox(height: 12),
          // 4 Stats Grid
          GridView.count(
            crossAxisCount: 2,
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            mainAxisSpacing: 8,
            crossAxisSpacing: 8,
            childAspectRatio: 2.1,
            children: [
              _MiniStat(
                icon: Icons.menu_book_rounded,
                accent: c.primary,
                label: 'คำในคลัง',
                value: '${words.length} คำ',
              ),
              _MiniStat(
                icon: Icons.local_fire_department_rounded,
                accent: c.warning,
                label: 'สตรีคต่อเนื่อง',
                value: '${profile.streakDays} วัน',
              ),
              _MiniStat(
                icon: Icons.verified_outlined,
                accent: c.correct,
                label: 'คะแนนสะสมทั้งหมด',
                value: '${profile.cumulativeScore}',
              ),
              _MiniStat(
                icon: Icons.stars_rounded,
                accent: c.primary,
                label: 'คะแนนสำหรับแลกรางวัล',
                value: '${profile.spendablePoints}',
              ),
            ],
          ),
          const SizedBox(height: 16),
          // 3-State Free Theme Selector (Daylight | Warm Paper | Deep Focus)
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'รูปแบบธีมมาตรฐาน (ใช้งานฟรี)',
                  style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14),
                ),
                const SizedBox(height: 4),
                Text(
                  'โหมด Deep Focus จะลดภาพเคลื่อนไหวอัตโนมัติเพื่อช่วยให้มีสมาธิมากขึ้น',
                  style: TextStyle(color: c.mutedInk, fontSize: 12),
                ),
                const SizedBox(height: 10),
                if (!isUsingFreeTheme) ...[
                  Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                    decoration: BoxDecoration(
                      color: c.correctBg,
                      borderRadius: BorderRadius.circular(10),
                    ),
                    child: Text(
                      'กำลังใช้ธีมร้านค้า: ${AppTheme.palette(themeCtrl.activeThemeId).displayName} (แตะด้านล่างเพื่อสลับกลับโหมดฟรี)',
                      style: TextStyle(
                        color: c.correct,
                        fontWeight: FontWeight.w700,
                        fontSize: 12,
                      ),
                    ),
                  ),
                  const SizedBox(height: 8),
                ],
                SizedBox(
                  width: double.infinity,
                  child: SegmentedButton<String>(
                    emptySelectionAllowed: true,
                    segments: const [
                      ButtonSegment(
                        value: 'lumina_daylight',
                        label: Text('Daylight', style: TextStyle(fontSize: 12)),
                      ),
                      ButtonSegment(
                        value: 'warm_paper',
                        label:
                            Text('Warm Paper', style: TextStyle(fontSize: 12)),
                      ),
                      ButtonSegment(
                        value: 'deep_focus',
                        label:
                            Text('Deep Focus', style: TextStyle(fontSize: 12)),
                      ),
                    ],
                    selected: selectedFreeSet,
                    onSelectionChanged: (s) async {
                      if (s.isEmpty) return;
                      final next = s.first;
                      await themeCtrl.setTheme(next);
                      if (context.mounted) {
                        await context
                            .read<FirestoreService>()
                            .updateProfileFields(uid, {'activeThemeId': next});
                      }
                    },
                  ),
                ),
                const SizedBox(height: 8),
                TextButton.icon(
                  onPressed: () => Navigator.of(context).push(
                    MaterialPageRoute(
                      builder: (_) =>
                          ThemePreviewScreen(uid: uid, profile: profile),
                    ),
                  ),
                  icon: const Icon(Icons.palette_outlined, size: 18),
                  label: const Text('ทดลองดูตัวอย่างธีมร้านค้าทั้งหมด (8 รูปแบบ)'),
                ),
              ],
            ),
          ),
          const SizedBox(height: 12),
          AppCard(
            onTap: () => showProfileReminderModal(
              context,
              uid: uid,
              profile: profile,
            ),
            child: const Row(
              children: [
                Icon(Icons.notifications_active_outlined),
                SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'แก้ไขโปรไฟล์ สำเนียงเสียง และเวลาแจ้งเตือน',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                ),
                Icon(Icons.chevron_right),
              ],
            ),
          ),
          const SizedBox(height: 10),
          AppCard(
            onTap: () => _exportCsv(context),
            child: const Row(
              children: [
                Icon(Icons.download_rounded),
                SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'ส่งออกสรุปคำศัพท์และสถิติส่วนตัว (CSV UTF-8)',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                ),
                Icon(Icons.chevron_right),
              ],
            ),
          ),
          const SizedBox(height: 10),
          AppCard(
            onTap: () => showPdpaPrivacyNotice(context),
            child: const Row(
              children: [
                Icon(Icons.policy_outlined),
                SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'อ่านนโยบายความเป็นส่วนตัว (พ.ร.บ. PDPA ฉบับเต็ม)',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                ),
                Icon(Icons.chevron_right),
              ],
            ),
          ),
          const SizedBox(height: 10),
          AppCard(
            onTap: () => showLicensePage(
              context: context,
              applicationName: 'LexiQuest',
              applicationVersion: '1.0.0',
              applicationLegalese:
                  'KMUTNB B.Sc. Thesis · Font: Noto Sans Thai (SIL OFL 1.1)',
            ),
            child: const Row(
              children: [
                Icon(Icons.gavel_outlined),
                SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'ใบอนุญาตโอเพนซอร์สและฟอนต์ (SIL OFL 1.1)',
                    style: TextStyle(fontWeight: FontWeight.w700),
                  ),
                ),
                Icon(Icons.chevron_right),
              ],
            ),
          ),
          const SizedBox(height: 16),
          OutlinedButton.icon(
            onPressed: () => _logout(context, sync.hasPendingWrites),
            icon: const Icon(Icons.logout_rounded),
            label: const Text('ออกจากระบบ'),
          ),
          const SizedBox(height: 8),
          TextButton.icon(
            style: TextButton.styleFrom(foregroundColor: c.error),
            onPressed: () => showProfileReminderModal(
              context,
              uid: uid,
              profile: profile,
            ),
            icon: const Icon(Icons.privacy_tip_outlined, size: 18),
            label: const Text('ถอนความยินยอมและลบบัญชีถาวร (PDPA)'),
          ),
        ],
      ),
    );
  }
}

class _MiniStat extends StatelessWidget {
  const _MiniStat({
    required this.icon,
    required this.accent,
    required this.label,
    required this.value,
  });

  final IconData icon;
  final Color accent;
  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final isDark = c.brightness == Brightness.dark;
    return AppCard(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
      child: Row(
        children: [
          Container(
            width: 32,
            height: 32,
            decoration: BoxDecoration(
              color: accent.withValues(alpha: isDark ? 0.22 : 0.14),
              borderRadius: BorderRadius.circular(9),
            ),
            child: Icon(icon, color: accent, size: 18),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Text(
                  label,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(color: c.mutedInk, fontSize: 10),
                ),
                Text(
                  value,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: const TextStyle(
                    fontWeight: FontWeight.w800,
                    fontSize: 15,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
