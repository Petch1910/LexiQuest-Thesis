import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/reminder_service.dart';

/// Screen 24: Edit Profile, Daily Reminder + Quiet Hours (22:00-07:00) + Permanent PDPA Account Delete
Future<void> showProfileReminderModal(
  BuildContext context, {
  required String uid,
  required UserProfile profile,
}) =>
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (_) => _ProfileReminderSheet(uid: uid, profile: profile),
    );

class _ProfileReminderSheet extends StatefulWidget {
  const _ProfileReminderSheet({
    required this.uid,
    required this.profile,
  });

  final String uid;
  final UserProfile profile;

  @override
  State<_ProfileReminderSheet> createState() => _ProfileReminderSheetState();
}

class _ProfileReminderSheetState extends State<_ProfileReminderSheet> {
  late final TextEditingController _nameCtrl;
  late final TextEditingController _ageCtrl;
  late final TextEditingController _guardianNameCtrl;
  late final TextEditingController _guardianRelCtrl;
  late final TextEditingController _guardianContactCtrl;
  late bool _guardianVerified;
  late String _accent;
  late int _dailyGoal;
  late String _reminderTime;
  late bool _quietHoursEnabled;
  bool _saving = false;
  String? _statusNote;

  int get _parsedAge => int.tryParse(_ageCtrl.text.trim()) ?? widget.profile.age;
  bool get _isMinor => _parsedAge < 20;

  @override
  void initState() {
    super.initState();
    _nameCtrl = TextEditingController(text: widget.profile.displayName);
    _ageCtrl = TextEditingController(text: widget.profile.age.toString());
    _guardianNameCtrl =
        TextEditingController(text: widget.profile.pdpaConsent.guardianName ?? '');
    _guardianRelCtrl =
        TextEditingController(text: widget.profile.pdpaConsent.guardianRelation ?? '');
    _guardianContactCtrl =
        TextEditingController(text: widget.profile.pdpaConsent.guardianContact ?? '');
    _guardianVerified = widget.profile.pdpaConsent.guardianVerified;
    _accent = widget.profile.ttsAccent;
    _dailyGoal = widget.profile.dailyGoal;
    _reminderTime = widget.profile.reminderTime;
    _quietHoursEnabled = widget.profile.quietHoursEnabled;
  }

  @override
  void dispose() {
    _nameCtrl.dispose();
    _ageCtrl.dispose();
    _guardianNameCtrl.dispose();
    _guardianRelCtrl.dispose();
    _guardianContactCtrl.dispose();
    super.dispose();
  }

  Future<void> _pickReminderTime() async {
    final parts = _reminderTime.split(':');
    final initial = TimeOfDay(
      hour: parts.length == 2 ? (int.tryParse(parts[0]) ?? 20) : 20,
      minute: parts.length == 2 ? (int.tryParse(parts[1]) ?? 0) : 0,
    );
    final picked = await showTimePicker(context: context, initialTime: initial);
    if (picked != null) {
      setState(() {
        _reminderTime =
            '${picked.hour.toString().padLeft(2, '0')}:${picked.minute.toString().padLeft(2, '0')}';
      });
    }
  }

  Future<void> _save() async {
    final name = _nameCtrl.text.trim();
    final age = int.tryParse(_ageCtrl.text.trim()) ?? widget.profile.age;
    if (name.isEmpty || age < 5 || age > 120) {
      setState(() => _statusNote = 'กรุณากรอกชื่อและอายุ 5–120 ปีให้ถูกต้อง');
      return;
    }

    final updatedConsent = PdpaConsent(
      accepted: widget.profile.pdpaConsent.accepted,
      acceptedAt: widget.profile.pdpaConsent.acceptedAt,
      guardianName: age < 20 ? _guardianNameCtrl.text.trim() : null,
      guardianRelation: age < 20 ? _guardianRelCtrl.text.trim() : null,
      guardianContact: age < 20 ? _guardianContactCtrl.text.trim() : null,
      guardianVerified: age < 20 ? _guardianVerified : false,
    );

    if (age < 20 &&
        (!updatedConsent.guardianVerified ||
            (updatedConsent.guardianName?.isEmpty ?? true) ||
            (updatedConsent.guardianRelation?.isEmpty ?? true) ||
            (updatedConsent.guardianContact?.isEmpty ?? true))) {
      setState(() => _statusNote =
          'สำหรับผู้ที่มีอายุต่ำกว่า 20 ปี กรุณากรอกข้อมูลและยืนยันความยินยอมจากผู้ปกครองตาม พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล มาตรา 20');
      return;
    }

    setState(() {
      _saving = true;
      _statusNote = null;
    });
    try {
      final fs = context.read<FirestoreService>();
      final reminder = context.read<ReminderService>();
      await reminder.requestPermission();
      final quietMsg = await reminder.scheduleDailyReminder(
        timeHHmm: _reminderTime,
        quietHoursEnabled: _quietHoursEnabled,
        quietStart: widget.profile.quietStart,
        quietEnd: widget.profile.quietEnd,
      );

      await fs.updateProfileFields(widget.uid, {
        'displayName': name,
        'age': age,
        'isMinor': age < 20,
        'pdpaConsent': updatedConsent.toMap(),
        'ttsAccent': _accent,
        'dailyGoal': _dailyGoal,
        'reminderTime': _reminderTime,
        'quietHoursEnabled': _quietHoursEnabled,
      });

      if (!mounted) return;
      if (quietMsg != null) {
        ScaffoldMessenger.of(context)
            .showSnackBar(SnackBar(content: Text(quietMsg)));
      }
      Navigator.of(context).pop();
    } finally {
      if (mounted) setState(() => _saving = false);
    }
  }

  Future<void> _deleteAccountPermanent() async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('ยืนยันลบบัญชีถาวร (สิทธิ์ PDPA)'),
        content: const Text(
          'การดำเนินการนี้จะลบข้อมูลคำศัพท์ ประวัติการทบทวน คะแนน และบัญชีผู้ใช้ของคุณอย่างถาวรโดยไม่สามารถกู้คืนได้ คุณต้องการยืนยันหรือไม่?',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: const Text('ยกเลิก'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(true),
            child: const Text('ลบบัญชีถาวร'),
          ),
        ],
      ),
    );
    if (confirmed != true || !mounted) return;

    final auth = context.read<AuthService>();
    try {
      await auth.deleteAccountAndWithdrawConsent();
      if (mounted) Navigator.of(context).pop();
    } on FirebaseAuthException catch (e) {
      if (e.code == 'requires-recent-login' && mounted) {
        final pw = await _promptReauthPassword();
        if (pw != null && pw.isNotEmpty && mounted) {
          await auth.deleteAccountAndWithdrawConsent(passwordForReauth: pw);
          if (mounted) Navigator.of(context).pop();
        }
      } else if (mounted) {
        setState(() => _statusNote = 'ลบบัญชีไม่สำเร็จ (${e.code})');
      }
    } catch (e) {
      if (mounted) setState(() => _statusNote = 'ลบบัญชีไม่สำเร็จ: $e');
    }
  }

  Future<String?> _promptReauthPassword() async {
    final pwCtrl = TextEditingController();
    final res = await showDialog<String>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('ยืนยันรหัสผ่านอีกครั้ง'),
        content: TextField(
          controller: pwCtrl,
          obscureText: true,
          decoration: const InputDecoration(
            labelText: 'รหัสผ่านปัจจุบัน',
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: const Text('ยกเลิก'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(pwCtrl.text),
            child: const Text('ยืนยันและลบบัญชี'),
          ),
        ],
      ),
    );
    pwCtrl.dispose();
    return res;
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return Padding(
      padding: EdgeInsets.fromLTRB(
        20,
        4,
        20,
        MediaQuery.of(context).viewInsets.bottom + 20,
      ),
      child: SingleChildScrollView(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              'แก้ไขโปรไฟล์ การแจ้งเตือน และสิทธิ์ PDPA',
              style: Theme.of(context)
                  .textTheme
                  .titleMedium
                  ?.copyWith(fontWeight: FontWeight.w800),
            ),
            const SizedBox(height: 12),
            if (_statusNote != null) ...[
              AppCard(
                color: c.errorBg,
                padding: const EdgeInsets.all(10),
                child: Text(_statusNote!, style: TextStyle(color: c.error)),
              ),
              const SizedBox(height: 10),
            ],
            TextField(
              controller: _nameCtrl,
              decoration: const InputDecoration(labelText: 'ชื่อที่แสดง'),
            ),
            const SizedBox(height: 10),
            TextField(
              controller: _ageCtrl,
              keyboardType: TextInputType.number,
              onChanged: (_) => setState(() {}),
              decoration: const InputDecoration(labelText: 'อายุ (ปี)'),
            ),
            if (_isMinor) ...[
              const SizedBox(height: 10),
              AppCard(
                color: c.warningBg,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'ข้อมูลความยินยอมของผู้ปกครอง (สำหรับผู้ที่มีอายุต่ำกว่า 20 ปี)',
                      style: TextStyle(
                        fontWeight: FontWeight.w800,
                        color: c.warning,
                        fontSize: 12,
                      ),
                    ),
                    const SizedBox(height: 8),
                    TextField(
                      controller: _guardianNameCtrl,
                      decoration: const InputDecoration(
                        labelText: 'ชื่อ-นามสกุลผู้ปกครอง',
                      ),
                    ),
                    const SizedBox(height: 8),
                    TextField(
                      controller: _guardianRelCtrl,
                      decoration: const InputDecoration(
                        labelText: 'ความสัมพันธ์',
                      ),
                    ),
                    const SizedBox(height: 8),
                    TextField(
                      controller: _guardianContactCtrl,
                      decoration: const InputDecoration(
                        labelText: 'เบอร์โทรหรืออีเมลผู้ปกครอง',
                      ),
                    ),
                    CheckboxListTile(
                      contentPadding: EdgeInsets.zero,
                      value: _guardianVerified,
                      onChanged: (v) =>
                          setState(() => _guardianVerified = v ?? false),
                      controlAffinity: ListTileControlAffinity.leading,
                      title: const Text(
                        'ผู้ปกครองรับทราบและให้ความยินยอมตาม พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล',
                        style: TextStyle(fontSize: 12),
                      ),
                    ),
                  ],
                ),
              ),
            ],
            const SizedBox(height: 12),
            Row(
              children: [
                Expanded(
                  child: DropdownButtonFormField<String>(
                    initialValue: _accent,
                    isExpanded: true,
                    decoration: const InputDecoration(labelText: 'สำเนียงเสียง'),
                    items: const [
                      DropdownMenuItem(
                        value: 'en-US',
                        child: Text('US English', overflow: TextOverflow.ellipsis),
                      ),
                      DropdownMenuItem(
                        value: 'en-GB',
                        child: Text('UK English', overflow: TextOverflow.ellipsis),
                      ),
                    ],
                    onChanged: (v) => setState(() => _accent = v ?? 'en-US'),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: DropdownButtonFormField<int>(
                    initialValue: _dailyGoal,
                    isExpanded: true,
                    decoration: const InputDecoration(labelText: 'เป้ารายวัน'),
                    items: const [10, 20, 30]
                        .map((g) => DropdownMenuItem(
                              value: g,
                              child: Text(
                                '$g คำ/วัน',
                                overflow: TextOverflow.ellipsis,
                              ),
                            ))
                        .toList(),
                    onChanged: (v) => setState(() => _dailyGoal = v ?? 20),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),
            AppCard(
              onTap: _pickReminderTime,
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
              child: Row(
                children: [
                  Icon(Icons.alarm_rounded, color: c.primary),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      'เวลาแจ้งเตือนรายวัน: $_reminderTime น.',
                      style: const TextStyle(fontWeight: FontWeight.w700),
                    ),
                  ),
                  const Text('เปลี่ยน'),
                ],
              ),
            ),
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              title: const Text(
                'เปิดใช้งานช่วงเวลางดรบกวน (22:00–07:00 น.)',
                style: TextStyle(fontWeight: FontWeight.w700, fontSize: 13),
              ),
              value: _quietHoursEnabled,
              onChanged: (v) => setState(() => _quietHoursEnabled = v),
            ),
            const SizedBox(height: 10),
            FilledButton(
              onPressed: _saving ? null : _save,
              child: Text(_saving ? 'กำลังบันทึก...' : 'บันทึกการตั้งค่า'),
            ),
            const SizedBox(height: 14),
            OutlinedButton.icon(
              style: OutlinedButton.styleFrom(
                foregroundColor: c.error,
                side: BorderSide(color: c.error),
              ),
              onPressed: _deleteAccountPermanent,
              icon: const Icon(Icons.delete_forever_outlined),
              label: const Text('ถอนความยินยอมและลบบัญชีถาวร (PDPA)'),
            ),
          ],
        ),
      ),
    );
  }
}
