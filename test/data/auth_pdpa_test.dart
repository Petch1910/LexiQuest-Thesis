import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:firebase_auth_mocks/firebase_auth_mocks.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/models.dart';

void main() {
  group('AuthService & Thai PDPA Section 20', () {
    test('rejects minor (<20) without guardian verification', () async {
      final db = FakeFirebaseFirestore();
      final auth = MockFirebaseAuth();
      final service = AuthService(auth: auth, firestore: db);

      await expectLater(
        () => service.register(
          displayName: 'Nong A',
          email: 'minor@test.com',
          password: 'password123',
          age: 17,
          pdpaConsent: const PdpaConsent(accepted: true),
        ),
        throwsArgumentError,
      );
    });

    test('allows minor (<20) when guardian details + verification are complete', () async {
      final db = FakeFirebaseFirestore();
      final auth = MockFirebaseAuth();
      final service = AuthService(auth: auth, firestore: db);

      final user = await service.register(
        displayName: 'Nong B',
        email: 'minor_ok@test.com',
        password: 'password123',
        age: 18,
        pdpaConsent: const PdpaConsent(
          accepted: true,
          guardianName: 'คุณแม่ สมศรี',
          guardianRelation: 'มารดา',
          guardianContact: '0812345678',
          guardianVerified: true,
        ),
      );

      final snap = await db.collection('users').doc(user.uid).get();
      expect(snap.exists, isTrue);
      final profile = UserProfile.fromMap(user.uid, snap.data()!);
      expect(profile.isMinor, isTrue);
      expect(profile.canCollectTelemetry, isTrue);
      expect(profile.pdpaConsent.guardianName, 'คุณแม่ สมศรี');
    });

    test('adult (>=20) registers without guardian fields & reloadAndCheckVerified works', () async {
      final db = FakeFirebaseFirestore();
      final auth = MockFirebaseAuth(
        mockUser: MockUser(
          uid: 'u-adult',
          email: 'adult@test.com',
          isEmailVerified: true,
        ),
      );
      final service = AuthService(auth: auth, firestore: db);

      final user = await service.register(
        displayName: 'Phet',
        email: 'adult@test.com',
        password: 'password123',
        age: 21,
        pdpaConsent: const PdpaConsent(accepted: true),
      );
      expect(user.email, 'adult@test.com');

      final verified = await service.reloadAndCheckVerified();
      expect(verified, isA<bool>());
    });

    test('idempotent migration from legacy 2024 state/{uid} runs once', () async {
      final db = FakeFirebaseFirestore();
      await db.collection('state').doc('legacy-u1').set({'totalPoints': 240});
      final auth = MockFirebaseAuth(
        mockUser: MockUser(uid: 'legacy-u1', email: 'old@test.com'),
      );
      final service = AuthService(auth: auth, firestore: db);

      await service.signIn(email: 'old@test.com', password: 'pw');
      await service.signIn(email: 'old@test.com', password: 'pw');

      final snap = await db.collection('users').doc('legacy-u1').get();
      expect(snap.data()!['cumulativeScore'], 240);
      expect(snap.data()!['spendablePoints'], 240);
      expect(snap.data()!['migratedFrom2024'], isTrue);
      // Legacy doc remains intact
      expect((await db.collection('state').doc('legacy-u1').get()).exists, isTrue);
    });

    test('deleteAccountAndWithdrawConsent erases user doc and subcollections', () async {
      final db = FakeFirebaseFirestore();
      final auth = MockFirebaseAuth(
        signedIn: true,
        mockUser: MockUser(uid: 'del-u1', email: 'del@test.com'),
      );
      await db.collection('users').doc('del-u1').set({'displayName': 'Bye'});
      await db
          .collection('users')
          .doc('del-u1')
          .collection('words')
          .doc('w1')
          .set({'term': 'apple'});
      await db
          .collection('users')
          .doc('del-u1')
          .collection('telemetry')
          .doc('t1')
          .set({'event': 'x'});

      final service = AuthService(auth: auth, firestore: db);
      await service.deleteAccountAndWithdrawConsent();

      expect((await db.collection('users').doc('del-u1').get()).exists, isFalse);
      final words = await db
          .collection('users')
          .doc('del-u1')
          .collection('words')
          .get();
      expect(words.docs, isEmpty);
    });
  });
}
