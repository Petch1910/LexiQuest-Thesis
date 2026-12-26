import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:vocab_learning_app/data/models.dart';

class AuthService {
  AuthService({
    FirebaseAuth? auth,
    FirebaseFirestore? firestore,
  })  : _auth = auth ?? FirebaseAuth.instance,
        _db = firestore ?? FirebaseFirestore.instance;

  final FirebaseAuth _auth;
  final FirebaseFirestore _db;

  Stream<User?> get authStateChanges => _auth.userChanges();
  User? get currentUser => _auth.currentUser;

  /// Validates Thai PDPA Section 20 consent rules (legal majority >= 20).
  static String? validatePdpa({
    required int age,
    required PdpaConsent consent,
  }) {
    if (age < 5 || age > 120) {
      return 'กรุณาระบุอายุระหว่าง 5 ถึง 120 ปี';
    }
    if (!consent.accepted) {
      return 'กรุณายอมรับนโยบายความเป็นส่วนตัว (PDPA) ก่อนสร้างบัญชี';
    }
    if (age < 20) {
      if (!consent.guardianVerified ||
          (consent.guardianName?.trim().isEmpty ?? true) ||
          (consent.guardianRelation?.trim().isEmpty ?? true) ||
          (consent.guardianContact?.trim().isEmpty ?? true)) {
        return 'ผู้เยาว์อายุต่ำกว่า 20 ปี ต้องกรอกข้อมูลและยืนยันความยินยอมจากผู้ปกครองตาม พ.ร.บ. PDPA มาตรา 20';
      }
    }
    return null;
  }

  Future<User> signIn({
    required String email,
    required String password,
  }) async {
    final cred = await _auth.signInWithEmailAndPassword(
      email: email.trim(),
      password: password,
    );
    final user = cred.user!;
    await _ensureUserDocAndMigrate2024(user);
    return user;
  }

  Future<User> register({
    required String displayName,
    required String email,
    required String password,
    required int age,
    required PdpaConsent pdpaConsent,
  }) async {
    final pdpaError = validatePdpa(age: age, consent: pdpaConsent);
    if (pdpaError != null) {
      throw ArgumentError(pdpaError);
    }

    final cred = await _auth.createUserWithEmailAndPassword(
      email: email.trim(),
      password: password,
    );
    final user = cred.user!;
    await user.updateDisplayName(displayName.trim());

    final profile = UserProfile(
      uid: user.uid,
      displayName: displayName.trim(),
      email: email.trim(),
      age: age,
      pdpaConsent: PdpaConsent(
        accepted: pdpaConsent.accepted,
        acceptedAt: pdpaConsent.acceptedAt ?? DateTime.now().toUtc(),
        guardianName: age < 20 ? pdpaConsent.guardianName?.trim() : null,
        guardianRelation: age < 20 ? pdpaConsent.guardianRelation?.trim() : null,
        guardianContact: age < 20 ? pdpaConsent.guardianContact?.trim() : null,
        guardianVerified: age < 20 ? pdpaConsent.guardianVerified : false,
      ),
      migratedFrom2024: true,
    );

    await _db.collection('users').doc(user.uid).set(profile.toMap());
    await _migrateLegacyState2024(user.uid);
    await user.sendEmailVerification();
    return user;
  }

  Future<void> _ensureUserDocAndMigrate2024(User user) async {
    final docRef = _db.collection('users').doc(user.uid);
    final snap = await docRef.get();
    if (!snap.exists) {
      final profile = UserProfile(
        uid: user.uid,
        displayName: user.displayName ?? 'ผู้เรียน',
        email: user.email ?? '',
        age: 20,
        onboardingDone: false,
      );
      await docRef.set(profile.toMap());
    }
    await _migrateLegacyState2024(user.uid);
  }

  /// Idempotent one-time migration of legacy 2024 `state/{uid}.totalPoints`
  /// without deleting legacy documents.
  Future<void> _migrateLegacyState2024(String uid) async {
    final userRef = _db.collection('users').doc(uid);
    final userSnap = await userRef.get();
    if (userSnap.data()?['migratedFrom2024'] == true) return;

    final legacySnap = await _db.collection('state').doc(uid).get();
    final legacyPoints = (legacySnap.data()?['totalPoints'] as num?)?.toInt() ?? 0;

    await _db.runTransaction((tx) async {
      final fresh = await tx.get(userRef);
      if (fresh.data()?['migratedFrom2024'] == true) return;
      final curCum = (fresh.data()?['cumulativeScore'] as num?)?.toInt() ?? 0;
      final curSpend = (fresh.data()?['spendablePoints'] as num?)?.toInt() ?? 0;
      tx.set(
        userRef,
        {
          'cumulativeScore': curCum + legacyPoints,
          'spendablePoints': curSpend + legacyPoints,
          'migratedFrom2024': true,
          'updatedAt': FieldValue.serverTimestamp(),
        },
        SetOptions(merge: true),
      );
    });
  }

  Future<void> sendEmailVerification() async {
    final user = _auth.currentUser;
    if (user == null) {
      throw StateError('ไม่พบบัญชีผู้ใช้ที่กำลังเข้าสู่ระบบ');
    }
    await user.sendEmailVerification();
  }

  Future<void> sendPasswordResetEmail(String email) =>
      _auth.sendPasswordResetEmail(email: email.trim());

  /// Forces a server reload on FirebaseAuth before checking `emailVerified`.
  Future<bool> reloadAndCheckVerified() async {
    final user = _auth.currentUser;
    if (user == null) return false;
    await user.reload();
    return _auth.currentUser?.emailVerified ?? false;
  }

  Future<void> signOut() => _auth.signOut();

  Future<void> reauthenticateWithPassword(String password) async {
    final user = _auth.currentUser;
    if (user == null || user.email == null) {
      throw StateError('ไม่พบอีเมลสำหรับยืนยันตัวตน');
    }
    final cred = EmailAuthProvider.credential(
      email: user.email!,
      password: password,
    );
    await user.reauthenticateWithCredential(cred);
  }

  /// Permanently deletes all user subcollections, profile doc, and Firebase Auth
  /// account (Thai PDPA right to erasure & consent withdrawal).
  Future<void> deleteAccountAndWithdrawConsent({
    String? passwordForReauth,
  }) async {
    final user = _auth.currentUser;
    if (user == null) return;

    if (passwordForReauth != null && passwordForReauth.isNotEmpty) {
      await reauthenticateWithPassword(passwordForReauth);
    }

    final uid = user.uid;
    final userRef = _db.collection('users').doc(uid);

    const subcollections = [
      'categories',
      'words',
      'review_logs',
      'assessments',
      'inventory',
      'quests',
      'telemetry',
    ];

    for (final sub in subcollections) {
      final snap = await userRef.collection(sub).get();
      if (snap.docs.isEmpty) continue;
      // Delete in chunks of 400 to respect Firestore 500-op batch limit
      for (var i = 0; i < snap.docs.length; i += 400) {
        final batch = _db.batch();
        final end = (i + 400 < snap.docs.length) ? i + 400 : snap.docs.length;
        for (var j = i; j < end; j++) {
          batch.delete(snap.docs[j].reference);
        }
        await batch.commit();
      }
    }

    await userRef.delete();
    await user.delete();
  }
}
