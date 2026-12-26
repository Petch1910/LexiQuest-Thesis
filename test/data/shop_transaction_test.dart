import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';

void main() {
  group('Online-Only Atomic Shop, Dual-Currency & Idempotent Quests', () {
    test('blocks purchase when offline without deducting points', () async {
      final db = FakeFirebaseFirestore();
      await db.collection('users').doc('u1').set({
        'cumulativeScore': 500,
        'spendablePoints': 500,
      });
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      await expectLater(
        () => service.purchaseShopItemAtomic(
          'u1',
          kShopCatalog.first,
          isOnline: false,
        ),
        throwsStateError,
      );

      final user = await db.collection('users').doc('u1').get();
      expect(user.data()!['spendablePoints'], 500);
      expect(user.data()!['cumulativeScore'], 500);
    });

    test('deducts ONLY spendablePoints, keeps cumulativeScore immutable, guards double-spend', () async {
      final db = FakeFirebaseFirestore();
      await db.collection('users').doc('u1').set({
        'cumulativeScore': 500,
        'spendablePoints': 200,
      });
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      final item = kShopCatalog.first; // cost 150
      await service.purchaseShopItemAtomic('u1', item, isOnline: true);

      final user = await db.collection('users').doc('u1').get();
      expect(user.data()!['spendablePoints'], 50);
      expect(user.data()!['cumulativeScore'], 500); // Immutable!

      // Second purchase of the same item must fail (double-spend guard)
      await expectLater(
        () => service.purchaseShopItemAtomic('u1', item, isOnline: true),
        throwsStateError,
      );
    });

    test('claimQuestRewardAtomic is idempotent for same day and questId', () async {
      final db = FakeFirebaseFirestore();
      await db.collection('users').doc('u1').set({
        'cumulativeScore': 100,
        'spendablePoints': 100,
        'xp': 20,
      });
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      final first = await service.claimQuestRewardAtomic(
        'u1',
        dateKey: '2026-12-26',
        questId: 'q_review_10',
        rewardPoints: 30,
        rewardXp: 40,
      );
      final second = await service.claimQuestRewardAtomic(
        'u1',
        dateKey: '2026-12-26',
        questId: 'q_review_10',
        rewardPoints: 30,
        rewardXp: 40,
      );

      expect(first, isTrue);
      expect(second, isFalse);

      final user = await db.collection('users').doc('u1').get();
      expect(user.data()!['cumulativeScore'], 130);
      expect(user.data()!['spendablePoints'], 130);
      expect(user.data()!['xp'], 60);
    });
  });
}
