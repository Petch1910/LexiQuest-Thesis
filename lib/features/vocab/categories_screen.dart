import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/features/vocab/import_vocab_screen.dart';
import 'package:vocab_learning_app/features/vocab/vocab_list_screen.dart';

const Map<String, IconData> kCategoryIcons = {
  'folder': Icons.folder_rounded,
  'flight': Icons.flight_takeoff_rounded,
  'restaurant': Icons.restaurant_rounded,
  'wb_sunny': Icons.wb_sunny_rounded,
  'school': Icons.school_rounded,
  'work': Icons.work_outline_rounded,
  'favorite': Icons.favorite_outline_rounded,
  'star': Icons.star_outline_rounded,
};

const List<String> kCategoryColors = [
  '#4F46E5',
  '#047857',
  '#B45309',
  '#BE185D',
  '#0369A1',
  '#6D28D9',
];

Color parseHexColor(String hex) {
  final clean = hex.replaceFirst('#', '');
  final val = int.tryParse('FF$clean', radix: 16);
  return val != null ? Color(val) : const Color(0xFF4F46E5);
}

/// Screen 07: Categories & Create/Edit Modal
class CategoriesScreen extends StatelessWidget {
  const CategoriesScreen({
    super.key,
    required this.uid,
    required this.categories,
    required this.words,
    required this.onQuickReviewCategory,
  });

  final String uid;
  final List<CategoryItem> categories;
  final List<VocabCard> words;
  final void Function(List<VocabCard> categoryWords) onQuickReviewCategory;

  Future<void> _openCategoryModal(
    BuildContext context, {
    CategoryItem? existing,
  }) async {
    final nameCtrl = TextEditingController(text: existing?.name ?? '');
    var iconKey = existing?.iconKey ?? 'folder';
    var colorHex = existing?.colorHex ?? kCategoryColors.first;
    String? error;
    var saving = false;

    await showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setModalState) {
          final c = ctx.lexi;
          return Padding(
            padding: EdgeInsets.fromLTRB(
              20,
              4,
              20,
              MediaQuery.of(ctx).viewInsets.bottom + 20,
            ),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  existing == null ? 'สร้างหมวดหมู่ใหม่' : 'แก้ไขหมวดหมู่',
                  style: Theme.of(ctx)
                      .textTheme
                      .titleMedium
                      ?.copyWith(fontWeight: FontWeight.w800),
                ),
                const SizedBox(height: 12),
                if (error != null) ...[
                  Text(error!, style: TextStyle(color: c.error, fontSize: 12)),
                  const SizedBox(height: 8),
                ],
                TextField(
                  controller: nameCtrl,
                  autofocus: true,
                  decoration: const InputDecoration(
                    labelText: 'ชื่อหมวดหมู่',
                    hintText: 'เช่น Travel, Academic, TOEIC',
                  ),
                ),
                const SizedBox(height: 12),
                Text(
                  'เลือกไอคอน',
                  style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: c.mutedInk,
                    fontSize: 12,
                  ),
                ),
                const SizedBox(height: 6),
                Wrap(
                  spacing: 8,
                  children: kCategoryIcons.entries.map((e) {
                    final selected = e.key == iconKey;
                    return ChoiceChip(
                      selected: selected,
                      label: Icon(e.value, size: 18),
                      onSelected: (_) => setModalState(() => iconKey = e.key),
                    );
                  }).toList(),
                ),
                const SizedBox(height: 12),
                Text(
                  'เลือกสี',
                  style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: c.mutedInk,
                    fontSize: 12,
                  ),
                ),
                const SizedBox(height: 6),
                Wrap(
                  spacing: 10,
                  children: kCategoryColors.map((hex) {
                    final selected = hex == colorHex;
                    return GestureDetector(
                      onTap: () => setModalState(() => colorHex = hex),
                      child: Container(
                        width: 32,
                        height: 32,
                        decoration: BoxDecoration(
                          color: parseHexColor(hex),
                          shape: BoxShape.circle,
                          border: selected
                              ? Border.all(color: c.ink, width: 3)
                              : null,
                        ),
                      ),
                    );
                  }).toList(),
                ),
                const SizedBox(height: 16),
                FilledButton(
                  onPressed: saving
                      ? null
                      : () async {
                          setModalState(() {
                            saving = true;
                            error = null;
                          });
                          try {
                            await context
                                .read<FirestoreService>()
                                .upsertCategory(
                                  uid,
                                  id: existing?.id,
                                  name: nameCtrl.text,
                                  iconKey: iconKey,
                                  colorHex: colorHex,
                                );
                            if (ctx.mounted) Navigator.of(ctx).pop();
                          } catch (e) {
                            setModalState(() {
                              saving = false;
                              error = e
                                  .toString()
                                  .replaceFirst('Invalid argument(s): ', '');
                            });
                          }
                        },
                  child: Text(existing == null ? 'สร้างหมวดหมู่' : 'บันทึกการแก้ไข'),
                ),
              ],
            ),
          );
        },
      ),
    );
    nameCtrl.dispose();
  }

  Future<void> _confirmDeleteCategory(
    BuildContext context,
    CategoryItem cat,
    int wordCount,
  ) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text('ลบหมวดหมู่ "${cat.name}"?'),
        content: Text(
          'คำศัพท์ทั้งหมด $wordCount คำในหมวดหมู่นี้จะถูกลบออกจากคลังด้วย คุณต้องการยืนยันการลบหรือไม่?',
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
    if (ok == true && context.mounted) {
      await context.read<FirestoreService>().deleteCategory(uid, cat.id);
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final fs = context.read<FirestoreService>();
    return ValueListenableBuilder<Set<String>>(
      valueListenable: fs.pendingSoftDeleteIds,
      builder: (_, pendingDeleted, _) {
        final visibleWords =
            words.where((w) => !pendingDeleted.contains(w.id)).toList();
        return Scaffold(
      appBar: AppBar(
        title: const Text('คลังคำศัพท์และหมวดหมู่'),
        actions: [
          IconButton(
            tooltip: 'เพิ่มคำศัพท์ (4 วิธี)',
            onPressed: () => Navigator.of(context).push(
              MaterialPageRoute(builder: (_) => ImportVocabScreen(uid: uid)),
            ),
            icon: const Icon(Icons.add_box_outlined),
          ),
          IconButton(
            tooltip: 'สร้างหมวดหมู่',
            onPressed: () => _openCategoryModal(context),
            icon: const Icon(Icons.create_new_folder_outlined),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          AppCard(
            onTap: () => Navigator.of(context).push(
              MaterialPageRoute(
                builder: (_) => VocabListScreen(
                  uid: uid,
                  title: 'คำศัพท์ทั้งหมด (${visibleWords.length})',
                ),
              ),
            ),
            child: Row(
              children: [
                CircleAvatar(
                  backgroundColor: c.primary.withValues(alpha: 0.14),
                  foregroundColor: c.primary,
                  child: const Icon(Icons.menu_book_rounded),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'ดูคำศัพท์ทั้งหมดและค้นหา',
                        style: TextStyle(fontWeight: FontWeight.w800),
                      ),
                      Text(
                        '${visibleWords.length} คำในคลัง · แตะเพื่อค้นหาหรือเลือกจัดการหลายคำ',
                        style: TextStyle(color: c.mutedInk, fontSize: 12),
                      ),
                    ],
                  ),
                ),
                const Icon(Icons.chevron_right),
              ],
            ),
          ),
          const SizedBox(height: 16),
          Row(
            children: [
              Expanded(
                child: Text(
                  'หมวดหมู่ (${categories.length})',
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(
                    fontWeight: FontWeight.w800,
                    color: c.ink,
                    fontSize: 15,
                  ),
                ),
              ),
              TextButton.icon(
                onPressed: () => _openCategoryModal(context),
                icon: const Icon(Icons.add, size: 18),
                label: const Text('สร้างหมวดใหม่'),
              ),
            ],
          ),
          const SizedBox(height: 6),
          if (categories.isEmpty)
            AppCard(
              child: Column(
                children: [
                  Text(
                    'ยังไม่มีหมวดหมู่คำศัพท์',
                    style: TextStyle(color: c.mutedInk),
                  ),
                  const SizedBox(height: 10),
                  FilledButton.icon(
                    onPressed: () => Navigator.of(context).push(
                      MaterialPageRoute(
                        builder: (_) => ImportVocabScreen(uid: uid),
                      ),
                    ),
                    icon: const Icon(Icons.download_rounded),
                    label: const Text('นำเข้าชุดคำ A1 หรือเพิ่มคำเอง'),
                  ),
                ],
              ),
            )
          else
            ...categories.map((cat) {
              final catWords =
                  visibleWords.where((w) => w.categoryId == cat.id).toList();
              final avgLevel = catWords.isEmpty
                  ? 0.0
                  : catWords.fold<int>(0, (s, w) => s + w.memoryLevel) /
                      (catWords.length * 5);
              final dueCount =
                  catWords.where((w) => FsrsHelper.isWordDue(w)).length;
              final accent = parseHexColor(cat.colorHex);

              return Padding(
                padding: const EdgeInsets.only(bottom: 10),
                child: AppCard(
                  onTap: () => Navigator.of(context).push(
                    MaterialPageRoute(
                      builder: (_) => VocabListScreen(
                        uid: uid,
                        categoryId: cat.id,
                        title: cat.name,
                      ),
                    ),
                  ),
                  child: Row(
                    children: [
                      SizedBox(
                        width: 48,
                        height: 48,
                        child: Stack(
                          alignment: Alignment.center,
                          children: [
                            CircularProgressIndicator(
                              value: avgLevel,
                              strokeWidth: 4,
                              backgroundColor: c.border,
                              color: accent,
                            ),
                            Icon(
                              kCategoryIcons[cat.iconKey] ??
                                  Icons.folder_rounded,
                              size: 20,
                              color: accent,
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              cat.name,
                              style: const TextStyle(
                                fontWeight: FontWeight.w800,
                                fontSize: 15,
                              ),
                            ),
                            Text(
                              '${catWords.length} คำ · ความจำ ${(avgLevel * 100).round()}% · ถึงรอบ $dueCount คำ',
                              style: TextStyle(color: c.mutedInk, fontSize: 12),
                            ),
                          ],
                        ),
                      ),
                      if (catWords.isNotEmpty)
                        IconButton(
                          tooltip: 'ทวนด่วนหมวดนี้',
                          onPressed: () => onQuickReviewCategory(catWords),
                          icon: Icon(Icons.play_circle_fill_rounded,
                              color: c.primary),
                        ),
                      PopupMenuButton<String>(
                        onSelected: (v) {
                          if (v == 'edit') {
                            _openCategoryModal(context, existing: cat);
                          } else if (v == 'delete') {
                            _confirmDeleteCategory(
                                context, cat, catWords.length);
                          }
                        },
                        itemBuilder: (_) => const [
                          PopupMenuItem(value: 'edit', child: Text('แก้ไขหมวดหมู่')),
                          PopupMenuItem(value: 'delete', child: Text('ลบหมวดหมู่')),
                        ],
                      ),
                    ],
                  ),
                ),
              );
            }),
        ],
      ),
    );
      },
    );
  }
}
