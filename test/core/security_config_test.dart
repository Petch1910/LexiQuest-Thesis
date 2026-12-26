import 'dart:io';
import 'package:flutter_test/flutter_test.dart';

void main() {
  group('Security configuration contracts', () {
    test('AndroidManifest disables backup and cleartext traffic', () {
      final manifest =
          File('android/app/src/main/AndroidManifest.xml').readAsStringSync();
      expect(manifest, contains('android:allowBackup="false"'));
      expect(manifest, contains('android:usesCleartextTraffic="false"'));
    });

    test('firestore.rules enforces email verification, write-once assessments, and bounds', () {
      final rules = File('firestore.rules').readAsStringSync();
      expect(rules, contains('function isVerifiedOwner(uid)'));
      expect(rules, contains('request.auth.token.email_verified == true'));
      expect(rules, contains('function validAgeAndConsent(d)'));
      expect(rules, contains('function validNewUserProfile(d)'));
      expect(rules, contains('function validUserUpdate(oldD, newD, uid)'));
      expect(rules, contains('newD.preTestCompletedAt == request.time'));
      expect(rules, contains('newD.postTestCompletedAt == request.time && isPostTestUnlocked(uid)'));
      expect(rules, contains('request.resource.data.completedAt == request.time'));
      expect(rules, contains('request.resource.data.purchasedAt == request.time'));
      expect(RegExp(r'allow update:\s*if false;').allMatches(rules).length, greaterThanOrEqualTo(4));
    });
  });
}
