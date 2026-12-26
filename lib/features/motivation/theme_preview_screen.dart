import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';

/// Miniature visual poster template previewing how a theme transforms the app:
/// Hero Wallpaper Banner + Sample Word Card + 5-Level Memory Bar + Paired Palette Swatches.
class ThemePosterPreview extends StatelessWidget {
  const ThemePosterPreview({
    super.key,
    required this.palette,
    this.badgeLabel,
    this.compact = false,
  });

  final LexiColors palette;
  final String? badgeLabel;
  final bool compact;

  @override
  Widget build(BuildContext context) {
    final p = palette;
    final moodText = p.brightness == Brightness.dark ? 'โทนมืด' : 'โทนสว่าง';
    final swatches = [p.canvas, p.heroEnd, p.primary, p.memL5];

    return ClipRRect(
      borderRadius: BorderRadius.circular(14),
      child: Container(
        decoration: BoxDecoration(
          color: p.canvas,
          border: Border.all(color: p.border),
          borderRadius: BorderRadius.circular(14),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // Top wallpaper-style Hero banner preview
            Container(
              height: compact ? 64 : 84,
              decoration: BoxDecoration(
                gradient: LinearGradient(
                  colors: [p.heroStart, p.heroEnd],
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                ),
              ),
              child: Stack(
                children: [
                  Positioned(
                    right: -18,
                    top: -22,
                    child: Container(
                      width: 86,
                      height: 86,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        color: Colors.white.withValues(alpha: 0.10),
                      ),
                    ),
                  ),
                  Positioned(
                    right: 40,
                    bottom: -26,
                    child: Container(
                      width: 58,
                      height: 58,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        color: Colors.white.withValues(alpha: 0.07),
                      ),
                    ),
                  ),
                  Padding(
                    padding: EdgeInsets.all(compact ? 10 : 12),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Row(
                          children: [
                            Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 7,
                                vertical: 2,
                              ),
                              decoration: BoxDecoration(
                                color: Colors.white.withValues(alpha: 0.20),
                                borderRadius: BorderRadius.circular(999),
                              ),
                              child: Text(
                                badgeLabel ?? moodText,
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontSize: 10,
                                  fontWeight: FontWeight.w700,
                                ),
                              ),
                            ),
                            const Spacer(),
                            Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 9,
                                vertical: 3,
                              ),
                              decoration: BoxDecoration(
                                color: p.primary,
                                borderRadius: BorderRadius.circular(999),
                              ),
                              child: Text(
                                'เริ่มทบทวน',
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: TextStyle(
                                  color: p.onPrimary,
                                  fontSize: 10,
                                  fontWeight: FontWeight.w800,
                                ),
                              ),
                            ),
                          ],
                        ),
                        const Text(
                          'ทบทวนคำศัพท์วันนี้',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            color: Colors.white,
                            fontSize: 13,
                            fontWeight: FontWeight.w800,
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            // Bottom miniature word card + 5-level memory bar + palette swatches
            Padding(
              padding: EdgeInsets.all(compact ? 8 : 10),
              child: Container(
                padding: EdgeInsets.symmetric(
                  horizontal: compact ? 8 : 10,
                  vertical: compact ? 6 : 8,
                ),
                decoration: BoxDecoration(
                  color: p.surface,
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: p.border),
                ),
                child: Row(
                  children: [
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'airport · สนามบิน',
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: TextStyle(
                              color: p.ink,
                              fontWeight: FontWeight.w800,
                              fontSize: 11,
                            ),
                          ),
                          const SizedBox(height: 5),
                          Row(
                            children: List.generate(5, (i) {
                              return Expanded(
                                child: Container(
                                  height: 5,
                                  margin: EdgeInsets.only(right: i == 4 ? 0 : 2),
                                  decoration: BoxDecoration(
                                    color: p.memoryScale[i],
                                    borderRadius: BorderRadius.circular(3),
                                  ),
                                ),
                              );
                            }),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(width: 10),
                    Row(
                      mainAxisSize: MainAxisSize.min,
                      children: swatches
                          .map(
                            (color) => Container(
                              width: 14,
                              height: 14,
                              margin: const EdgeInsets.only(left: 3),
                              decoration: BoxDecoration(
                                color: color,
                                shape: BoxShape.circle,
                                border: Border.all(color: p.border, width: 1),
                              ),
                            ),
                          )
                          .toList(),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Screen 22: Live Preview for all 8 Shop Theme Templates
class ThemePreviewScreen extends StatefulWidget {
  const ThemePreviewScreen({
    super.key,
    required this.uid,
    required this.profile,
    this.initialThemeId,
  });

  final String uid;
  final UserProfile profile;
  final String? initialThemeId;

  @override
  State<ThemePreviewScreen> createState() => _ThemePreviewScreenState();
}

class _ThemePreviewScreenState extends State<ThemePreviewScreen> {
  late ThemeController _themeCtrl;
  bool _initializedPreview = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _themeCtrl = context.read<ThemeController>();
    if (!_initializedPreview && widget.initialThemeId != null) {
      _initializedPreview = true;
      final id = widget.initialThemeId;
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted) _themeCtrl.setPreview(id);
      });
    }
  }

  @override
  void dispose() {
    final ctrl = _themeCtrl;
    WidgetsBinding.instance.addPostFrameCallback((_) => ctrl.clearPreview());
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final themeCtrl = context.watch<ThemeController>();
    final shopThemes =
        kLexiThemes.entries.where((e) => !e.value.isFree).toList();

    return Scaffold(
      appBar: AppBar(title: const Text('ตัวอย่างธีมร้านค้า')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          AppCard(
            color: c.correctBg,
            child: Text(
              'หมายเหตุ: ธีมมาตรฐานทั้ง 3 รูปแบบ (Lumina Daylight, Warm Paper และ Deep Focus) สามารถเลือกใช้งานได้ฟรีในหน้าโปรไฟล์และการตั้งค่า',
              style: TextStyle(
                color: c.correct,
                fontWeight: FontWeight.w700,
                fontSize: 12,
              ),
            ),
          ),
          const SizedBox(height: 14),
          // Live Preview Sample Poster + Mascot Card reflecting the selected theme
          ThemePosterPreview(palette: c, badgeLabel: c.displayName),
          const SizedBox(height: 10),
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    LexiMascot(
                      outfit: widget.profile.equippedLexiOutfit,
                      size: 48,
                      cheer: true,
                    ),
                    const SizedBox(width: 12),
                    const Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'ตัวอย่างการ์ดคำศัพท์',
                            style: TextStyle(fontWeight: FontWeight.w800),
                          ),
                          Text('destination · จุดหมายปลายทาง'),
                        ],
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                const MemoryGauge20(memoryLevel: 4),
              ],
            ),
          ),
          const SizedBox(height: 16),
          Text(
            'แตะเพื่อทดลองแสดงผลตัวอย่างธีมทั้งหน้าจอ (${shopThemes.length} รูปแบบ)',
            style: const TextStyle(fontWeight: FontWeight.w800),
          ),
          const SizedBox(height: 10),
          ...shopThemes.map((entry) {
            final id = entry.key;
            final p = entry.value;
            final selected = themeCtrl.effectiveThemeId == id;
            final moodText =
                p.brightness == Brightness.dark ? 'โทนมืด' : 'โทนสว่าง';

            return Padding(
              padding: const EdgeInsets.only(bottom: 10),
              child: AppCard(
                onTap: () => themeCtrl.setPreview(id),
                child: Row(
                  children: [
                    Container(
                      width: 52,
                      height: 44,
                      decoration: BoxDecoration(
                        gradient: LinearGradient(
                          colors: [p.heroStart, p.heroEnd],
                          begin: Alignment.topLeft,
                          end: Alignment.bottomRight,
                        ),
                        borderRadius: BorderRadius.circular(12),
                        border: Border.all(
                          color: selected ? p.primary : p.border,
                          width: selected ? 2.5 : 1,
                        ),
                      ),
                      child: Center(
                        child: Container(
                          width: 14,
                          height: 14,
                          decoration: BoxDecoration(
                            color: p.primary,
                            shape: BoxShape.circle,
                            border: Border.all(color: Colors.white, width: 1.5),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            children: [
                              Flexible(
                                child: Text(
                                  p.displayName,
                                  maxLines: 1,
                                  overflow: TextOverflow.ellipsis,
                                  style: const TextStyle(
                                    fontWeight: FontWeight.w800,
                                    fontSize: 15,
                                  ),
                                ),
                              ),
                              const SizedBox(width: 6),
                              Container(
                                padding: const EdgeInsets.symmetric(
                                  horizontal: 6,
                                  vertical: 2,
                                ),
                                decoration: BoxDecoration(
                                  color: c.canvas,
                                  borderRadius: BorderRadius.circular(6),
                                  border: Border.all(color: c.border),
                                ),
                                child: Text(
                                  moodText,
                                  style: TextStyle(
                                    color: c.mutedInk,
                                    fontSize: 10,
                                    fontWeight: FontWeight.w700,
                                  ),
                                ),
                              ),
                            ],
                          ),
                          Text(
                            selected
                                ? 'กำลังแสดงตัวอย่าง'
                                : 'แตะเพื่อดูตัวอย่าง',
                            style: TextStyle(color: c.mutedInk, fontSize: 12),
                          ),
                        ],
                      ),
                    ),
                    if (selected)
                      Icon(Icons.check_circle_rounded, color: c.primary),
                  ],
                ),
              ),
            );
          }),
          const SizedBox(height: 6),
          OutlinedButton.icon(
            onPressed: () async {
              await themeCtrl.setTheme('lumina_daylight');
              if (context.mounted) {
                await context.read<FirestoreService>().updateProfileFields(
                      widget.uid,
                      {'activeThemeId': 'lumina_daylight'},
                    );
              }
            },
            icon: const Icon(Icons.wb_sunny_outlined),
            label: const Text('กลับสู่ธีมมาตรฐาน Lumina Daylight'),
          ),
        ],
      ),
    );
  }
}
