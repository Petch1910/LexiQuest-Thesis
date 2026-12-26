import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';

/// Screen 22: Live Preview for 3 Shop Themes (Midnight Aurora / Sakura Study / Matcha Zen)
class ThemePreviewScreen extends StatefulWidget {
  const ThemePreviewScreen({
    super.key,
    required this.uid,
    required this.profile,
  });

  final String uid;
  final UserProfile profile;

  @override
  State<ThemePreviewScreen> createState() => _ThemePreviewScreenState();
}

class _ThemePreviewScreenState extends State<ThemePreviewScreen> {
  static const _shopThemeIds = [
    'midnight_aurora',
    'sakura_study',
    'matcha_zen',
  ];

  late ThemeController _themeCtrl;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _themeCtrl = context.read<ThemeController>();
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

    return Scaffold(
      appBar: AppBar(title: const Text('ตัวอย่างธีมร้านค้า (ลองสด)')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          AppCard(
            color: c.correctBg,
            child: Text(
              'หมายเหตุ: โหมด Lumina Daylight, Warm Paper และ Deep Focus ใช้งานฟรีได้ทันทีในหน้าโปรไฟล์และการตั้งค่า (หน้า 23)',
              style: TextStyle(
                color: c.correct,
                fontWeight: FontWeight.w700,
                fontSize: 12,
              ),
            ),
          ),
          const SizedBox(height: 14),
          const Text(
            'เลือกแตะเพื่อทดลองแสดงผลสดทั้งหน้าจอ (WCAG 2.1 Verified)',
            style: TextStyle(fontWeight: FontWeight.w800),
          ),
          const SizedBox(height: 10),
          ..._shopThemeIds.map((id) {
            final p = kLexiThemes[id]!;
            final selected = themeCtrl.effectiveThemeId == id;
            return Padding(
              padding: const EdgeInsets.only(bottom: 10),
              child: AppCard(
                onTap: () => themeCtrl.setPreview(id),
                child: Row(
                  children: [
                    Container(
                      width: 44,
                      height: 44,
                      decoration: BoxDecoration(
                        color: p.canvas,
                        borderRadius: BorderRadius.circular(12),
                        border: Border.all(color: p.primary, width: 2.5),
                      ),
                      child: Center(
                        child: CircleAvatar(radius: 10, backgroundColor: p.primary),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            p.displayName,
                            style: const TextStyle(
                              fontWeight: FontWeight.w800,
                              fontSize: 15,
                            ),
                          ),
                          Text(
                            selected ? 'กำลังแสดงตัวอย่างสด' : 'แตะเพื่อลองธีมนี้',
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
          const SizedBox(height: 10),
          // Live Preview Sample Card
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
