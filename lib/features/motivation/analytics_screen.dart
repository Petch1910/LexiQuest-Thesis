import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/models.dart';

/// Screen 19: 28-Day Analytics (KPIs, 5-Level FSRS Bar Chart, 7-Day Trend, 28-Day Heatmap, Coach)
class AnalyticsScreen extends StatelessWidget {
  const AnalyticsScreen({
    super.key,
    required this.words,
    required this.logs,
    required this.profile,
  });

  final List<VocabCard> words;
  final List<ReviewLogEntry> logs;
  final UserProfile profile;

  String _dayKey(DateTime dt) {
    final d = dt.toLocal();
    return '${d.year}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final totalLogs = logs.length;
    final correctLogs = logs.where((l) => l.isCorrect).length;
    final accuracyPct =
        totalLogs == 0 ? 0 : ((correctLogs / totalLogs) * 100).round();
    final masteredCount = words.where((w) => w.memoryLevel >= 4).length;
    final avgSec = totalLogs == 0
        ? 0.0
        : (logs.fold<int>(0, (s, l) => s + l.durationMs) / totalLogs) / 1000.0;

    final levelCounts = List<int>.filled(5, 0);
    for (final w in words) {
      levelCounts[(w.memoryLevel - 1).clamp(0, 4)]++;
    }
    final maxLevelCount =
        levelCounts.fold<int>(1, (a, b) => a > b ? a : b).toDouble();

    // Count reviews per day for the last 28 days
    final countsByDay = <String, int>{};
    for (final l in logs) {
      final k = _dayKey(l.reviewedAt);
      countsByDay[k] = (countsByDay[k] ?? 0) + 1;
    }
    final now = DateTime.now();
    final last7 = List.generate(7, (i) {
      final day = now.subtract(Duration(days: 6 - i));
      return (day: day, count: countsByDay[_dayKey(day)] ?? 0);
    });
    final max7 =
        last7.fold<int>(1, (a, e) => a > e.count ? a : e.count).toDouble();

    final last28 = List.generate(28, (i) {
      final day = now.subtract(Duration(days: 27 - i));
      return countsByDay[_dayKey(day)] ?? 0;
    });

    final coachTip = totalLogs == 0
        ? 'เริ่มทบทวนรอบแรกวันนี้เพียง 3 นาที เพื่อให้ระบบ FSRS คำนวณช่วงเวลาทบทวนที่เหมาะสมสำหรับคุณ'
        : accuracyPct >= 85
            ? 'ความแม่นยำสูงถึง $accuracyPct% แนะนำให้ฝึกโหมดสะกดคำหรือเรียงประโยคเพิ่มเติม เพื่อพัฒนาคำศัพท์สู่ระดับความจำระยะยาว (ระดับ 5)'
            : 'ความแม่นยำอยู่ที่ $accuracyPct% แนะนำเข้าคลินิกซ่อมคำผิดก่อนทบทวนรอบถัดไป จะช่วยลดการลืมได้เร็วขึ้น';

    return Scaffold(
      appBar: AppBar(title: const Text('สถิติการเรียนรู้ 28 วัน และคำแนะนำ')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          // 3 KPIs
          Row(
            children: [
              _KpiTile(label: 'ความแม่นยำ', value: '$accuracyPct%', color: c.correct),
              const SizedBox(width: 8),
              _KpiTile(
                label: 'จำแม่นยำ (ระดับ 4–5)',
                value: '$masteredCount คำ',
                color: c.primary,
              ),
              const SizedBox(width: 8),
              _KpiTile(
                label: 'เวลาเฉลี่ย/คำ',
                value: '${avgSec.toStringAsFixed(1)} วิ',
                color: c.warning,
              ),
            ],
          ),
          const SizedBox(height: 14),
          // Coaching Card
          AppCard(
            color: c.correctBg,
            child: Row(
              children: [
                LexiMascot(
                  outfit: profile.equippedLexiOutfit,
                  size: 46,
                  cheer: true,
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'คำแนะนำจากโค้ช Lexi',
                        style: TextStyle(
                          fontWeight: FontWeight.w800,
                          color: c.correct,
                          fontSize: 13,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(coachTip, style: TextStyle(color: c.ink, fontSize: 12)),
                    ],
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 14),
          // 5-Level FSRS Bar Chart
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'สัดส่วนคำศัพท์ตามระดับความจำ 5 ระดับ (FSRS)',
                  style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14),
                ),
                const SizedBox(height: 14),
                SizedBox(
                  height: 160,
                  child: words.isEmpty
                      ? Center(
                          child: Text(
                            'ยังไม่มีข้อมูลคำศัพท์ — โหลดชุด A1 เพื่อดูกราฟความจำ',
                            style: TextStyle(color: c.mutedInk, fontSize: 12),
                          ),
                        )
                      : BarChart(
                          BarChartData(
                            maxY: maxLevelCount * 1.25 + 1,
                            gridData: const FlGridData(show: false),
                            borderData: FlBorderData(show: false),
                            titlesData: FlTitlesData(
                              leftTitles: const AxisTitles(
                                sideTitles: SideTitles(showTitles: false),
                              ),
                              topTitles: AxisTitles(
                                sideTitles: SideTitles(
                                  showTitles: true,
                                  reservedSize: 22,
                                  getTitlesWidget: (v, _) {
                                    final idx = v.toInt();
                                    if (idx < 0 || idx > 4) {
                                      return const SizedBox.shrink();
                                    }
                                    return Text(
                                      '${levelCounts[idx]}',
                                      style: TextStyle(
                                        fontSize: 11,
                                        fontWeight: FontWeight.w800,
                                        color: c.ink,
                                      ),
                                    );
                                  },
                                ),
                              ),
                              rightTitles: const AxisTitles(
                                sideTitles: SideTitles(showTitles: false),
                              ),
                              bottomTitles: AxisTitles(
                                sideTitles: SideTitles(
                                  showTitles: true,
                                  getTitlesWidget: (v, _) => Padding(
                                    padding: const EdgeInsets.only(top: 6),
                                    child: Text(
                                      'L${v.toInt() + 1}',
                                      style: TextStyle(
                                        fontSize: 11,
                                        fontWeight: FontWeight.w700,
                                        color: c.mutedInk,
                                      ),
                                    ),
                                  ),
                                ),
                              ),
                            ),
                            barGroups: List.generate(
                              5,
                              (i) => BarChartGroupData(
                                x: i,
                                barRods: [
                                  BarChartRodData(
                                    toY: levelCounts[i].toDouble(),
                                    color: c.memoryColor(i + 1),
                                    width: 24,
                                    borderRadius: BorderRadius.circular(6),
                                  ),
                                ],
                              ),
                            ),
                          ),
                        ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 14),
          // 7-Day Review Trend
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'จำนวนการทบทวน 7 วันล่าสุด',
                  style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14),
                ),
                const SizedBox(height: 14),
                SizedBox(
                  height: 145,
                  child: totalLogs == 0
                      ? Center(
                          child: Text(
                            'วันแรกยังไม่มีประวัติฝึก — เริ่มรอบแรกเพื่อดูแนวโน้ม 7 วัน',
                            style: TextStyle(color: c.mutedInk, fontSize: 12),
                          ),
                        )
                      : BarChart(
                          BarChartData(
                            maxY: max7 * 1.25 + 1,
                            gridData: const FlGridData(show: false),
                            borderData: FlBorderData(show: false),
                            titlesData: FlTitlesData(
                              leftTitles: const AxisTitles(
                                sideTitles: SideTitles(showTitles: false),
                              ),
                              topTitles: AxisTitles(
                                sideTitles: SideTitles(
                                  showTitles: true,
                                  reservedSize: 22,
                                  getTitlesWidget: (v, _) {
                                    final idx = v.toInt();
                                    if (idx < 0 ||
                                        idx > 6 ||
                                        last7[idx].count == 0) {
                                      return const SizedBox.shrink();
                                    }
                                    return Text(
                                      '${last7[idx].count}',
                                      style: TextStyle(
                                        fontSize: 10,
                                        fontWeight: FontWeight.w800,
                                        color: c.primary,
                                      ),
                                    );
                                  },
                                ),
                              ),
                              rightTitles: const AxisTitles(
                                sideTitles: SideTitles(showTitles: false),
                              ),
                              bottomTitles: AxisTitles(
                                sideTitles: SideTitles(
                                  showTitles: true,
                                  getTitlesWidget: (v, _) {
                                    final idx = v.toInt().clamp(0, 6);
                                    final d = last7[idx].day;
                                    return Padding(
                                      padding: const EdgeInsets.only(top: 6),
                                      child: Text(
                                        '${d.day}/${d.month}',
                                        style: TextStyle(
                                          fontSize: 10,
                                          color: c.mutedInk,
                                        ),
                                      ),
                                    );
                                  },
                                ),
                              ),
                            ),
                            barGroups: List.generate(
                              7,
                              (i) => BarChartGroupData(
                                x: i,
                                barRods: [
                                  BarChartRodData(
                                    toY: last7[i].count.toDouble(),
                                    color: c.primary,
                                    width: 18,
                                    borderRadius: BorderRadius.circular(5),
                                  ),
                                ],
                              ),
                            ),
                          ),
                        ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 14),
          // 28-Day Activity Heatmap
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'ปฏิทินความสม่ำเสมอ 28 วัน',
                  style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14),
                ),
                const SizedBox(height: 10),
                GridView.builder(
                  shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                    crossAxisCount: 7,
                    mainAxisSpacing: 6,
                    crossAxisSpacing: 6,
                    childAspectRatio: 1.35,
                  ),
                  itemCount: 28,
                  itemBuilder: (_, i) {
                    final n = last28[i];
                    final alpha = n == 0
                        ? 0.08
                        : (n < 5 ? 0.35 : (n < 15 ? 0.65 : 1.0));
                    return Container(
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        color: n == 0
                            ? c.border.withValues(alpha: 0.45)
                            : c.correct.withValues(alpha: alpha),
                        borderRadius: BorderRadius.circular(6),
                      ),
                      child: Text(
                        n > 0 ? '$n' : '',
                        style: TextStyle(
                          fontSize: 10,
                          fontWeight: FontWeight.w700,
                          color: alpha > 0.6 ? c.onPrimary : c.ink,
                        ),
                      ),
                    );
                  },
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _KpiTile extends StatelessWidget {
  const _KpiTile({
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
    return Expanded(
      child: AppCard(
        padding: const EdgeInsets.symmetric(vertical: 12, horizontal: 8),
        child: Column(
          children: [
            Text(
              value,
              style: TextStyle(
                fontSize: 17,
                fontWeight: FontWeight.w800,
                color: color,
              ),
            ),
            const SizedBox(height: 2),
            Text(
              label,
              textAlign: TextAlign.center,
              style: TextStyle(fontSize: 11, color: c.mutedInk),
            ),
          ],
        ),
      ),
    );
  }
}
