import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/features/practice/flashcard_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';
import 'package:vocab_learning_app/features/vocab/import_vocab_screen.dart';
import 'package:vocab_learning_app/features/vocab/word_detail_screen.dart';

enum _VocabFilter { all, pinned, due }

/// Screen 08: Top-Search Vocab List + 5-Dot Memory + 1-Tap TTS + Bulk "ฝึก N คำนี้" & 6s Undo Delete
class VocabListScreen extends StatefulWidget {
  const VocabListScreen({
    super.key,
    required this.uid,
    this.categoryId,
    required this.title,
  });

  final String uid;
  final String? categoryId;
  final String title;

  @override
  State<VocabListScreen> createState() => _VocabListScreenState();
}

class _VocabListScreenState extends State<VocabListScreen> {
  final _searchCtrl = TextEditingController();
  String _query = '';
  _VocabFilter _filter = _VocabFilter.all;
  bool _selectMode = false;
  final Set<String> _selectedIds = {};
  List<VocabCard> _latestWords = const [];
  late Stream<List<VocabCard>> _wordsStream;
  List<VocabCard>? _lastRawWords;
  Set<String>? _lastPendingDeleted;
  _VocabFilter? _lastFilter;
  String? _lastQuery;
  List<VocabCard> _cachedFiltered = const [];

  @override
  void initState() {
    super.initState();
    _wordsStream = context.read<FirestoreService>().watchWords(
          widget.uid,
          categoryId: widget.categoryId,
        );
  }

  @override
  void didUpdateWidget(covariant VocabListScreen oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.uid != widget.uid ||
        oldWidget.categoryId != widget.categoryId) {
      _wordsStream = context.read<FirestoreService>().watchWords(
            widget.uid,
            categoryId: widget.categoryId,
          );
    }
  }

  List<VocabCard> _filterWords(
    List<VocabCard> raw,
    Set<String> pendingDeleted,
  ) {
    if (identical(raw, _lastRawWords) &&
        identical(pendingDeleted, _lastPendingDeleted) &&
        _filter == _lastFilter &&
        _query == _lastQuery) {
      return _cachedFiltered;
    }
    final active = raw.where((w) => !pendingDeleted.contains(w.id)).toList();
    _latestWords = active;
    final filtered = active.where((w) {
      if (_filter == _VocabFilter.pinned && !w.isPinned) return false;
      if (_filter == _VocabFilter.due && !FsrsHelper.isWordDue(w)) return false;
      if (_query.isNotEmpty) {
        return w.term.toLowerCase().contains(_query) ||
            w.meaningTh.toLowerCase().contains(_query);
      }
      return true;
    }).toList();
    _lastRawWords = raw;
    _lastPendingDeleted = pendingDeleted;
    _lastFilter = _filter;
    _lastQuery = _query;
    _cachedFiltered = filtered;
    return filtered;
  }

  @override
  void dispose() {
    _searchCtrl.dispose();
    super.dispose();
  }

  Future<void> _practiceSelected() async {
    final selected =
        _latestWords.where((w) => _selectedIds.contains(w.id)).toList();
    if (selected.isEmpty) return;

    final fs = context.read<FirestoreService>();
    final profile = await fs.fetchProfile(widget.uid) ??
        UserProfile(
          uid: widget.uid,
          displayName: 'ผู้เรียน',
          email: '',
          age: 20,
        );
    if (!mounted) return;

    setState(() {
      _selectMode = false;
      _selectedIds.clear();
    });

    final coord = ReviewSessionCoordinator(
      uid: widget.uid,
      kind: SessionKind.practice,
      mode: PracticeMode.flashcard,
      words: selected,
      allPoolWords: _latestWords,
      profile: profile,
      firestoreService: fs,
    );
    Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => FlashcardScreen(coordinator: coord)),
    );
  }

  Future<void> _confirmBulkDelete() async {
    if (_selectedIds.isEmpty) return;
    final ids = _selectedIds.toList();
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text('ลบคำศัพท์ ${ids.length} คำ?'),
        content: const Text(
          'ระบบจะรอ 6 วินาทีก่อนลบข้อมูลอย่างถาวร คุณสามารถกด "เลิกทำ" เพื่อกู้คืนคำศัพท์และประวัติการจำกลับมาได้ทันที',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: const Text('ยกเลิก'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(true),
            child: const Text('ยืนยันลบ'),
          ),
        ],
      ),
    );
    if (ok != true || !mounted) return;

    final fs = context.read<FirestoreService>();
    final handle = fs.scheduleSoftDeleteWords(widget.uid, ids);
    setState(() {
      _selectedIds.clear();
      _selectMode = false;
    });

    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(
        SnackBar(
          duration: const Duration(seconds: 6),
          content: Text('ลบ ${ids.length} คำแล้ว (กู้คืนได้ภายใน 6 วินาที)'),
          action: SnackBarAction(
            label: 'เลิกทำ',
            onPressed: handle.undo,
          ),
        ),
      );
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final fs = context.read<FirestoreService>();
    final speech = Provider.of<SpeechService?>(context, listen: false);

    return Scaffold(
      appBar: AppBar(
        title: Text(
          _selectMode ? 'เลือกแล้ว ${_selectedIds.length} คำ' : widget.title,
        ),
        actions: [
          IconButton(
            tooltip: _selectMode ? 'ยกเลิกการเลือก' : 'เลือกหลายคำ',
            onPressed: () => setState(() {
              _selectMode = !_selectMode;
              if (!_selectMode) _selectedIds.clear();
            }),
            icon: Icon(
              _selectMode ? Icons.close : Icons.checklist_rounded,
            ),
          ),
          if (!_selectMode)
            IconButton(
              tooltip: 'เพิ่มคำศัพท์',
              onPressed: () => Navigator.of(context).push(
                MaterialPageRoute(
                  builder: (_) => ImportVocabScreen(
                    uid: widget.uid,
                    initialCategoryId: widget.categoryId,
                  ),
                ),
              ),
              icon: const Icon(Icons.add),
            ),
        ],
      ),
      body: Column(
        children: [
          // Top Search Bar — never collides with bottom Bulk Action Bar or keyboard
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 8, 16, 8),
            child: TextField(
              controller: _searchCtrl,
              onChanged: (v) => setState(() => _query = v.trim().toLowerCase()),
              decoration: InputDecoration(
                hintText: 'ค้นหาคำศัพท์ (อังกฤษ หรือ ไทย)...',
                prefixIcon: const Icon(Icons.search),
                suffixIcon: _query.isNotEmpty
                    ? IconButton(
                        tooltip: 'ล้างคำค้นหา',
                        onPressed: () {
                          _searchCtrl.clear();
                          setState(() => _query = '');
                        },
                        icon: const Icon(Icons.clear),
                      )
                    : null,
              ),
            ),
          ),
          // 1-tap filter chips (left-aligned to match search bar & cards)
          Align(
            alignment: Alignment.centerLeft,
            child: SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              padding: const EdgeInsets.symmetric(horizontal: 16),
              child: Row(
              children: [
                ChoiceChip(
                  label: const Text('ทั้งหมด'),
                  selected: _filter == _VocabFilter.all,
                  onSelected: (_) => setState(() => _filter = _VocabFilter.all),
                ),
                const SizedBox(width: 8),
                ChoiceChip(
                  avatar: Icon(
                    Icons.star_rounded,
                    size: 16,
                    color: _filter == _VocabFilter.pinned
                        ? c.onPrimary
                        : c.warning,
                  ),
                  label: const Text('ปักหมุด'),
                  selected: _filter == _VocabFilter.pinned,
                  onSelected: (_) =>
                      setState(() => _filter = _VocabFilter.pinned),
                ),
                const SizedBox(width: 8),
                ChoiceChip(
                  label: const Text('ถึงรอบทบทวน'),
                  selected: _filter == _VocabFilter.due,
                  onSelected: (_) => setState(() => _filter = _VocabFilter.due),
                ),
              ],
            ),
          ),
          ),
          const SizedBox(height: 6),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16),
            child: Row(
              children: [
                ...List.generate(
                  5,
                  (i) => Container(
                    width: 6,
                    height: 6,
                    margin: const EdgeInsets.only(right: 3),
                    decoration: BoxDecoration(
                      color: c.memoryColor(i + 1),
                      shape: BoxShape.circle,
                    ),
                  ),
                ),
                const SizedBox(width: 4),
                Expanded(
                  child: Text(
                    'จุด 1–5 ข้างคำศัพท์แสดงระดับความจำ FSRS',
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: TextStyle(fontSize: 10, color: c.mutedInk),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 6),
          Expanded(
            child: ValueListenableBuilder<Set<String>>(
              valueListenable: fs.pendingSoftDeleteIds,
              builder: (_, pendingDeleted, _) {
                return StreamBuilder<List<VocabCard>>(
                  stream: _wordsStream,
                  builder: (_, snap) {
                    final raw = snap.data ?? const <VocabCard>[];
                    final filtered = _filterWords(raw, pendingDeleted);

                    if (filtered.isEmpty) {
                      return Center(
                        child: Padding(
                          padding: const EdgeInsets.all(24),
                          child: Column(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Icon(Icons.search_off_rounded,
                                  size: 48, color: c.mutedInk),
                              const SizedBox(height: 10),
                              Text(
                                _query.isNotEmpty
                                    ? 'ไม่พบคำศัพท์ที่ตรงกับ "$_query"'
                                    : 'ยังไม่มีคำศัพท์ในตัวกรองนี้',
                                style: TextStyle(
                                  fontWeight: FontWeight.w700,
                                  color: c.ink,
                                ),
                              ),
                              if (_query.isNotEmpty) ...[
                                const SizedBox(height: 8),
                                TextButton(
                                  onPressed: () {
                                    _searchCtrl.clear();
                                    setState(() => _query = '');
                                  },
                                  child: const Text('ล้างคำค้นหา'),
                                ),
                              ],
                            ],
                          ),
                        ),
                      );
                    }

                    return ListView.separated(
                      padding: const EdgeInsets.fromLTRB(16, 4, 16, 20),
                      itemCount: filtered.length,
                      separatorBuilder: (_, _) => const SizedBox(height: 8),
                      itemBuilder: (_, i) {
                        final w = filtered[i];
                        final checked = _selectedIds.contains(w.id);
                        final memColor = c.memoryColor(w.memoryLevel);
                        return AppCard(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 14,
                            vertical: 10,
                          ),
                          onLongPress: () => setState(() {
                            _selectMode = true;
                            _selectedIds.add(w.id);
                          }),
                          onTap: () {
                            if (_selectMode) {
                              setState(() {
                                if (checked) {
                                  _selectedIds.remove(w.id);
                                } else {
                                  _selectedIds.add(w.id);
                                }
                              });
                            } else {
                              Navigator.of(context).push(
                                MaterialPageRoute(
                                  builder: (_) => WordDetailScreen(
                                    uid: widget.uid,
                                    word: w,
                                  ),
                                ),
                              );
                            }
                          },
                          child: Row(
                            children: [
                              if (_selectMode)
                                Checkbox(
                                  value: checked,
                                  onChanged: (v) => setState(() {
                                    if (v == true) {
                                      _selectedIds.add(w.id);
                                    } else {
                                      _selectedIds.remove(w.id);
                                    }
                                  }),
                                ),
                              Expanded(
                                child: Column(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Row(
                                      children: [
                                        Flexible(
                                          child: Text(
                                            w.term,
                                            maxLines: 1,
                                            overflow: TextOverflow.ellipsis,
                                            style: const TextStyle(
                                              fontWeight: FontWeight.w800,
                                              fontSize: 15,
                                            ),
                                          ),
                                        ),
                                        if (w.isPinned) ...[
                                          const SizedBox(width: 4),
                                          Icon(Icons.star_rounded,
                                              size: 15, color: c.warning),
                                        ],
                                        const SizedBox(width: 8),
                                        // 5-Dot Memory Indicator (FigCraft V6.4)
                                        Row(
                                          mainAxisSize: MainAxisSize.min,
                                          children: List.generate(5, (d) {
                                            final on = d < w.memoryLevel;
                                            return Container(
                                              width: 6,
                                              height: 6,
                                              margin: const EdgeInsets.only(
                                                  right: 2.5),
                                              decoration: BoxDecoration(
                                                color: on ? memColor : c.border,
                                                shape: BoxShape.circle,
                                              ),
                                            );
                                          }),
                                        ),
                                      ],
                                    ),
                                    Text(
                                      w.ipa.isNotEmpty
                                          ? '${w.meaningTh} · ${w.ipa}'
                                          : w.meaningTh,
                                      maxLines: 1,
                                      overflow: TextOverflow.ellipsis,
                                      style: TextStyle(
                                        color: c.mutedInk,
                                        fontSize: 12,
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                              if (!_selectMode)
                                IconButton(
                                  tooltip: 'ฟังเสียงคำศัพท์',
                                  onPressed: speech == null
                                      ? null
                                      : () => speech.speak(w.term),
                                  icon: Icon(
                                    Icons.volume_up_rounded,
                                    size: 20,
                                    color: c.primary,
                                  ),
                                ),
                            ],
                          ),
                        );
                      },
                    );
                  },
                );
              },
            ),
          ),
        ],
      ),
      // Dark Bulk Action Bar (FigCraft V6.4): both "ฝึก N คำนี้" & "ลบที่เลือก"
      bottomNavigationBar: _selectMode && _selectedIds.isNotEmpty
          ? SafeArea(
              child: Container(
                margin: const EdgeInsets.fromLTRB(12, 0, 12, 10),
                padding:
                    const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                decoration: BoxDecoration(
                  color: const Color(0xFF1E1B4B),
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Row(
                  children: [
                    Expanded(
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'เลือกไว้ ${_selectedIds.length} คำ',
                            style: const TextStyle(
                              color: Colors.white,
                              fontWeight: FontWeight.w800,
                              fontSize: 13,
                            ),
                          ),
                          const Text(
                            'สามารถกดเลิกทำได้ภายใน 6 วินาที',
                            style: TextStyle(
                              color: Color(0xFFCBD5E1),
                              fontSize: 10,
                            ),
                          ),
                        ],
                      ),
                    ),
                    OutlinedButton(
                      style: OutlinedButton.styleFrom(
                        foregroundColor: Colors.white,
                        side: const BorderSide(color: Color(0xFF818CF8)),
                        padding: const EdgeInsets.symmetric(horizontal: 12),
                      ),
                      onPressed: _practiceSelected,
                      child: Text('ฝึก ${_selectedIds.length} คำนี้'),
                    ),
                    const SizedBox(width: 8),
                    FilledButton(
                      style: FilledButton.styleFrom(
                        backgroundColor: const Color(0xFFE11D48),
                        foregroundColor: Colors.white,
                        padding: const EdgeInsets.symmetric(horizontal: 12),
                      ),
                      onPressed: _confirmBulkDelete,
                      child: const Text('ลบที่เลือก'),
                    ),
                  ],
                ),
              ),
            )
          : null,
    );
  }
}
