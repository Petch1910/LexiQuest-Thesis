import 'dart:convert';
import 'dart:typed_data';
import 'package:csv/csv.dart';
import 'package:vocab_learning_app/data/models.dart';

class ImportedVocabDraft {
  const ImportedVocabDraft({
    required this.term,
    required this.meaningTh,
    this.ipa = '',
    this.pos = 'noun',
    this.exampleEn = '',
    this.exampleTh = '',
  });

  final String term;
  final String meaningTh;
  final String ipa;
  final String pos;
  final String exampleEn;
  final String exampleTh;
}

class VocabImportResult {
  const VocabImportResult({
    required this.items,
    required this.skippedDuplicates,
    required this.rowErrors,
  });

  final List<ImportedVocabDraft> items;
  final int skippedDuplicates;
  final List<String> rowErrors;
}

class CsvVocabCodec {
  static const int maxImportBytes = 2 * 1024 * 1024; // 2 MB hard cap
  static const int maxImportRows = 1000;

  static VocabImportResult parseBytes(
    Uint8List bytes, {
    required bool isJson,
    Set<String> existingTerms = const {},
  }) {
    if (bytes.length > maxImportBytes) {
      throw const FormatException(
        'ไฟล์มีขนาดใหญ่เกินกำหนด (รองรับสูงสุด 2 MB)',
      );
    }
    final String raw;
    try {
      raw = utf8.decode(bytes, allowMalformed: false);
    } on FormatException {
      throw const FormatException(
        'ไฟล์ไม่ใช่รหัส UTF-8 ที่ถูกต้อง กรุณาบันทึกไฟล์เป็น UTF-8 แล้วลองใหม่',
      );
    }

    final text = raw.startsWith('\uFEFF') ? raw.substring(1) : raw;
    if (text.trim().isEmpty) {
      throw const FormatException('ไฟล์ว่างเปล่า ไม่พบข้อมูลคำศัพท์');
    }

    final seen = existingTerms.map((e) => e.trim().toLowerCase()).toSet();
    final items = <ImportedVocabDraft>[];
    final errors = <String>[];
    var skipped = 0;

    if (isJson) {
      final dynamic decoded;
      try {
        decoded = jsonDecode(text);
      } on FormatException {
        throw const FormatException('รูปแบบ JSON ไม่ถูกต้อง');
      }
      final list = decoded is List
          ? decoded
          : (decoded is Map && decoded['words'] is List)
              ? decoded['words'] as List
              : null;
      if (list == null) {
        throw const FormatException('JSON ต้องเป็นรายการคำศัพท์ ([...])');
      }
      if (list.length > maxImportRows) {
        throw const FormatException(
          'จำนวนรายการคำศัพท์เกินกำหนด (นำเข้าได้สูงสุด 1,000 คำต่อครั้ง)',
        );
      }
      for (var i = 0; i < list.length; i++) {
        final row = list[i];
        if (row is! Map) {
          errors.add('รายการที่ ${i + 1}: รูปแบบไม่ใช่ Object');
          continue;
        }
        final term = (row['term'] ?? row['word'] ?? '').toString().trim();
        final meaning =
            (row['meaningTh'] ?? row['meaning'] ?? '').toString().trim();
        if (term.isEmpty || meaning.isEmpty) {
          errors.add('รายการที่ ${i + 1}: ต้องมีทั้ง term และ meaningTh');
          continue;
        }
        final key = term.toLowerCase();
        if (!seen.add(key)) {
          skipped++;
          continue;
        }
        items.add(ImportedVocabDraft(
          term: term,
          meaningTh: meaning,
          ipa: (row['ipa'] ?? '').toString().trim(),
          pos: _cleanPos((row['pos'] ?? 'noun').toString()),
          exampleEn: (row['exampleEn'] ?? '').toString().trim(),
          exampleTh: (row['exampleTh'] ?? '').toString().trim(),
        ));
      }
      return VocabImportResult(
        items: items,
        skippedDuplicates: skipped,
        rowErrors: errors,
      );
    }

    final rows = csv.decode(text);
    var dataRowCount = 0;
    for (var i = 0; i < rows.length; i++) {
      final row = rows[i];
      if (row.isEmpty) continue;
      final c0 = row[0].toString().trim();
      final c1 = row.length > 1 ? row[1].toString().trim() : '';

      // Skip header row
      if (i == 0 &&
          const {'term', 'word', 'english', 'คำศัพท์'}.contains(c0.toLowerCase())) {
        continue;
      }

      dataRowCount++;
      if (dataRowCount > maxImportRows) {
        throw const FormatException(
          'จำนวนแถวคำศัพท์เกินกำหนด (นำเข้าได้สูงสุด 1,000 คำต่อครั้ง)',
        );
      }

      if (c0.isEmpty || c1.isEmpty) {
        errors.add('แถวที่ ${i + 1}: ขาดคำศัพท์หรือความหมายภาษาไทย');
        continue;
      }

      final key = c0.toLowerCase();
      if (!seen.add(key)) {
        skipped++;
        continue;
      }

      items.add(ImportedVocabDraft(
        term: c0,
        meaningTh: c1,
        ipa: row.length > 2 ? row[2].toString().trim() : '',
        pos: row.length > 3 ? _cleanPos(row[3].toString()) : 'noun',
        exampleEn: row.length > 4 ? row[4].toString().trim() : '',
        exampleTh: row.length > 5 ? row[5].toString().trim() : '',
      ));
    }

    return VocabImportResult(
      items: items,
      skippedDuplicates: skipped,
      rowErrors: errors,
    );
  }

  static String _cleanPos(String raw) {
    final v = raw.trim().toLowerCase();
    return const {'noun', 'verb', 'adj', 'adv', 'prep'}.contains(v) ? v : 'noun';
  }

  static bool _isFormulaTrigger(String ch) =>
      ch == '=' || ch == '+' || ch == '-' || ch == '@' || ch == '\t' || ch == '\r';

  /// Neutralizes spreadsheet formula injection (OWASP CSV Injection).
  static String sanitizeCsvCell(String value) {
    if (value.isEmpty) return value;
    final trimmedLeft = value.trimLeft();
    if (_isFormulaTrigger(value[0]) ||
        (trimmedLeft.isNotEmpty && _isFormulaTrigger(trimmedLeft[0]))) {
      return "'$value";
    }
    return value;
  }

  /// Generates a UTF-8 (with BOM for Thai Excel compatibility) personal CSV export.
  static String exportPersonalSummaryCsv({
    required UserProfile profile,
    required List<VocabCard> words,
    required List<ReviewLogEntry> logs,
  }) {
    final totalLogs = logs.length;
    final correctLogs = logs.where((l) => l.isCorrect).length;
    final accuracyPct =
        totalLogs == 0 ? 0 : ((correctLogs / totalLogs) * 100).round();

    final rows = <List<dynamic>>[
      ['LexiQuest Personal Summary'],
      ['Display Name', sanitizeCsvCell(profile.displayName)],
      ['Level', profile.level, 'XP', profile.xp, 'Streak Days', profile.streakDays],
      [
        'Cumulative Research Score',
        profile.cumulativeScore,
        'Spendable Points',
        profile.spendablePoints,
      ],
      ['Total Reviews', totalLogs, 'Accuracy %', accuracyPct],
      [],
      ['term', 'meaningTh', 'ipa', 'pos', 'memoryLevel', 'wrongCount', 'isPinned'],
      ...words.where((w) => !w.isDeleted).map((w) => [
            sanitizeCsvCell(w.term),
            sanitizeCsvCell(w.meaningTh),
            sanitizeCsvCell(w.ipa),
            sanitizeCsvCell(w.pos),
            w.memoryLevel,
            w.wrongCount,
            w.isPinned ? 'true' : 'false',
          ]),
    ];

    return '\uFEFF${csv.encode(rows)}';
  }
}
