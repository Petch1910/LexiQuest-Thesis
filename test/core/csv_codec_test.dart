import 'dart:convert';
import 'dart:typed_data';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/core/utils/csv_vocab_codec.dart';
import 'package:vocab_learning_app/data/models.dart';

void main() {
  group('CsvVocabCodec', () {
    test('rejects invalid non-UTF-8 bytes with clear error', () {
      final invalidUtf8 = Uint8List.fromList([0xFF, 0xFE, 0x80, 0x81]);
      expect(
        () => CsvVocabCodec.parseBytes(invalidUtf8, isJson: false),
        throwsA(isA<FormatException>()),
      );
    });

    test('parses CSV with header, dedupes existing & intra-file, reports broken rows', () {
      const content = 'term,meaningTh,ipa,pos\n'
          'Airport,สนามบิน,/ˈeə.pɔːt/,noun\n'
          'airport,สนามบินซ้ำ,,noun\n'
          'Ticket,ตั๋วโดยสาร,,noun\n'
          'broken_only_term,\n';
      final bytes = Uint8List.fromList(utf8.encode(content));
      final res = CsvVocabCodec.parseBytes(
        bytes,
        isJson: false,
        existingTerms: const {'ticket'},
      );

      expect(res.items.length, 1);
      expect(res.items.first.term, 'Airport');
      expect(res.items.first.meaningTh, 'สนามบิน');
      expect(res.skippedDuplicates, 2);
      expect(res.rowErrors.length, 1);
    });

    test('parses JSON array and exports personal summary CSV with BOM', () {
      const jsonStr = '[{"term":"coffee","meaningTh":"กาแฟ","pos":"noun"}]';
      final parsed = CsvVocabCodec.parseBytes(
        Uint8List.fromList(utf8.encode(jsonStr)),
        isJson: true,
      );
      expect(parsed.items.length, 1);
      expect(parsed.items.first.term, 'coffee');

      const profile = UserProfile(
        uid: 'u1',
        displayName: 'Phet',
        email: 'p@test.com',
        age: 21,
        cumulativeScore: 500,
        spendablePoints: 350,
      );
      final out = CsvVocabCodec.exportPersonalSummaryCsv(
        profile: profile,
        words: const [
          VocabCard(
            id: 'w1',
            term: 'coffee',
            meaningTh: 'กาแฟ',
            categoryId: 'food',
            fsrsCard: {},
            memoryLevel: 3,
          ),
        ],
        logs: const [],
      );
      expect(out.startsWith('\uFEFF'), isTrue);
      expect(out, contains('coffee'));
      expect(out, contains('500'));
    });
  });
}
