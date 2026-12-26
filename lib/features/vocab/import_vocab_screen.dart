import 'dart:convert';
import 'package:file_picker/file_picker.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:http/http.dart' as http;
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/utils/csv_vocab_codec.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';

/// Screen 10: 4-Way Vocabulary Import (Manual / CSV-JSON UTF-8 / API 1-50 / A1 Packs)
class ImportVocabScreen extends StatefulWidget {
  const ImportVocabScreen({
    super.key,
    required this.uid,
    this.initialCategoryId,
  });

  final String uid;
  final String? initialCategoryId;

  @override
  State<ImportVocabScreen> createState() => _ImportVocabScreenState();
}

class _ImportVocabScreenState extends State<ImportVocabScreen>
    with SingleTickerProviderStateMixin {
  late final TabController _tabs;
  String? _selectedCategoryId;

  // Tab 0: Manual
  final _termCtrl = TextEditingController();
  final _meaningCtrl = TextEditingController();
  final _ipaCtrl = TextEditingController();
  final _exEnCtrl = TextEditingController();
  final _exThCtrl = TextEditingController();
  String _pos = 'noun';

  // Tab 1: CSV/JSON
  VocabImportResult? _filePreview;
  String? _fileError;

  // Tab 2: Dictionary API (1-50 words)
  final _apiWordsCtrl = TextEditingController();
  List<ImportedVocabDraft> _apiDrafts = const [];
  String? _apiStatus;

  // Tab 3: Starter Packs
  List<StarterPack> _packs = const [];
  bool _busy = false;
  bool _apiCancelled = false;
  late Stream<List<CategoryItem>> _catStream;

  @override
  void initState() {
    super.initState();
    _tabs = TabController(length: 4, vsync: this);
    _tabs.addListener(() {
      if (mounted) setState(() {});
    });
    _selectedCategoryId = widget.initialCategoryId;
    _catStream = context.read<FirestoreService>().watchCategories(widget.uid);
    _loadPacks();
  }

  Future<void> _loadPacks() async {
    final packs = await context.read<FirestoreService>().loadStarterPacks();
    if (mounted) setState(() => _packs = packs);
  }

  @override
  void dispose() {
    _tabs.dispose();
    _termCtrl.dispose();
    _meaningCtrl.dispose();
    _ipaCtrl.dispose();
    _exEnCtrl.dispose();
    _exThCtrl.dispose();
    _apiWordsCtrl.dispose();
    super.dispose();
  }

  Future<String> _ensureCategoryId(List<CategoryItem> cats) async {
    if (_selectedCategoryId != null &&
        cats.any((c) => c.id == _selectedCategoryId)) {
      return _selectedCategoryId!;
    }
    if (cats.isNotEmpty) return cats.first.id;
    return context.read<FirestoreService>().upsertCategory(
          widget.uid,
          name: 'ทั่วไป',
          iconKey: 'folder',
          colorHex: '#4F46E5',
        );
  }

  Future<void> _saveManual(List<CategoryItem> cats) async {
    if (_termCtrl.text.trim().isEmpty || _meaningCtrl.text.trim().isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('กรุณากรอกคำศัพท์และความหมายภาษาไทย')),
      );
      return;
    }
    setState(() => _busy = true);
    try {
      final fs = context.read<FirestoreService>();
      final existing = await fs.fetchActiveWords(widget.uid);
      final termKey = _termCtrl.text.trim().toLowerCase();
      if (existing.any((w) => w.term.trim().toLowerCase() == termKey)) {
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text('คำว่า "${_termCtrl.text.trim()}" มีอยู่ในคลังแล้ว')),
          );
        }
        return;
      }
      final catId = await _ensureCategoryId(cats);
      await fs.addWord(
            widget.uid,
            term: _termCtrl.text,
            meaningTh: _meaningCtrl.text,
            ipa: _ipaCtrl.text,
            pos: _pos,
            exampleEn: _exEnCtrl.text,
            exampleTh: _exThCtrl.text,
            categoryId: catId,
          );
      _termCtrl.clear();
      _meaningCtrl.clear();
      _ipaCtrl.clear();
      _exEnCtrl.clear();
      _exThCtrl.clear();
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('เพิ่มคำศัพท์เรียบร้อยแล้ว')),
        );
      }
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Future<void> _pickFile() async {
    setState(() {
      _fileError = null;
      _filePreview = null;
    });
    final fs = context.read<FirestoreService>();
    final file = await FilePicker.pickFile(
      type: FileType.custom,
      allowedExtensions: const ['csv', 'json'],
    );
    if (file == null) return;
    final fileLen = file.lengthSync() ?? await file.length();
    if (fileLen != null && fileLen > CsvVocabCodec.maxImportBytes) {
      if (mounted) {
        setState(() {
          _fileError = 'ไฟล์มีขนาดใหญ่เกินกำหนด (รองรับสูงสุด 2 MB)';
        });
      }
      return;
    }

    final bytes = await file.readAsBytes();

    try {
      final existing = await fs.fetchActiveWords(widget.uid);
      final parsed = CsvVocabCodec.parseBytes(
        bytes,
        isJson: (file.extension ?? '').toLowerCase() == 'json',
        existingTerms: existing.map((e) => e.term).toSet(),
      );
      if (mounted) setState(() => _filePreview = parsed);
    } on FormatException catch (e) {
      if (mounted) setState(() => _fileError = e.message);
    } catch (e) {
      if (mounted) setState(() => _fileError = 'อ่านไฟล์ไม่สำเร็จ: $e');
    }
  }

  Future<void> _commitFilePreview(List<CategoryItem> cats) async {
    final preview = _filePreview;
    if (preview == null || preview.items.isEmpty) return;
    setState(() => _busy = true);
    try {
      final fs = context.read<FirestoreService>();
      final catId = await _ensureCategoryId(cats);
      final count = await fs.addWordsBatch(widget.uid, preview.items, catId);
      if (mounted) {
        setState(() => _filePreview = null);
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('นำเข้าสำเร็จ $count คำ')),
        );
      }
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Future<void> _fetchFromDictionaryApi() async {
    final raw = _apiWordsCtrl.text
        .split(RegExp(r'[\n,]+'))
        .map((e) => e.trim())
        .where((e) => e.isNotEmpty)
        .toSet()
        .take(50)
        .toList();
    if (raw.isEmpty) {
      setState(() => _apiStatus = 'กรุณาพิมพ์คำศัพท์อังกฤษ 1–50 คำ');
      return;
    }

    setState(() {
      _busy = true;
      _apiCancelled = false;
      _apiStatus = 'กำลังดึงข้อมูล 0/${raw.length} คำ...';
      _apiDrafts = const [];
    });

    final fetched = <ImportedVocabDraft>[];
    var failed = 0;
    for (var i = 0; i < raw.length; i += 5) {
      if (!mounted || _apiCancelled) break;
      final chunk = raw.sublist(i, i + 5 < raw.length ? i + 5 : raw.length);
      final results = await Future.wait(
        chunk.map((w) async {
          try {
            final resp = await http
                .get(Uri.parse(
                    'https://api.dictionaryapi.dev/api/v2/entries/en/${Uri.encodeComponent(w)}'))
                .timeout(const Duration(seconds: 6));
            if (resp.statusCode == 200) {
              final arr = jsonDecode(resp.body) as List;
              final first = arr.first as Map<String, dynamic>;
              final phonetic = (first['phonetic'] as String?) ?? '';
              final meanings = (first['meanings'] as List?) ?? const [];
              String pos = 'noun';
              String def = w;
              String example = '';
              if (meanings.isNotEmpty) {
                final m0 = meanings.first as Map<String, dynamic>;
                pos = (m0['partOfSpeech'] as String?) ?? 'noun';
                final defs = (m0['definitions'] as List?) ?? const [];
                if (defs.isNotEmpty) {
                  final d0 = defs.first as Map<String, dynamic>;
                  def = (d0['definition'] as String?) ?? w;
                  example = (d0['example'] as String?) ?? '';
                }
              }
              return ImportedVocabDraft(
                term: w,
                meaningTh: def,
                ipa: phonetic,
                pos: pos,
                exampleEn: example,
              );
            }
          } catch (_) {}
          return null;
        }),
      );
      if (!mounted) return;
      for (final item in results) {
        if (item != null) {
          fetched.add(item);
        } else {
          failed++;
        }
      }
      setState(() {
        _apiStatus = 'กำลังดึงข้อมูล ${fetched.length + failed}/${raw.length} คำ...';
      });
    }

    if (mounted) {
      setState(() {
        _busy = false;
        _apiDrafts = fetched;
        _apiStatus = _apiCancelled
            ? 'ยกเลิกแล้ว · ดึงได้ ${fetched.length} คำ (ไม่พบ $failed คำ)'
            : 'ดึงข้อมูลสำเร็จ ${fetched.length} คำ (ไม่พบ $failed คำ)';
      });
    }
  }

  Future<void> _commitApiDrafts(List<CategoryItem> cats) async {
    if (_apiDrafts.isEmpty) return;
    setState(() => _busy = true);
    try {
      final fs = context.read<FirestoreService>();
      final existing = await fs.fetchActiveWords(widget.uid);
      final existingKeys =
          existing.map((w) => w.term.trim().toLowerCase()).toSet();
      final uniqueDrafts = _apiDrafts
          .where((d) => existingKeys.add(d.term.trim().toLowerCase()))
          .toList();
      final skipped = _apiDrafts.length - uniqueDrafts.length;
      final catId = await _ensureCategoryId(cats);
      final count = await fs.addWordsBatch(widget.uid, uniqueDrafts, catId);
      if (mounted) {
        setState(() {
          _apiDrafts = const [];
          _apiWordsCtrl.clear();
          _apiStatus = skipped > 0
              ? 'นำเข้า $count คำเข้าคลังแล้ว (ข้ามคำซ้ำ $skipped คำ)'
              : 'นำเข้า $count คำเข้าคลังแล้ว';
        });
      }
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final isOnline = context.watch<SyncController>().isOnline;

    return StreamBuilder<List<CategoryItem>>(
      stream: _catStream,
      builder: (_, snap) {
        final cats = snap.data ?? const <CategoryItem>[];
        final currentCat = cats.any((e) => e.id == _selectedCategoryId)
            ? _selectedCategoryId
            : (cats.isNotEmpty ? cats.first.id : null);

        return Scaffold(
          appBar: AppBar(
            title: const Text('เพิ่มคำศัพท์ (4 วิธี)'),
            bottom: TabBar(
              controller: _tabs,
              isScrollable: false,
              labelPadding: const EdgeInsets.symmetric(horizontal: 4),
              tabs: const [
                Tab(text: 'พิมพ์เอง'),
                Tab(text: 'CSV/JSON'),
                Tab(text: 'ดึง API'),
                Tab(text: 'ชุด A1'),
              ],
            ),
          ),
          body: Column(
            children: [
              if (cats.isNotEmpty && _tabs.index != 3)
                Padding(
                  padding: const EdgeInsets.fromLTRB(16, 16, 16, 4),
                  child: DropdownButtonFormField<String>(
                    initialValue: currentCat,
                    decoration: const InputDecoration(
                      labelText: 'บันทึกเข้าหมวดหมู่',
                    ),
                    items: cats
                        .map((e) => DropdownMenuItem(
                              value: e.id,
                              child: Text(e.name),
                            ))
                        .toList(),
                    onChanged: (v) => setState(() => _selectedCategoryId = v),
                  ),
                ),
              Expanded(
                child: TabBarView(
                  controller: _tabs,
                  children: [
                    // 1. Manual
                    ListView(
                      padding: const EdgeInsets.all(16),
                      children: [
                        TextField(
                          controller: _termCtrl,
                          decoration: const InputDecoration(
                            labelText: 'คำศัพท์ภาษาอังกฤษ *',
                          ),
                        ),
                        const SizedBox(height: 10),
                        TextField(
                          controller: _meaningCtrl,
                          decoration: const InputDecoration(
                            labelText: 'ความหมายภาษาไทย *',
                          ),
                        ),
                        const SizedBox(height: 10),
                        Row(
                          children: [
                            Expanded(
                              child: TextField(
                                controller: _ipaCtrl,
                                decoration: const InputDecoration(
                                  labelText: 'IPA (เช่น /ˈeə.pɔːt/)',
                                ),
                              ),
                            ),
                            const SizedBox(width: 10),
                            Expanded(
                              child: DropdownButtonFormField<String>(
                                initialValue: _pos,
                                decoration: const InputDecoration(
                                  labelText: 'ชนิดคำ (POS)',
                                ),
                                items: const ['noun', 'verb', 'adj', 'adv', 'prep']
                                    .map((p) => DropdownMenuItem(
                                          value: p,
                                          child: Text(p),
                                        ))
                                    .toList(),
                                onChanged: (v) =>
                                    setState(() => _pos = v ?? 'noun'),
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 10),
                        TextField(
                          controller: _exEnCtrl,
                          decoration: const InputDecoration(
                            labelText: 'ประโยคตัวอย่าง (EN)',
                          ),
                        ),
                        const SizedBox(height: 10),
                        TextField(
                          controller: _exThCtrl,
                          decoration: const InputDecoration(
                            labelText: 'คำแปลประโยค (TH)',
                          ),
                        ),
                        const SizedBox(height: 16),
                        FilledButton(
                          onPressed: _busy ? null : () => _saveManual(cats),
                          child: const Text('เพิ่มคำศัพท์เข้าคลัง'),
                        ),
                      ],
                    ),

                    // 2. CSV / JSON UTF-8
                    ListView(
                      padding: const EdgeInsets.all(16),
                      children: [
                        AppCard(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.stretch,
                            children: [
                              const Text(
                                'นำเข้าไฟล์ CSV หรือ JSON (รหัส UTF-8)',
                                style: TextStyle(fontWeight: FontWeight.w800),
                              ),
                              const SizedBox(height: 4),
                              Text(
                                'รองรับไฟล์รหัส UTF-8 (คอลัมน์: term, meaningTh, ipa, pos, exampleEn, exampleTh) พร้อมตรวจสอบและคัดกรองคำซ้ำอัตโนมัติ',
                                style: TextStyle(color: c.mutedInk, fontSize: 12),
                              ),
                              const SizedBox(height: 12),
                              OutlinedButton.icon(
                                onPressed: _busy ? null : _pickFile,
                                icon: const Icon(Icons.upload_file_rounded),
                                label: const Text('เลือกไฟล์ .csv หรือ .json'),
                              ),
                              const SizedBox(height: 8),
                              TextButton.icon(
                                onPressed: () async {
                                  const sample =
                                      'term,meaningTh,ipa,pos,exampleEn,exampleTh\n'
                                      'airport,สนามบิน,/ˈeə.pɔːt/,noun,We arrive at the airport early,พวกเรามาถึงสนามบินแต่เช้า\n'
                                      'ticket,ตั๋วโดยสาร,/ˈtɪk.ɪt/,noun,She buys a train ticket online,เธอซื้อตั๋วรถไฟทางออนไลน์';
                                  await Clipboard.setData(
                                      const ClipboardData(text: sample));
                                  if (!context.mounted) return;
                                  ScaffoldMessenger.of(context).showSnackBar(
                                    const SnackBar(
                                      content: Text(
                                          'คัดลอกตัวอย่างไฟล์ CSV (UTF-8) ลงคลิปบอร์ดแล้ว'),
                                    ),
                                  );
                                },
                                icon: const Icon(Icons.copy_rounded, size: 16),
                                label: const Text('คัดลอกตัวอย่างรูปแบบ CSV'),
                              ),
                            ],
                          ),
                        ),
                        if (_fileError != null) ...[
                          const SizedBox(height: 12),
                          AppCard(
                            color: c.errorBg,
                            child: Text(
                              _fileError!,
                              style: TextStyle(
                                color: c.error,
                                fontWeight: FontWeight.w700,
                              ),
                            ),
                          ),
                        ],
                        if (_filePreview != null) ...[
                          const SizedBox(height: 12),
                          AppCard(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.stretch,
                              children: [
                                Text(
                                  'พร้อมนำเข้า ${_filePreview!.items.length} คำ (ข้ามคำซ้ำ ${_filePreview!.skippedDuplicates} คำ · แถวเสีย ${_filePreview!.rowErrors.length})',
                                  style: const TextStyle(
                                    fontWeight: FontWeight.w800,
                                  ),
                                ),
                                if (_filePreview!.rowErrors.isNotEmpty) ...[
                                  const SizedBox(height: 6),
                                  Text(
                                    _filePreview!.rowErrors.take(3).join('\n'),
                                    style: TextStyle(
                                      color: c.warning,
                                      fontSize: 12,
                                    ),
                                  ),
                                ],
                                const SizedBox(height: 10),
                                ..._filePreview!.items.take(5).map((e) => Text(
                                      '• ${e.term} — ${e.meaningTh}',
                                      style: const TextStyle(fontSize: 13),
                                    )),
                                const SizedBox(height: 12),
                                FilledButton(
                                  onPressed: _busy || _filePreview!.items.isEmpty
                                      ? null
                                      : () => _commitFilePreview(cats),
                                  child: Text(
                                    'ยืนยันนำเข้า ${_filePreview!.items.length} คำ',
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ],
                      ],
                    ),

                    // 3. Dictionary API (1-50 words, disabled offline)
                    ListView(
                      padding: const EdgeInsets.all(16),
                      children: [
                        if (!isOnline)
                          AppCard(
                            color: c.warningBg,
                            child: Text(
                              'ขณะนี้ไม่ได้เชื่อมต่ออินเทอร์เน็ต จึงไม่สามารถดึงข้อมูลจากพจนานุกรมออนไลน์ได้ชั่วคราว กรุณาใช้แท็บ "พิมพ์เอง" หรือ "ชุด A1" แทน',
                              style: TextStyle(
                                color: c.warning,
                                fontWeight: FontWeight.w700,
                              ),
                            ),
                          )
                        else ...[
                          TextField(
                            controller: _apiWordsCtrl,
                            maxLines: 4,
                            decoration: const InputDecoration(
                              labelText: 'พิมพ์คำศัพท์อังกฤษ 1–50 คำ (คั่นด้วยจุลภาคหรือขึ้นบรรทัดใหม่)',
                              hintText: 'journey, schedule, luggage',
                            ),
                          ),
                          const SizedBox(height: 10),
                          Row(
                            children: [
                              Expanded(
                                child: FilledButton.icon(
                                  onPressed:
                                      _busy ? null : _fetchFromDictionaryApi,
                                  icon:
                                      const Icon(Icons.cloud_download_outlined),
                                  label:
                                      const Text('ดึงข้อมูลจากพจนานุกรมออนไลน์'),
                                ),
                              ),
                              if (_busy) ...[
                                const SizedBox(width: 8),
                                OutlinedButton(
                                  onPressed: () =>
                                      setState(() => _apiCancelled = true),
                                  child: const Text('ยกเลิก'),
                                ),
                              ],
                            ],
                          ),
                          if (_apiStatus != null) ...[
                            const SizedBox(height: 10),
                            Text(_apiStatus!,
                                style: TextStyle(color: c.mutedInk)),
                          ],
                          if (_apiDrafts.isNotEmpty) ...[
                            const SizedBox(height: 12),
                            Text(
                              'ตรวจสอบและแก้ความหมายภาษาไทยก่อนบันทึก:',
                              style: TextStyle(
                                fontWeight: FontWeight.w700,
                                color: c.mutedInk,
                                fontSize: 12,
                              ),
                            ),
                            const SizedBox(height: 8),
                            ...List.generate(_apiDrafts.length, (i) {
                              final d = _apiDrafts[i];
                              return Padding(
                                padding: const EdgeInsets.only(bottom: 8),
                                child: TextFormField(
                                  key: ValueKey('api_draft_${d.term}_$i'),
                                  initialValue: d.meaningTh,
                                  decoration: InputDecoration(
                                    labelText: '${d.term} ${d.ipa} (${d.pos})',
                                    isDense: true,
                                  ),
                                  onChanged: (val) {
                                    _apiDrafts[i] = ImportedVocabDraft(
                                      term: d.term,
                                      meaningTh: val.trim().isEmpty
                                          ? d.meaningTh
                                          : val.trim(),
                                      ipa: d.ipa,
                                      pos: d.pos,
                                      exampleEn: d.exampleEn,
                                      exampleTh: d.exampleTh,
                                    );
                                  },
                                ),
                              );
                            }),
                            FilledButton(
                              onPressed:
                                  _busy ? null : () => _commitApiDrafts(cats),
                              child: Text(
                                'บันทึก ${_apiDrafts.length} คำเข้าคลัง',
                              ),
                            ),
                          ],
                        ],
                      ],
                    ),

                    // 4. Offline A1 Starter Packs
                    ListView(
                      padding: const EdgeInsets.all(16),
                      children: _packs
                          .map(
                            (p) => Padding(
                              padding: const EdgeInsets.only(bottom: 10),
                              child: AppCard(
                                child: Row(
                                  children: [
                                    Expanded(
                                      child: Column(
                                        crossAxisAlignment:
                                            CrossAxisAlignment.start,
                                        children: [
                                          Text(
                                            '${p.name} (${p.nameTh})',
                                            style: const TextStyle(
                                              fontWeight: FontWeight.w800,
                                            ),
                                          ),
                                          Text(
                                            '${p.words.length} คำ · ใช้งานออฟไลน์ พร้อมประโยคตัวอย่าง',
                                            style: TextStyle(
                                              color: c.mutedInk,
                                              fontSize: 12,
                                            ),
                                          ),
                                        ],
                                      ),
                                    ),
                                    FilledButton(
                                      onPressed: _busy
                                          ? null
                                          : () async {
                                              setState(() => _busy = true);
                                              try {
                                                final n = await context
                                                    .read<FirestoreService>()
                                                    .importStarterPacks(
                                                        widget.uid, [p.id]);
                                                if (context.mounted) {
                                                  ScaffoldMessenger.of(context)
                                                      .showSnackBar(
                                                    SnackBar(
                                                      content: Text(
                                                        'นำเข้าชุด ${p.name} เพิ่ม $n คำใหม่แล้ว',
                                                      ),
                                                    ),
                                                  );
                                                }
                                              } finally {
                                                if (mounted) {
                                                  setState(() => _busy = false);
                                                }
                                              }
                                            },
                                      child: const Text('โหลดชุดนี้'),
                                    ),
                                  ],
                                ),
                              ),
                            ),
                          )
                          .toList(),
                    ),
                  ],
                ),
              ),
            ],
          ),
        );
      },
    );
  }
}
