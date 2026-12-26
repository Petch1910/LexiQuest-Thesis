import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/reminder_service.dart';

class OnboardingScreen extends StatefulWidget {
  const OnboardingScreen({
    super.key,
    required this.uid,
  });

  final String uid;

  @override
  State<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends State<OnboardingScreen> {
  int _dailyGoal = 20;
  TimeOfDay _reminderTime = const TimeOfDay(hour: 20, minute: 0);
  List<StarterPack> _packs = const [];
  final Set<String> _selectedPacks = {'travel'};
  bool _saving = false;

  @override
  void initState() {
    super.initState();
    _loadPacks();
  }

  Future<void> _loadPacks() async {
    final packs = await context.read<FirestoreService>().loadStarterPacks();
    if (mounted) setState(() => _packs = packs);
  }

  int get _totalSelectedWords => _packs
      .where((p) => _selectedPacks.contains(p.id))
      .fold<int>(0, (sum, p) => sum + p.words.length);

  String _formatTime(TimeOfDay t) =>
      '${t.hour.toString().padLeft(2, '0')}:${t.minute.toString().padLeft(2, '0')}';

  Future<void> _finish({required bool skipPacks}) async {
    setState(() => _saving = true);
    try {
      final fs = context.read<FirestoreService>();
      final reminder = context.read<ReminderService>();
      final hhmm = _formatTime(_reminderTime);

      if (!skipPacks && _selectedPacks.isNotEmpty) {
        await fs.importStarterPacks(widget.uid, _selectedPacks.toList());
      }
      await fs.updateProfileFields(widget.uid, {
        'onboardingDone': true,
        'dailyGoal': _dailyGoal,
        'reminderTime': hhmm,
      });
      await reminder.scheduleDailyReminder(
        timeHHmm: hhmm,
        quietHoursEnabled: true,
      );
    } finally {
      if (mounted) setState(() => _saving = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return Scaffold(
      appBar: AppBar(
        title: const Text('ตั้งค่าวันแรก'),
        actions: [
          TextButton(
            onPressed: _saving ? null : () => _finish(skipPacks: true),
            child: const Text('ข้ามไปก่อน'),
          ),
        ],
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                children: [
                  const LexiMascot(size: 56, cheer: true),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'ปรับแต่งแผนจำคำศัพท์ของคุณ',
                          style: Theme.of(context)
                              .textTheme
                              .titleMedium
                              ?.copyWith(fontWeight: FontWeight.w800),
                        ),
                        Text(
                          'กำหนดเป้าหมายรายวัน ชุดคำศัพท์เริ่มต้น และเวลาแจ้งเตือน',
                          style: TextStyle(color: c.mutedInk, fontSize: 12),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 18),
              Text(
                '1. เป้าหมายคำศัพท์ต่อวัน',
                style: TextStyle(fontWeight: FontWeight.w700, color: c.ink),
              ),
              const SizedBox(height: 8),
              SegmentedButton<int>(
                segments: const [
                  ButtonSegment(value: 10, label: Text('10 คำ')),
                  ButtonSegment(value: 20, label: Text('20 คำ')),
                  ButtonSegment(value: 30, label: Text('30 คำ')),
                ],
                selected: {_dailyGoal},
                onSelectionChanged: (s) => setState(() => _dailyGoal = s.first),
              ),
              const SizedBox(height: 18),
              Row(
                children: [
                  Expanded(
                    child: Text(
                      '2. เลือกชุดคำศัพท์เริ่มต้น (ระดับ A1 ใช้งานออฟไลน์)',
                      style:
                          TextStyle(fontWeight: FontWeight.w700, color: c.ink),
                    ),
                  ),
                  const SizedBox(width: 8),
                  Text(
                    'รวม $_totalSelectedWords คำ',
                    style: TextStyle(
                      fontWeight: FontWeight.w800,
                      color: c.primary,
                      fontSize: 13,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              ..._packs.map((pack) {
                final checked = _selectedPacks.contains(pack.id);
                return Padding(
                  padding: const EdgeInsets.only(bottom: 8),
                  child: AppCard(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                    child: CheckboxListTile(
                      value: checked,
                      onChanged: (v) {
                        setState(() {
                          if (v == true) {
                            _selectedPacks.add(pack.id);
                          } else {
                            _selectedPacks.remove(pack.id);
                          }
                        });
                      },
                      title: Text(
                        '${pack.name} (${pack.nameTh})',
                        style: const TextStyle(fontWeight: FontWeight.w700),
                      ),
                      subtitle: Text(
                        '${pack.words.length} คำ พร้อม IPA และประโยคตัวอย่าง',
                        style: TextStyle(color: c.mutedInk, fontSize: 12),
                      ),
                    ),
                  ),
                );
              }),
              const SizedBox(height: 12),
              Text(
                '3. เวลาแจ้งเตือนทบทวนรายวัน',
                style: TextStyle(fontWeight: FontWeight.w700, color: c.ink),
              ),
              const SizedBox(height: 8),
              AppCard(
                onTap: () async {
                  final picked = await showTimePicker(
                    context: context,
                    initialTime: _reminderTime,
                  );
                  if (picked != null) setState(() => _reminderTime = picked);
                },
                child: Row(
                  children: [
                    Icon(Icons.notifications_active_outlined, color: c.primary),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'เตือนทุกวันเวลา ${_formatTime(_reminderTime)} น.',
                            style: const TextStyle(fontWeight: FontWeight.w700),
                          ),
                          Text(
                            'เปิดใช้งานช่วงเวลางดรบกวนอัตโนมัติ 22:00–07:00 น.',
                            style: TextStyle(color: c.mutedInk, fontSize: 12),
                          ),
                        ],
                      ),
                    ),
                    const Icon(Icons.chevron_right),
                  ],
                ),
              ),
              const SizedBox(height: 22),
              FilledButton(
                onPressed: _saving ? null : () => _finish(skipPacks: false),
                child: _saving
                    ? const SizedBox(
                        width: 20,
                        height: 20,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      )
                    : Text(
                        _selectedPacks.isEmpty
                            ? 'เริ่มต้นด้วยคลังคำศัพท์ว่าง'
                            : 'เริ่มใช้งานทันที (โหลด $_totalSelectedWords คำ)',
                      ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
