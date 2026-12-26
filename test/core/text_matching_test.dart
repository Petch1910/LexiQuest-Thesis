import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/core/utils/text_matching.dart';

void main() {
  group('evaluateWordMatch (Word-Level STT)', () {
    test('exact match ignores case, spaces, and punctuation', () {
      final res = evaluateWordMatch('airport', '  Airport! ');
      expect(res.verdict, SpeakMatchVerdict.exact);
      expect(res.distance, 0);
    });

    test('close match uses <=1 for <=5 chars and <=2 for >=6 chars', () {
      expect(evaluateWordMatch('rice', 'rise').verdict, SpeakMatchVerdict.close);
      expect(evaluateWordMatch('rice', 'racks').verdict, SpeakMatchVerdict.retry);
      expect(
        evaluateWordMatch('airport', 'aiport').verdict,
        SpeakMatchVerdict.close,
      );
      expect(
        evaluateWordMatch('airport', 'erport').verdict,
        SpeakMatchVerdict.close,
      );
    });

    test('alternates hit returns close verdict', () {
      final res = evaluateWordMatch(
        'dessert',
        'deserted',
        const ['desert', 'dessert'],
      );
      expect(res.verdict, SpeakMatchVerdict.close);
    });
  });

  group('alignCharacterDiff (LCS/Levenshtein Alignment)', () {
    test('dropped letter flags only missing char, not trailing letters', () {
      final tokens = alignCharacterDiff('airport', 'aiport');
      expect(tokens.where((t) => t.op == DiffOp.match).length, 6);
      final missing = tokens.where((t) => t.op == DiffOp.missing).toList();
      expect(missing.length, 1);
      expect(missing.first.char, 'r');
    });

    test('single substitution flags only that char as wrong', () {
      final tokens = alignCharacterDiff('airport', 'airpart');
      expect(tokens.where((t) => t.op == DiffOp.match).length, 6);
      final wrong = tokens.where((t) => t.op == DiffOp.wrong).toList();
      expect(wrong.length, 1);
      expect(wrong.first.char, 'a');
      expect(wrong.first.expected, 'o');
    });

    test('extra letter flags only extra char', () {
      final tokens = alignCharacterDiff('airport', 'airrport');
      expect(tokens.where((t) => t.op == DiffOp.match).length, 7);
      expect(tokens.where((t) => t.op == DiffOp.extra).length, 1);
    });
  });
}
