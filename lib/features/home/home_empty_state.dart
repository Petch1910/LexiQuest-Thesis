import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/vocab/import_vocab_screen.dart';

/// Screen 06: Day-1 Empty State (0 words)
class HomeEmptyState extends StatefulWidget {
  const HomeEmptyState({
    super.key,
    required this.uid,
    required this.outfit,
  });

  final String uid;
  final String outfit;

  @override
  State<HomeEmptyState> createState() => _HomeEmptyStateState();
}

class _HomeEmptyStateState extends State<HomeEmptyState> {
  bool _loading = false;

  Future<void> _loadTravelStarter() async {
    setState(() => _loading = true);
    try {
      await context
          .read<FirestoreService>()
          .importStarterPacks(widget.uid, const ['travel']);
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final sync = context.watch<SyncController>();

    return SafeArea(
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              children: [
                Expanded(
                  child: Text(
                    'LexiQuest',
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: Theme.of(context)
                        .textTheme
                        .titleLarge
                        ?.copyWith(fontWeight: FontWeight.w800),
                  ),
                ),
                const SizedBox(width: 8),
                SyncPill(status: sync.status, label: sync.labelTh),
              ],
            ),
            const SizedBox(height: 36),
            Center(child: LexiMascot(outfit: widget.outfit, size: 92, cheer: true)),
            const SizedBox(height: 16),
            Text(
              'คลังคำศัพท์ของคุณยังว่างอยู่',
              textAlign: TextAlign.center,
              style: Theme.of(context)
                  .textTheme
                  .titleLarge
                  ?.copyWith(fontWeight: FontWeight.w800),
            ),
            const SizedBox(height: 8),
            Text(
              'เริ่มจำคำศัพท์ได้ทันทีใน 1 แตะ ด้วยชุดคำศัพท์ A1 ออฟไลน์ 30 คำ หรือเพิ่มคำศัพท์ของคุณเอง',
              textAlign: TextAlign.center,
              style: TextStyle(color: c.mutedInk, fontSize: 13),
            ),
            const SizedBox(height: 24),
            FilledButton.icon(
              onPressed: _loading ? null : _loadTravelStarter,
              icon: const Icon(Icons.auto_awesome),
              label: Text(
                _loading
                    ? 'กำลังโหลดชุดคำศัพท์ A1...'
                    : 'โหลดชุดคำ A1 เริ่มต้น (30 คำ)',
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
              ),
            ),
            const SizedBox(height: 12),
            OutlinedButton.icon(
              onPressed: () => Navigator.of(context).push(
                MaterialPageRoute(
                  builder: (_) => ImportVocabScreen(uid: widget.uid),
                ),
              ),
              icon: const Icon(Icons.add_circle_outline),
              label: const Text(
                '+ เพิ่มคำศัพท์เอง (4 วิธี)',
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
