import 'dart:async';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/auth_service.dart';

class AuthRecoveryScreen extends StatefulWidget {
  const AuthRecoveryScreen({
    super.key,
    this.initialTab = 0,
    this.prefillEmail = '',
    this.onVerified,
  });

  final int initialTab;
  final String prefillEmail;
  final VoidCallback? onVerified;

  @override
  State<AuthRecoveryScreen> createState() => _AuthRecoveryScreenState();
}

class _AuthRecoveryScreenState extends State<AuthRecoveryScreen>
    with SingleTickerProviderStateMixin {
  late final TabController _tabs;
  late final TextEditingController _resetEmailCtrl;

  Timer? _cooldownTimer;
  int _cooldownSec = 0;
  bool _checking = false;
  String? _statusMsg;
  bool _isError = false;

  @override
  void initState() {
    super.initState();
    _tabs = TabController(
      length: 2,
      vsync: this,
      initialIndex: widget.initialTab.clamp(0, 1),
    );
    _resetEmailCtrl = TextEditingController(text: widget.prefillEmail);
  }

  @override
  void dispose() {
    _cooldownTimer?.cancel();
    _tabs.dispose();
    _resetEmailCtrl.dispose();
    super.dispose();
  }

  void _startCooldown() {
    _cooldownTimer?.cancel();
    setState(() => _cooldownSec = 60);
    _cooldownTimer = Timer.periodic(const Duration(seconds: 1), (t) {
      if (!mounted) {
        t.cancel();
        return;
      }
      if (_cooldownSec <= 1) {
        t.cancel();
        setState(() => _cooldownSec = 0);
      } else {
        setState(() => _cooldownSec--);
      }
    });
  }

  String _formatCooldown(int s) {
    final m = (s ~/ 60).toString().padLeft(2, '0');
    final rem = (s % 60).toString().padLeft(2, '0');
    return '$m:$rem';
  }

  Future<void> _resendVerify() async {
    if (_cooldownSec > 0) return;
    try {
      await context.read<AuthService>().sendEmailVerification();
      _startCooldown();
      setState(() {
        _isError = false;
        _statusMsg = 'ส่งลิงก์ยืนยันอีเมลใหม่เรียบร้อยแล้ว กรุณาตรวจกล่องจดหมายหรือโฟลเดอร์สแปม';
      });
    } catch (e) {
      setState(() {
        _isError = true;
        _statusMsg = 'ส่งลิงก์ไม่สำเร็จ: $e';
      });
    }
  }

  Future<void> _checkVerified() async {
    setState(() {
      _checking = true;
      _statusMsg = null;
    });
    try {
      final ok = await context.read<AuthService>().reloadAndCheckVerified();
      if (!mounted) return;
      if (ok) {
        widget.onVerified?.call();
        if (Navigator.of(context).canPop()) {
          Navigator.of(context).pop(true);
        }
      } else {
        setState(() {
          _isError = true;
          _statusMsg =
              'ยังไม่พบการยืนยันอีเมล กรุณาแตะลิงก์ในอีเมลแล้วกดตรวจสอบอีกครั้ง';
        });
      }
    } catch (e) {
      if (!mounted) return;
      setState(() {
        _isError = true;
        _statusMsg = 'ตรวจสอบสถานะไม่สำเร็จ: $e';
      });
    } finally {
      if (mounted) setState(() => _checking = false);
    }
  }

  Future<void> _sendReset() async {
    if (_cooldownSec > 0) return;
    final email = _resetEmailCtrl.text.trim();
    if (email.isEmpty || !email.contains('@')) {
      setState(() {
        _isError = true;
        _statusMsg = 'กรุณากรอกอีเมลให้ถูกต้อง';
      });
      return;
    }
    try {
      await context.read<AuthService>().sendPasswordResetEmail(email);
      _startCooldown();
      setState(() {
        _isError = false;
        _statusMsg = 'ส่งลิงก์ตั้งรหัสผ่านใหม่ไปที่ $email แล้ว';
      });
    } catch (e) {
      setState(() {
        _isError = true;
        _statusMsg = 'ส่งลิงก์รีเซ็ตไม่สำเร็จ: $e';
      });
    }
  }

  Future<void> _openMailApp() async {
    final launched = await launchUrl(
      Uri(scheme: 'mailto'),
      mode: LaunchMode.externalApplication,
    );
    if (!launched && mounted) {
      setState(() {
        _isError = false;
        _statusMsg =
            'ไม่พบแอปพลิเคชันอีเมลบนอุปกรณ์นี้ คุณสามารถเปิดอีเมลผ่านเว็บเบราว์เซอร์เพื่อแตะลิงก์ยืนยันได้';
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final currentEmail = context.read<AuthService>().currentUser?.email ?? '';

    return Scaffold(
      appBar: AppBar(
        title: const Text('ยืนยันอีเมลและกู้คืนรหัสผ่าน'),
        bottom: TabBar(
          controller: _tabs,
          tabs: const [
            Tab(text: 'ยืนยันอีเมล'),
            Tab(text: 'รีเซ็ตรหัสผ่าน'),
          ],
        ),
      ),
      body: TabBarView(
        controller: _tabs,
        children: [
          // Tab 0: Email Verification
          SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Center(child: LexiMascot(size: 68)),
                const SizedBox(height: 12),
                Text(
                  'ยืนยันตัวตนผ่านลิงก์ทางอีเมล',
                  textAlign: TextAlign.center,
                  style: Theme.of(context)
                      .textTheme
                      .titleMedium
                      ?.copyWith(fontWeight: FontWeight.w800),
                ),
                const SizedBox(height: 6),
                Text(
                  currentEmail.isNotEmpty
                      ? 'ระบบส่งลิงก์ยืนยันไปที่ $currentEmail แล้ว'
                      : 'กรุณาเปิดกล่องจดหมายแล้วแตะลิงก์ยืนยันบัญชี',
                  textAlign: TextAlign.center,
                  style: TextStyle(color: c.mutedInk, fontSize: 13),
                ),
                const SizedBox(height: 16),
                if (_statusMsg != null) ...[
                  AppCard(
                    color: _isError ? c.errorBg : c.correctBg,
                    padding: const EdgeInsets.all(12),
                    child: Text(
                      _statusMsg!,
                      style: TextStyle(
                        color: _isError ? c.error : c.correct,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  const SizedBox(height: 14),
                ],
                FilledButton.icon(
                  onPressed: _checking ? null : _checkVerified,
                  icon: const Icon(Icons.verified_outlined),
                  label: Text(
                    _checking
                        ? 'กำลังตรวจสอบกับเซิร์ฟเวอร์...'
                        : 'ฉันยืนยันอีเมลแล้ว • ตรวจสอบสถานะ',
                  ),
                ),
                const SizedBox(height: 10),
                OutlinedButton.icon(
                  onPressed: _openMailApp,
                  icon: const Icon(Icons.mail_outline),
                  label: const Text('เปิดแอปอีเมลบนเครื่อง'),
                ),
                const SizedBox(height: 10),
                OutlinedButton(
                  onPressed: _cooldownSec > 0 ? null : _resendVerify,
                  child: Text(
                    _cooldownSec > 0
                        ? 'ส่งลิงก์ซ้ำได้ใน ${_formatCooldown(_cooldownSec)}'
                        : 'ส่งลิงก์ยืนยันอีเมลอีกครั้ง',
                  ),
                ),
                const SizedBox(height: 16),
                Text(
                  'หมายเหตุ: หากเปิดลิงก์ยืนยันจากอุปกรณ์อื่นหรือเว็บเบราว์เซอร์ กรุณากลับมาแตะปุ่มด้านบนเพื่อตรวจสอบสถานะอีกครั้ง',
                  textAlign: TextAlign.center,
                  style: TextStyle(color: c.mutedInk, fontSize: 12),
                ),
                const SizedBox(height: 12),
                TextButton(
                  onPressed: () async {
                    await context.read<AuthService>().signOut();
                    if (context.mounted && Navigator.of(context).canPop()) {
                      Navigator.of(context).pop();
                    }
                  },
                  child: const Text('ออกจากระบบ / เปลี่ยนบัญชี'),
                ),
              ],
            ),
          ),

          // Tab 1: Password Reset
          SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  'ส่งลิงก์ตั้งรหัสผ่านใหม่ทางอีเมล',
                  style: Theme.of(context)
                      .textTheme
                      .titleMedium
                      ?.copyWith(fontWeight: FontWeight.w800),
                ),
                const SizedBox(height: 12),
                if (_statusMsg != null) ...[
                  AppCard(
                    color: _isError ? c.errorBg : c.correctBg,
                    padding: const EdgeInsets.all(12),
                    child: Text(
                      _statusMsg!,
                      style: TextStyle(
                        color: _isError ? c.error : c.correct,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  const SizedBox(height: 12),
                ],
                TextField(
                  controller: _resetEmailCtrl,
                  keyboardType: TextInputType.emailAddress,
                  decoration: const InputDecoration(
                    labelText: 'อีเมลที่ใช้สมัคร',
                    prefixIcon: Icon(Icons.email_outlined),
                  ),
                ),
                const SizedBox(height: 14),
                FilledButton(
                  onPressed: _cooldownSec > 0 ? null : _sendReset,
                  child: Text(
                    _cooldownSec > 0
                        ? 'ส่งลิงก์ซ้ำได้ใน ${_formatCooldown(_cooldownSec)}'
                        : 'ส่งลิงก์รีเซ็ตรหัสผ่าน',
                  ),
                ),
                const SizedBox(height: 10),
                OutlinedButton.icon(
                  onPressed: _openMailApp,
                  icon: const Icon(Icons.mail_outline),
                  label: const Text('เปิดแอปอีเมลบนเครื่อง'),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
