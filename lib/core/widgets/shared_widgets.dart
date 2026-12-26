import 'package:flutter/material.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';

/// 1. 4-State Sync Status Pill (Screen 05 / Header)
class SyncPill extends StatelessWidget {
  const SyncPill({
    super.key,
    required this.status,
    required this.label,
  });

  final SyncStatus status;
  final String label;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final (fg, bg, icon) = switch (status) {
      SyncStatus.synced => (c.correct, c.correctBg, Icons.cloud_done_rounded),
      SyncStatus.syncing => (c.primary, c.surface, Icons.sync_rounded),
      SyncStatus.offlinePending =>
        (c.warning, c.warningBg, Icons.cloud_off_rounded),
      SyncStatus.error => (c.error, c.errorBg, Icons.error_outline_rounded),
    };

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
      decoration: BoxDecoration(
        color: bg,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: fg.withValues(alpha: 0.35)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(icon, size: 14, color: fg),
          const SizedBox(width: 5),
          Text(
            label,
            style: TextStyle(
              fontSize: 11,
              fontWeight: FontWeight.w700,
              color: fg,
            ),
          ),
        ],
      ),
    );
  }
}

/// 2. 20-Segment Memory Gauge (5 FSRS levels x 4 bars = 20 segments, Screen 09)
class MemoryGauge20 extends StatelessWidget {
  const MemoryGauge20({
    super.key,
    required this.memoryLevel,
    this.height = 10,
  });

  final int memoryLevel;
  final double height;

  static const _levelLabels = [
    'ระดับ 1 เริ่มต้น',
    'ระดับ 2 กำลังจำ',
    'ระดับ 3 คุ้นเคย',
    'ระดับ 4 แม่นยำ',
    'ระดับ 5 จำระยะยาว',
  ];

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final lvl = memoryLevel.clamp(1, 5);
    final filled = lvl * 4;
    final activeColor = c.memoryColor(lvl);

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          children: [
            Expanded(
              child: Text(
                'ระดับความจำ (FSRS): ${_levelLabels[lvl - 1]}',
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.w700,
                  color: c.ink,
                ),
              ),
            ),
            const SizedBox(width: 8),
            Text(
              '$filled/20 ช่อง',
              style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w700,
                color: activeColor,
              ),
            ),
          ],
        ),
        const SizedBox(height: 6),
        Row(
          children: List.generate(20, (i) {
            final isOn = i < filled;
            return Expanded(
              child: Container(
                height: height,
                margin: EdgeInsets.only(right: i == 19 ? 0 : 2),
                decoration: BoxDecoration(
                  color: isOn ? activeColor : c.border,
                  borderRadius: BorderRadius.circular(3),
                ),
              ),
            );
          }),
        ),
      ],
    );
  }
}

/// 3. Vector Lexi Mascot with Shop Wardrobe Outfits (`default`, `scholar`, `explorer`, `astronaut`)
class LexiMascot extends StatelessWidget {
  const LexiMascot({
    super.key,
    this.outfit = 'default',
    this.size = 64,
    this.cheer = false,
  });

  final String outfit;
  final double size;
  final bool cheer;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return Semantics(
      label: 'น้อง Lexi',
      child: SizedBox(
        width: size,
        height: size,
        child: CustomPaint(
          painter: _LexiPainter(
            primary: c.primary,
            accent: c.correct,
            surface: c.surface,
            ink: c.ink,
            warning: c.warning,
            outfit: outfit,
            cheer: cheer,
          ),
        ),
      ),
    );
  }
}

class _LexiPainter extends CustomPainter {
  _LexiPainter({
    required this.primary,
    required this.accent,
    required this.surface,
    required this.ink,
    required this.warning,
    required this.outfit,
    required this.cheer,
  });

  final Color primary;
  final Color accent;
  final Color surface;
  final Color ink;
  final Color warning;
  final String outfit;
  final bool cheer;

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    final cx = w / 2;
    final cy = h * 0.56;
    final r = w * 0.36;

    // Ears
    final bodyPaint = Paint()..color = primary;
    final earL = Path()
      ..moveTo(cx - r * 0.85, cy - r * 0.45)
      ..lineTo(cx - r * 0.55, cy - r * 1.15)
      ..lineTo(cx - r * 0.15, cy - r * 0.75)
      ..close();
    final earR = Path()
      ..moveTo(cx + r * 0.85, cy - r * 0.45)
      ..lineTo(cx + r * 0.55, cy - r * 1.15)
      ..lineTo(cx + r * 0.15, cy - r * 0.75)
      ..close();
    canvas.drawPath(earL, bodyPaint);
    canvas.drawPath(earR, bodyPaint);

    // Head/Body circle
    canvas.drawCircle(Offset(cx, cy), r, bodyPaint);

    // Face belly patch
    canvas.drawOval(
      Rect.fromCenter(
        center: Offset(cx, cy + r * 0.18),
        width: r * 1.35,
        height: r * 1.05,
      ),
      Paint()..color = surface,
    );

    // Eyes
    final eyePaint = Paint()..color = ink;
    final eyeY = cy - r * 0.05;
    if (cheer) {
      final stroke = Paint()
        ..color = ink
        ..style = PaintingStyle.stroke
        ..strokeWidth = w * 0.045
        ..strokeCap = StrokeCap.round;
      canvas.drawArc(
        Rect.fromCenter(
          center: Offset(cx - r * 0.35, eyeY),
          width: r * 0.34,
          height: r * 0.28,
        ),
        3.4,
        2.6,
        false,
        stroke,
      );
      canvas.drawArc(
        Rect.fromCenter(
          center: Offset(cx + r * 0.35, eyeY),
          width: r * 0.34,
          height: r * 0.28,
        ),
        3.4,
        2.6,
        false,
        stroke,
      );
    } else {
      canvas.drawCircle(Offset(cx - r * 0.35, eyeY), r * 0.13, eyePaint);
      canvas.drawCircle(Offset(cx + r * 0.35, eyeY), r * 0.13, eyePaint);
    }

    // Beak / smile
    final beak = Path()
      ..moveTo(cx - r * 0.15, cy + r * 0.18)
      ..lineTo(cx + r * 0.15, cy + r * 0.18)
      ..lineTo(cx, cy + r * 0.38)
      ..close();
    canvas.drawPath(beak, Paint()..color = warning);

    // Outfits
    if (outfit == 'scholar') {
      final cap = Path()
        ..moveTo(cx, cy - r * 1.35)
        ..lineTo(cx + r * 0.9, cy - r * 0.95)
        ..lineTo(cx, cy - r * 0.65)
        ..lineTo(cx - r * 0.9, cy - r * 0.95)
        ..close();
      canvas.drawPath(cap, Paint()..color = ink);
    } else if (outfit == 'explorer') {
      canvas.drawRRect(
        RRect.fromRectAndRadius(
          Rect.fromCenter(
            center: Offset(cx, cy + r * 0.78),
            width: r * 1.45,
            height: r * 0.32,
          ),
          const Radius.circular(6),
        ),
        Paint()..color = accent,
      );
    } else if (outfit == 'astronaut') {
      canvas.drawCircle(
        Offset(cx, cy),
        r * 1.16,
        Paint()
          ..color = accent.withValues(alpha: 0.45)
          ..style = PaintingStyle.stroke
          ..strokeWidth = w * 0.05,
      );
    }
  }

  @override
  bool shouldRepaint(covariant _LexiPainter old) =>
      old.outfit != outfit || old.cheer != cheer || old.primary != primary;
}

/// 4. Consistent Theme-Aware Card Container
class AppCard extends StatelessWidget {
  const AppCard({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(16),
    this.color,
    this.onTap,
    this.onLongPress,
  });

  final Widget child;
  final EdgeInsetsGeometry padding;
  final Color? color;
  final VoidCallback? onTap;
  final VoidCallback? onLongPress;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final content = Padding(padding: padding, child: child);
    return Material(
      color: color ?? c.surface,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: BorderSide(color: c.border),
      ),
      clipBehavior: Clip.antiAlias,
      child: (onTap == null && onLongPress == null)
          ? content
          : InkWell(
              onTap: onTap,
              onLongPress: onLongPress,
              child: content,
            ),
    );
  }
}

/// 5. Full Thai PDPA Privacy Notice Dialog (Sections 19, 20, 23, 33)
Future<void> showPdpaPrivacyNotice(BuildContext context) => showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('นโยบายความเป็นส่วนตัว (พ.ร.บ. PDPA)'),
        content: const SingleChildScrollView(
          child: Text(
            'โครงการปริญญานิพนธ์ LexiQuest (มหาวิทยาลัยเทคโนโลยีพระจอมเกล้าพระนครเหนือ)\n\n'
            '1. ข้อมูลที่จัดเก็บ (มาตรา 23)\n'
            '• ข้อมูลบัญชี: ชื่อที่แสดง อีเมล อายุ และสถานะความยินยอมผู้ปกครอง (กรณีอายุต่ำกว่า 20 ปี)\n'
            '• ข้อมูลการเรียนรู้: คลังคำศัพท์ ประวัติการทบทวน FSRS คะแนน Pre-test / Post-test และสถิติการใช้งานระบบ\n\n'
            '2. วัตถุประสงค์การใช้งาน\n'
            '• เพื่อจัดตารางทบทวนคำศัพท์เฉพาะบุคคลด้วยอัลกอริทึม FSRS และวิเคราะห์ประสิทธิผลการจดจำคำศัพท์ในงานวิจัย\n'
            '• ข้อมูลส่วนบุคคลทั้งหมดจะถูกทำให้ไม่สามารถระบุตัวตนได้ (Anonymized) ก่อนนำไปวิเคราะห์และนำเสนอในรายงานวิจัย\n\n'
            '3. ผู้เยาว์อายุต่ำกว่า 20 ปี (มาตรา 20)\n'
            '• จำเป็นต้องได้รับความยินยอมจากผู้ปกครองตามกฎหมายก่อนบันทึกข้อมูลวิจัย\n\n'
            '4. สิทธิ์ของเจ้าของข้อมูล (มาตรา 19 และมาตรา 33)\n'
            '• คุณสามารถส่งออกข้อมูลส่วนตัวเป็นไฟล์ CSV หรือถอนความยินยอมและลบบัญชีรวมถึงข้อมูลทั้งหมดอย่างถาวรได้ทุกเมื่อที่หน้า "โปรไฟล์และการตั้งค่า"',
            style: TextStyle(fontSize: 13, height: 1.45),
          ),
        ),
        actions: [
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: const Text('รับทราบ'),
          ),
        ],
      ),
    );

/// 6. Mid-Session Back-Navigation Confirmation Guard (prevents accidental exit)
class SessionExitGuard extends StatelessWidget {
  const SessionExitGuard({
    super.key,
    required this.child,
    this.isAssessment = false,
  });

  final Widget child;
  final bool isAssessment;

  @override
  Widget build(BuildContext context) => PopScope(
        canPop: false,
        onPopInvokedWithResult: (didPop, _) async {
          if (didPop) return;
          final leave = await showDialog<bool>(
            context: context,
            builder: (ctx) => AlertDialog(
              title: Text(
                isAssessment
                    ? 'ออกจากแบบทดสอบกลางคัน?'
                    : 'ออกจากรอบฝึกฝนนี้?',
              ),
              content: Text(
                isAssessment
                    ? 'หากออกตอนนี้ ผลแบบทดสอบรอบนี้จะยังไม่ถูกบันทึก คุณต้องการออกหรือไม่?'
                    : 'ความคืบหน้าและคะแนนในรอบนี้จะยังไม่ถูกบันทึก ต้องการออกหรือไม่?',
              ),
              actions: [
                TextButton(
                  style: TextButton.styleFrom(
                    foregroundColor: ctx.lexi.error,
                  ),
                  onPressed: () => Navigator.of(ctx).pop(true),
                  child: const Text('ออกจากรอบนี้'),
                ),
                FilledButton(
                  onPressed: () => Navigator.of(ctx).pop(false),
                  child: const Text('ทำต่อ'),
                ),
              ],
            ),
          );
          if (leave == true && context.mounted) {
            Navigator.of(context).pop();
          }
        },
        child: child,
      );
}
