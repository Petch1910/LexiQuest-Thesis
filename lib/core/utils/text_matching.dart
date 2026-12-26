import 'dart:math' as math;

enum SpeakMatchVerdict { exact, close, retry }

class SpeakMatchResult {
  const SpeakMatchResult({
    required this.verdict,
    required this.distance,
    required this.matchedText,
  });

  final SpeakMatchVerdict verdict;
  final int distance;
  final String matchedText;
}

String _normalizeWord(String raw) => raw
    .trim()
    .toLowerCase()
    .replaceAll(RegExp(r"[^a-z0-9\s'-]"), '')
    .replaceAll(RegExp(r'\s+'), ' ');

int levenshtein(String a, String b) {
  if (a == b) return 0;
  if (a.isEmpty) return b.length;
  if (b.isEmpty) return a.length;

  var prev = List<int>.generate(b.length + 1, (j) => j);
  var curr = List<int>.filled(b.length + 1, 0);

  for (var i = 1; i <= a.length; i++) {
    curr[0] = i;
    for (var j = 1; j <= b.length; j++) {
      final cost = a.codeUnitAt(i - 1) == b.codeUnitAt(j - 1) ? 0 : 1;
      curr[j] = math.min(
        math.min(prev[j] + 1, curr[j - 1] + 1),
        prev[j - 1] + cost,
      );
    }
    final tmp = prev;
    prev = curr;
    curr = tmp;
  }
  return prev[b.length];
}

SpeakMatchResult evaluateWordMatch(
  String target,
  String recognized, [
  List<String> alternates = const [],
]) {
  final cleanTarget = _normalizeWord(target);
  final cleanRec = _normalizeWord(recognized);
  if (cleanTarget.isEmpty || cleanRec.isEmpty) {
    return SpeakMatchResult(
      verdict: SpeakMatchVerdict.retry,
      distance: cleanTarget.length,
      matchedText: cleanRec,
    );
  }

  final directDist = levenshtein(cleanTarget, cleanRec);
  if (directDist == 0) {
    return SpeakMatchResult(
      verdict: SpeakMatchVerdict.exact,
      distance: 0,
      matchedText: cleanRec,
    );
  }

  final maxClose = cleanTarget.length <= 5 ? 1 : 2;
  if (directDist <= maxClose) {
    return SpeakMatchResult(
      verdict: SpeakMatchVerdict.close,
      distance: directDist,
      matchedText: cleanRec,
    );
  }

  // Check alternates returned by STT engine
  var bestDist = directDist;
  var bestText = cleanRec;
  for (final alt in alternates) {
    final cleanAlt = _normalizeWord(alt);
    if (cleanAlt.isEmpty) continue;
    final d = levenshtein(cleanTarget, cleanAlt);
    if (d < bestDist) {
      bestDist = d;
      bestText = cleanAlt;
    }
    if (d == 0 || d <= maxClose) {
      return SpeakMatchResult(
        verdict: SpeakMatchVerdict.close,
        distance: d,
        matchedText: cleanAlt,
      );
    }
  }

  return SpeakMatchResult(
    verdict: SpeakMatchVerdict.retry,
    distance: bestDist,
    matchedText: bestText,
  );
}

enum DiffOp { match, missing, extra, wrong }

class CharDiffToken {
  const CharDiffToken({
    required this.char,
    required this.op,
    this.expected,
  });

  final String char;
  final DiffOp op;
  final String? expected;
}

/// Alignment-based character diff (weighted Levenshtein/LCS) so one dropped
/// or inserted character does not cascade red errors across the rest of the word.
List<CharDiffToken> alignCharacterDiff(String target, String typed) {
  final a = target.trim().toLowerCase();
  final b = typed.trim().toLowerCase();
  final m = a.length;
  final n = b.length;

  // Cost: match = 0, insert/delete = 2, substitute = 3 (prefers keeping aligned matches)
  final dp = List.generate(m + 1, (_) => List<int>.filled(n + 1, 0));
  for (var i = 0; i <= m; i++) {
    dp[i][0] = i * 2;
  }
  for (var j = 0; j <= n; j++) {
    dp[0][j] = j * 2;
  }

  for (var i = 1; i <= m; i++) {
    for (var j = 1; j <= n; j++) {
      final diagCost = a[i - 1] == b[j - 1] ? 0 : 3;
      final sub = dp[i - 1][j - 1] + diagCost;
      final del = dp[i - 1][j] + 2;
      final ins = dp[i][j - 1] + 2;
      dp[i][j] = math.min(sub, math.min(del, ins));
    }
  }

  final result = <CharDiffToken>[];
  var i = m;
  var j = n;
  while (i > 0 || j > 0) {
    if (i > 0 && j > 0 && a[i - 1] == b[j - 1] && dp[i][j] == dp[i - 1][j - 1]) {
      result.add(CharDiffToken(char: b[j - 1], op: DiffOp.match));
      i--;
      j--;
    } else if (i > 0 && dp[i][j] == dp[i - 1][j] + 2) {
      result.add(CharDiffToken(
        char: a[i - 1],
        expected: a[i - 1],
        op: DiffOp.missing,
      ));
      i--;
    } else if (j > 0 && dp[i][j] == dp[i][j - 1] + 2) {
      result.add(CharDiffToken(char: b[j - 1], op: DiffOp.extra));
      j--;
    } else {
      result.add(CharDiffToken(
        char: b[j - 1],
        expected: a[i - 1],
        op: DiffOp.wrong,
      ));
      i--;
      j--;
    }
  }

  return result.reversed.toList();
}
