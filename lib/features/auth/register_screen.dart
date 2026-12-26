import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/models.dart';

class RegisterScreen extends StatefulWidget {
  const RegisterScreen({super.key});

  @override
  State<RegisterScreen> createState() => _RegisterScreenState();
}

class _RegisterScreenState extends State<RegisterScreen> {
  final _formKey = GlobalKey<FormState>();
  final _nameCtrl = TextEditingController();
  final _emailCtrl = TextEditingController();
  final _passCtrl = TextEditingController();
  final _ageCtrl = TextEditingController(text: '20');
  final _guardianNameCtrl = TextEditingController();
  final _guardianRelCtrl = TextEditingController();
  final _guardianContactCtrl = TextEditingController();

  bool _pdpaAccepted = false;
  bool _guardianVerified = false;
  bool _obscurePass = true;
  bool _loading = false;
  String? _error;

  int get _parsedAge => int.tryParse(_ageCtrl.text.trim()) ?? 20;
  bool get _isMinor => _parsedAge < 20;

  @override
  void dispose() {
    _nameCtrl.dispose();
    _emailCtrl.dispose();
    _passCtrl.dispose();
    _ageCtrl.dispose();
    _guardianNameCtrl.dispose();
    _guardianRelCtrl.dispose();
    _guardianContactCtrl.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    final age = _parsedAge;
    final consent = PdpaConsent(
      accepted: _pdpaAccepted,
      acceptedAt: DateTime.now().toUtc(),
      guardianName: _isMinor ? _guardianNameCtrl.text.trim() : null,
      guardianRelation: _isMinor ? _guardianRelCtrl.text.trim() : null,
      guardianContact: _isMinor ? _guardianContactCtrl.text.trim() : null,
      guardianVerified: _isMinor ? _guardianVerified : false,
    );

    final pdpaError = AuthService.validatePdpa(age: age, consent: consent);
    if (pdpaError != null) {
      setState(() => _error = pdpaError);
      return;
    }

    setState(() {
      _loading = true;
      _error = null;
    });
    try {
      await context.read<AuthService>().register(
            displayName: _nameCtrl.text,
            email: _emailCtrl.text,
            password: _passCtrl.text,
            age: age,
            pdpaConsent: consent,
          );
      if (!mounted) return;
      // Pop back to _AuthGate, which automatically renders AuthRecoveryScreen once
      if (Navigator.of(context).canPop()) {
        Navigator.of(context).pop();
      }
    } on FirebaseAuthException catch (e) {
      if (!mounted) return;
      setState(() {
        _error = switch (e.code) {
          'email-already-in-use' => 'อีเมลนี้ถูกใช้งานแล้ว',
          'weak-password' => 'รหัสผ่านต้องมีอย่างน้อย 6 ตัวอักษร',
          'invalid-email' => 'รูปแบบอีเมลไม่ถูกต้อง',
          'network-request-failed' =>
            'ไม่สามารถเชื่อมต่ออินเทอร์เน็ตได้ กรุณาตรวจสอบสัญญาณแล้วลองใหม่',
          _ => 'สร้างบัญชีไม่สำเร็จ (${e.code})',
        };
      });
    } catch (e) {
      if (!mounted) return;
      setState(() => _error = e.toString());
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final canSubmit = !_loading &&
        _pdpaAccepted &&
        (!_isMinor ||
            (_guardianVerified &&
                _guardianNameCtrl.text.trim().isNotEmpty &&
                _guardianRelCtrl.text.trim().isNotEmpty &&
                _guardianContactCtrl.text.trim().isNotEmpty));

    return Scaffold(
      appBar: AppBar(title: const Text('สร้างบัญชีใหม่')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                if (_error != null) ...[
                  AppCard(
                    color: c.errorBg,
                    padding: const EdgeInsets.all(12),
                    child: Text(
                      _error!,
                      style: TextStyle(
                        color: c.error,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  const SizedBox(height: 12),
                ],
                TextFormField(
                  controller: _nameCtrl,
                  textInputAction: TextInputAction.next,
                  decoration: const InputDecoration(
                    labelText: 'ชื่อที่แสดง',
                    prefixIcon: Icon(Icons.person_outline),
                  ),
                  validator: (v) =>
                      (v == null || v.trim().isEmpty) ? 'กรุณากรอกชื่อ' : null,
                ),
                const SizedBox(height: 12),
                TextFormField(
                  controller: _emailCtrl,
                  keyboardType: TextInputType.emailAddress,
                  autofillHints: const [AutofillHints.email],
                  textInputAction: TextInputAction.next,
                  decoration: const InputDecoration(
                    labelText: 'อีเมล',
                    prefixIcon: Icon(Icons.email_outlined),
                  ),
                  validator: (v) => (v == null || !v.contains('@'))
                      ? 'กรุณากรอกอีเมลให้ถูกต้อง'
                      : null,
                ),
                const SizedBox(height: 12),
                TextFormField(
                  controller: _passCtrl,
                  obscureText: _obscurePass,
                  autofillHints: const [AutofillHints.newPassword],
                  textInputAction: TextInputAction.next,
                  decoration: InputDecoration(
                    labelText: 'รหัสผ่าน (อย่างน้อย 6 ตัวอักษร)',
                    prefixIcon: const Icon(Icons.lock_outline),
                    suffixIcon: IconButton(
                      tooltip: _obscurePass ? 'แสดงรหัสผ่าน' : 'ซ่อนรหัสผ่าน',
                      onPressed: () =>
                          setState(() => _obscurePass = !_obscurePass),
                      icon: Icon(
                        _obscurePass ? Icons.visibility : Icons.visibility_off,
                      ),
                    ),
                  ),
                  validator: (v) => (v == null || v.length < 6)
                      ? 'รหัสผ่านต้องมีอย่างน้อย 6 ตัวอักษร'
                      : null,
                ),
                const SizedBox(height: 12),
                TextFormField(
                  controller: _ageCtrl,
                  keyboardType: TextInputType.number,
                  onChanged: (_) => setState(() {}),
                  decoration: const InputDecoration(
                    labelText: 'อายุ (ปี)',
                    helperText:
                        'หากผู้สมัครมีอายุต่ำกว่า 20 ปี จำเป็นต้องระบุข้อมูลและได้รับความยินยอมจากผู้ปกครองตาม พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล (PDPA) มาตรา 20',
                    helperMaxLines: 3,
                    prefixIcon: Icon(Icons.cake_outlined),
                  ),
                  validator: (v) {
                    final n = int.tryParse((v ?? '').trim());
                    if (n == null || n < 5 || n > 120) {
                      return 'กรุณาระบุอายุ 5–120 ปี';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 16),
                AppCard(
                  padding: const EdgeInsets.fromLTRB(8, 8, 12, 6),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      CheckboxListTile(
                        value: _pdpaAccepted,
                        onChanged: (v) =>
                            setState(() => _pdpaAccepted = v ?? false),
                        controlAffinity: ListTileControlAffinity.leading,
                        contentPadding: const EdgeInsets.symmetric(horizontal: 4),
                        titleAlignment: ListTileTitleAlignment.top,
                        title: const Text(
                          'ยินยอมนโยบายความเป็นส่วนตัว (PDPA)',
                          style: TextStyle(
                              fontWeight: FontWeight.w700, fontSize: 13),
                        ),
                        subtitle: Padding(
                          padding: const EdgeInsets.only(top: 4),
                          child: Text(
                            'ข้าพเจ้ายินยอมให้จัดเก็บข้อมูลสถิติการเรียนรู้เพื่อใช้ในการฝึกทบทวนและงานวิจัย โดยสามารถถอนความยินยอมและลบบัญชีได้ตลอดเวลาในหน้าตั้งค่า',
                            style: TextStyle(color: c.mutedInk, fontSize: 12),
                          ),
                        ),
                      ),
                      Padding(
                        padding: const EdgeInsets.only(left: 40),
                        child: TextButton.icon(
                          onPressed: () => showPdpaPrivacyNotice(context),
                          icon: const Icon(Icons.description_outlined, size: 16),
                          label: const Text(
                            'อ่านนโยบายความเป็นส่วนตัว (PDPA) ฉบับเต็ม',
                            style: TextStyle(fontSize: 12),
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
                if (_isMinor) ...[
                  const SizedBox(height: 14),
                  AppCard(
                    color: c.warningBg,
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          children: [
                            Icon(Icons.family_restroom, color: c.warning),
                            const SizedBox(width: 8),
                            Expanded(
                              child: Text(
                                'ข้อมูลความยินยอมของผู้ปกครอง (สำหรับผู้ที่มีอายุต่ำกว่า 20 ปี)',
                                style: TextStyle(
                                  fontWeight: FontWeight.w800,
                                  color: c.warning,
                                  fontSize: 13,
                                ),
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 12),
                        TextFormField(
                          controller: _guardianNameCtrl,
                          onChanged: (_) => setState(() {}),
                          decoration: const InputDecoration(
                            labelText: 'ชื่อ-นามสกุลผู้ปกครอง',
                          ),
                        ),
                        const SizedBox(height: 10),
                        TextFormField(
                          controller: _guardianRelCtrl,
                          onChanged: (_) => setState(() {}),
                          decoration: const InputDecoration(
                            labelText: 'ความสัมพันธ์ (เช่น บิดา, มารดา, ผู้ปกครอง)',
                          ),
                        ),
                        const SizedBox(height: 10),
                        TextFormField(
                          controller: _guardianContactCtrl,
                          onChanged: (_) => setState(() {}),
                          decoration: const InputDecoration(
                            labelText: 'เบอร์โทรหรืออีเมลผู้ปกครอง',
                          ),
                        ),
                        const SizedBox(height: 6),
                        CheckboxListTile(
                          contentPadding: EdgeInsets.zero,
                          value: _guardianVerified,
                          onChanged: (v) =>
                              setState(() => _guardianVerified = v ?? false),
                          controlAffinity: ListTileControlAffinity.leading,
                          title: Text(
                            'ข้าพเจ้าในฐานะผู้ปกครอง รับทราบและให้ความยินยอมแก่ผู้เยาว์ในการใช้งานแอปพลิเคชันและจัดเก็บข้อมูลเพื่อการวิจัย',
                            style: TextStyle(
                              fontSize: 12,
                              fontWeight: FontWeight.w700,
                              color: c.ink,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
                const SizedBox(height: 20),
                FilledButton(
                  onPressed: canSubmit ? _submit : null,
                  child: _loading
                      ? const SizedBox(
                          width: 20,
                          height: 20,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('สร้างบัญชีและส่งลิงก์ยืนยันอีเมล'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
