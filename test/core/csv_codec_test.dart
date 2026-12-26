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

    test('neutralizes CSV formula injection triggers in export', () {
      expect(CsvVocabCodec.sanitizeCsvCell('=CMD()'), "'=CMD()");
      expect(CsvVocabCodec.sanitizeCsvCell('+1+1'), "'+1+1");
      expect(CsvVocabCodec.sanitizeCsvCell('-2+3'), "'-2+3");
      expect(CsvVocabCodec.sanitizeCsvCell('@SUM(A1)'), "'@SUM(A1)");
      expect(CsvVocabCodec.sanitizeCsvCell('  =1+1'), "'  =1+1");
      expect(CsvVocabCodec.sanitizeCsvCell('airport'), 'airport');
      expect(CsvVocabCodec.sanitizeCsvCell('สนามบิน'), 'สนามบิน');

      const profile = UserProfile(
        uid: 'u2',
        displayName: '=HYPERLINK("https://evil.example")',
        email: 'u2@test.com',
        age: 22,
      );
      final out = CsvVocabCodec.exportPersonalSummaryCsv(
        profile: profile,
        words: const [
          VocabCard(
            id: 'w1',
            term: '+danger',
            meaningTh: '@note',
            categoryId: 'c1',
            fsrsCard: {},
            memoryLevel: 1,
          ),
        ],
        logs: const [],
      );
      expect(out, contains("'=HYPERLINK"));
      expect(out, contains("'+danger"));
      expect(out, contains("'@note"));
    });

    test('rejects import payloads exceeding 2 MB limit', () {
      final oversized = Uint8List(CsvVocabCodec.maxImportBytes + 1);
      expect(
        () => CsvVocabCodec.parseBytes(oversized, isJson: false),
        throwsA(isA<FormatException>()),
      );
      expect(
        () => CsvVocabCodec.parseBytes(oversized, isJson: true),
        throwsA(isA<FormatException>()),
      );
    });

    test('rejects CSV and JSON exceeding 1,000 word rows', () {
      final csvLines = StringBuffer('term,meaningTh\n');
      for (var i = 0; i < CsvVocabCodec.maxImportRows + 1; i++) {
        csvLines.writeln('word$i,คำ$i');
      }
      expect(
        () => CsvVocabCodec.parseBytes(
          Uint8List.fromList(utf8.encode(csvLines.toString())),
          isJson: false,
        ),
        throwsA(isA<FormatException>()),
      );

      final jsonItems = List.generate(
        CsvVocabCodec.maxImportRows + 1,
        (i) => {'term': 'word$i', 'meaningTh': 'คำ$i'},
      );
      expect(
        () => CsvVocabCodec.parseBytes(
          Uint8List.fromList(utf8.encode(jsonEncode(jsonItems))),
          isJson: true,
        ),
        throwsA(isA<FormatException>()),
      );
    });
  });
}
