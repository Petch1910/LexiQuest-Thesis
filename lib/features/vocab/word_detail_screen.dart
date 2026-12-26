import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:url_launcher/url_launcher.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';

/// Screen 09: Word Detail + 20-bar FSRS Gauge + US/UK/0.8x TTS + Offline Longdo Guard
class WordDetailScreen extends StatefulWidget {
  const WordDetailScreen({
    super.key,
    required this.uid,
    required this.word,
  });

  final String uid;
  final VocabCard word;

  @override
  State<WordDetailScreen> createState() => _WordDetailScreenState();
}

class _WordDetailScreenState extends State<WordDetailScreen> {
  late VocabCard _word;

  @override
  void initState() {
    super.initState();
    _word = widget.word;
  }

  Future<void> _togglePin() async {
    final next = !_word.isPinned;
    setState(() => _word = _word.copyWith(isPinned: next));
    await context.read<FirestoreService>().togglePin(widget.uid, _word.id, next);
  }

  Future<void> _openEditModal() async {
    final termCtrl = TextEditingController(text: _word.term);
    final meaningCtrl = TextEditingController(text: _word.meaningTh);
    final ipaCtrl = TextEditingController(text: _word.ipa);
    final exEnCtrl = TextEditingController(text: _word.exampleEn);
    final exThCtrl = TextEditingController(text: _word.exampleTh);

    final updated = await showModalBottomSheet<VocabCard>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (ctx) => Padding(
        padding: EdgeInsets.fromLTRB(
          20,
          4,
          20,
          MediaQuery.of(ctx).viewInsets.bottom + 20,
        ),
        child: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                'แก้ไขคำศัพท์',
                style: Theme.of(ctx)
                    .textTheme
                    .titleMedium
                    ?.copyWith(fontWeight: FontWeight.w800),
              ),
              const SizedBox(height: 12),
              TextField(
                controller: termCtrl,
                decoration: const InputDecoration(labelText: 'คำศัพท์ภาษาอังกฤษ'),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: meaningCtrl,
                decoration: const InputDecoration(labelText: 'ความหมายภาษาไทย'),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: ipaCtrl,
                decoration: const InputDecoration(labelText: 'คำอ่าน IPA'),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: exEnCtrl,
                decoration: const InputDecoration(labelText: 'ประโยคตัวอย่าง (EN)'),
              ),
              const SizedBox(height: 10),
              TextField(
                controller: exThCtrl,
                decoration: const InputDecoration(labelText: 'คำแปลประโยค (TH)'),
              ),
              const SizedBox(height: 16),
              FilledButton(
                onPressed: () {
                  if (termCtrl.text.trim().isEmpty ||
                      meaningCtrl.text.trim().isEmpty) {
                    return;
                  }
                  Navigator.of(ctx).pop(_word.copyWith(
                    term: termCtrl.text.trim(),
                    meaningTh: meaningCtrl.text.trim(),
                    ipa: ipaCtrl.text.trim(),
                    exampleEn: exEnCtrl.text.trim(),
                    exampleTh: exThCtrl.text.trim(),
                  ));
                },
                child: const Text('บันทึกการแก้ไข'),
              ),
            ],
          ),
        ),
      ),
    );

    termCtrl.dispose();
    meaningCtrl.dispose();
    ipaCtrl.dispose();
    exEnCtrl.dispose();
    exThCtrl.dispose();

    if (updated != null && mounted) {
      setState(() => _word = updated);
      await context.read<FirestoreService>().updateWord(widget.uid, updated);
    }
  }

  Future<void> _openLongdo() async {
    final encoded = Uri.encodeComponent(_word.term);
    await launchUrl(
      Uri.parse('https://dict.longdo.com/search/$encoded'),
      mode: LaunchMode.externalApplication,
    );
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final speech = context.read<SpeechService>();
    final isOnline = context.watch<SyncController>().isOnline;

    return Scaffold(
      appBar: AppBar(
        title: const Text('รายละเอียดคำศัพท์'),
        actions: [
          IconButton(
            tooltip: 'ปักหมุดคำสำคัญ',
            onPressed: _togglePin,
            icon: Icon(
              _word.isPinned ? Icons.star_rounded : Icons.star_outline_rounded,
              color: _word.isPinned ? c.warning : c.mutedInk,
            ),
          ),
          IconButton(
            tooltip: 'แก้ไขคำศัพท์',
            onPressed: _openEditModal,
            icon: const Icon(Icons.edit_outlined),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.all(20),
        children: [
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 10,
                        vertical: 4,
                      ),
                      decoration: BoxDecoration(
                        color: c.primary.withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: Text(
                        _word.pos.toUpperCase(),
                        style: TextStyle(
                          fontSize: 11,
                          fontWeight: FontWeight.w800,
                          color: c.primary,
                        ),
                      ),
                    ),
                    const Spacer(),
                    if (_word.wrongCount > 0)
                      Text(
                        'เคยตอบผิด ${_word.wrongCount} ครั้ง',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w700,
                          color: c.error,
                        ),
                      ),
                  ],
                ),
                const SizedBox(height: 12),
                Text(
                  _word.term,
                  style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                        fontWeight: FontWeight.w800,
                      ),
                ),
                if (_word.ipa.isNotEmpty) ...[
                  const SizedBox(height: 4),
                  Text(
                    _word.ipa,
                    style: TextStyle(color: c.mutedInk, fontSize: 15),
                  ),
                ],
                const SizedBox(height: 10),
                Text(
                  _word.meaningTh,
                  style: Theme.of(context).textTheme.titleLarge?.copyWith(
                        fontWeight: FontWeight.w700,
                        color: c.primary,
                      ),
                ),
                const SizedBox(height: 16),
                Row(
                  children: [
                    Expanded(
                      child: OutlinedButton.icon(
                        style: OutlinedButton.styleFrom(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 6,
                            vertical: 10,
                          ),
                        ),
                        onPressed: () =>
                            speech.speak(_word.term, accent: 'en-US'),
                        icon: const Icon(Icons.volume_up_rounded, size: 16),
                        label: const Text(
                          'เสียง US',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(fontSize: 12),
                        ),
                      ),
                    ),
                    const SizedBox(width: 6),
                    Expanded(
                      child: OutlinedButton.icon(
                        style: OutlinedButton.styleFrom(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 6,
                            vertical: 10,
                          ),
                        ),
                        onPressed: () =>
                            speech.speak(_word.term, accent: 'en-GB'),
                        icon: const Icon(Icons.volume_up_outlined, size: 16),
                        label: const Text(
                          'เสียง UK',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(fontSize: 12),
                        ),
                      ),
                    ),
                    const SizedBox(width: 6),
                    Expanded(
                      child: OutlinedButton.icon(
                        style: OutlinedButton.styleFrom(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 6,
                            vertical: 10,
                          ),
                        ),
                        onPressed: () => speech.speak(
                          _word.term,
                          accent: 'en-US',
                          rate: 0.35,
                        ),
                        icon: const Icon(
                          Icons.slow_motion_video_rounded,
                          size: 16,
                        ),
                        label: const Text(
                          'ช้า 0.8x',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(fontSize: 12),
                        ),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
          const SizedBox(height: 14),
          AppCard(
            child: MemoryGauge20(memoryLevel: _word.memoryLevel, height: 12),
          ),
          if (_word.exampleEn.isNotEmpty) ...[
            const SizedBox(height: 14),
            AppCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        'ประโยคตัวอย่าง',
                        style: TextStyle(
                          fontWeight: FontWeight.w800,
                          color: c.mutedInk,
                          fontSize: 12,
                        ),
                      ),
                      IconButton(
                        onPressed: () => speech.speak(_word.exampleEn),
                        icon: Icon(Icons.volume_up_rounded, color: c.primary),
                      ),
                    ],
                  ),
                  Text(
                    _word.exampleEn,
                    style: const TextStyle(
                      fontWeight: FontWeight.w700,
                      fontSize: 15,
                    ),
                  ),
                  if (_word.exampleTh.isNotEmpty) ...[
                    const SizedBox(height: 4),
                    Text(
                      _word.exampleTh,
                      style: TextStyle(color: c.mutedInk, fontSize: 13),
                    ),
                  ],
                ],
              ),
            ),
          ],
          const SizedBox(height: 16),
          OutlinedButton.icon(
            onPressed: isOnline ? _openLongdo : null,
            icon: const Icon(Icons.open_in_new_rounded),
            label: Text(
              isOnline
                  ? 'เปิดพจนานุกรม Longdo Dictionary'
                  : 'ต้องเชื่อมต่ออินเทอร์เน็ตเพื่อเปิด Longdo Dictionary',
            ),
          ),
        ],
      ),
    );
  }
}
