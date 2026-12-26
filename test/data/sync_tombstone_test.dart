import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';

void main() {
  group('Fresh-UUID Tombstone Wins & Soft-Delete Undo', () {
    test('soft-delete undo within window cancels commit and preserves word', () async {
      final db = FakeFirebaseFirestore();
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      final added = await service.addWord(
        'u1',
        term: 'airport',
        meaningTh: 'สนามบิน',
        categoryId: 'travel',
      );

      final handle = service.scheduleSoftDeleteWords(
        'u1',
        [added.id],
        delay: const Duration(milliseconds: 80),
      );
      expect(service.pendingSoftDeleteIds.value.contains(added.id), isTrue);

      handle.undo();
      expect(service.pendingSoftDeleteIds.value.contains(added.id), isFalse);

      await Future<void>.delayed(const Duration(milliseconds: 120));
      final active = await service.fetchActiveWords('u1');
      expect(active.length, 1);
      expect(active.first.id, added.id);
      expect(active.first.deletedAt, isNull);
    });

    test('tombstone wins after delay, and re-adding same term creates fresh UUID', () async {
      final db = FakeFirebaseFirestore();
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      final first = await service.addWord(
        'u1',
        term: 'airport',
        meaningTh: 'สนามบิน',
        categoryId: 'travel',
      );

      service.scheduleSoftDeleteWords(
        'u1',
        [first.id],
        delay: const Duration(milliseconds: 40),
      );
      await Future<void>.delayed(const Duration(milliseconds: 100));

      expect(await service.fetchActiveWords('u1'), isEmpty);

      // Re-adding the exact same term mints a brand-new UUID docId
      final second = await service.addWord(
        'u1',
        term: 'airport',
        meaningTh: 'สนามบิน',
        categoryId: 'travel',
      );
      expect(second.id, isNot(equals(first.id)));

      final active = await service.fetchActiveWords('u1');
      expect(active.length, 1);
      expect(active.first.id, second.id);

      // Old document remains tombstoned
      final oldSnap = await db
          .collection('users')
          .doc('u1')
          .collection('words')
          .doc(first.id)
          .get();
      expect(oldSnap.data()!['deletedAt'], isNotNull);
    });

    test('deleteCategory chunks >500 word soft-deletes cleanly', () async {
      final db = FakeFirebaseFirestore();
      final service = FirestoreService(firestore: db);
      addTearDown(service.dispose);

      final catId = await service.upsertCategory(
        'u1',
        name: 'BulkCat',
        iconKey: 'folder',
        colorHex: '#4F46E5',
      );
      for (var start = 0; start < 520; start += 400) {
        final batch = db.batch();
        final end = start + 400 < 520 ? start + 400 : 520;
        for (var i = start; i < end; i++) {
          final ref =
              db.collection('users').doc('u1').collection('words').doc('w$i');
          batch.set(ref, {
            'term': 'word$i',
            'meaningTh': 'คำ$i',
            'categoryId': catId,
            'fsrsCard': <String, dynamic>{},
            'memoryLevel': 1,
            'deletedAt': null,
          });
        }
        await batch.commit();
      }

      await service.deleteCategory('u1', catId);

      final cats = await service.watchCategories('u1').first;
      final activeWords = await service.watchWords('u1').first;
      expect(cats, isEmpty);
      expect(activeWords, isEmpty);

      final rawSnap = await db
          .collection('users')
          .doc('u1')
          .collection('words')
          .doc('w519')
          .get();
      expect(rawSnap.data()!['deletedAt'], isNotNull);
    });
  });
}
