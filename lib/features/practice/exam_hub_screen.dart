import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/fsrs/fsrs_helper.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/core/widgets/shared_widgets.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/features/practice/audio_dictation_screen.dart';
import 'package:vocab_learning_app/features/practice/flashcard_screen.dart';
import 'package:vocab_learning_app/features/practice/matching_pairs_screen.dart';
import 'package:vocab_learning_app/features/practice/meaning_quiz_screen.dart';
import 'package:vocab_learning_app/features/practice/mixed_skills_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';
import 'package:vocab_learning_app/features/practice/sentence_builder_screen.dart';
import 'package:vocab_learning_app/features/practice/speak_practice_screen.dart';

/// Screen 11: Exam Hub (6 Modes + 4-Skills Mixed + Wrong Clinic + Pre/Post-test 168h Lock)
class ExamHubScreen extends StatelessWidget {
  const ExamHubScreen({
    super.key,
    required this.uid,
    required this.profile,
    required this.words,
  });

  final String uid;
  final UserProfile profile;
  final List<VocabCard> words;

  List<VocabCard> _pickBatch({int maxCount = 10, bool wrongOnly = false}) {
    final pool = wrongOnly
        ? words.where((w) => w.wrongCount > 0).toList()
        : List<VocabCard>.from(words);
    pool.sort((a, b) {
      final da = FsrsHelper.isWordDue(a) ? 0 : 1;
      final db = FsrsHelper.isWordDue(b) ? 0 : 1;
      if (da != db) return da.compareTo(db);
      return a.memoryLevel.compareTo(b.memoryLevel);
    });
    return pool.take(maxCount).toList();
  }

  void _launchMode(
    BuildContext context,
    PracticeMode mode, {
    SessionKind kind = SessionKind.practice,
    List<VocabCard>? customBatch,
  }) {
    final requiresFour = mode == PracticeMode.meaningQuiz ||
        mode == PracticeMode.matchingPairs ||
        kind == SessionKind.preTest ||
        kind == SessionKind.postTest;

    final batch = customBatch ??
        _pickBatch(
          maxCount: kind == SessionKind.preTest || kind == SessionKind.postTest
              ? 15
              : (mode == PracticeMode.matchingPairs ? 6 : 10),
          wrongOnly: kind == SessionKind.wrongClinic,
        );

    if (batch.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('ยังไม่มีคำศัพท์ในคลัง กรุณาเพิ่มคำศัพท์ก่อน')),
      );
      return;
    }

    if (requiresFour && words.length < 4) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('โหมดนี้ต้องมีคำศัพท์อย่างน้อย 4 คำในคลังจึงจะเริ่มได้'),
        ),
      );
      return;
    }

    final coord = ReviewSessionCoordinator(
      uid: uid,
      kind: kind,
      mode: mode,
      words: batch,
      allPoolWords: words,
      profile: profile,
      firestoreService: context.read<FirestoreService>(),
    );

    final Widget screen = switch (mode) {
      PracticeMode.flashcard => FlashcardScreen(coordinator: coord),
      PracticeMode.meaningQuiz => MeaningQuizScreen(coordinator: coord),
      PracticeMode.mixed4Skills => MixedSkillsScreen(coordinator: coord),
      PracticeMode.audioDictation => AudioDictationScreen(coordinator: coord),
      PracticeMode.matchingPairs => MatchingPairsScreen(coordinator: coord),
      PracticeMode.speakPractice => SpeakPracticeScreen(coordinator: coord),
      PracticeMode.sentenceBuilder => SentenceBuilderScreen(coordinator: coord),
    };

    Navigator.of(context).push(MaterialPageRoute(builder: (_) => screen));
  }

  Future<void> _confirmAndLaunchPreTest(BuildContext context) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('ยืนยันเริ่มแบบทดสอบ Pre-test'),
        content: const Text(
          'แบบทดสอบก่อนเรียน (Pre-test) สามารถทำได้เพียง 1 ครั้ง เพื่อวัดระดับความรู้คำศัพท์ก่อนเริ่มใช้งานจริง ระบบจะไม่เฉลยคำตอบและไม่นำคะแนนไปรวมกับประวัติการฝึกทบทวน คุณพร้อมเริ่มทำแบบทดสอบหรือไม่?',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: const Text('ยังไม่เริ่ม'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(true),
            child: const Text('ยืนยันเริ่ม Pre-test'),
          ),
        ],
      ),
    );
    if (ok == true && context.mounted) {
      _launchMode(context, PracticeMode.meaningQuiz, kind: SessionKind.preTest);
    }
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    final wrongWords = words.where((w) => w.wrongCount > 0).toList();
    final preDone = profile.preTestCompletedAt != null;
    final postDone = profile.postTestCompletedAt != null;
    final postUnlocked = FirestoreService.canTakePostTest(profile);
    final remaining = FirestoreService.remainingPostTestLock(profile);

    return Scaffold(
      appBar: AppBar(title: const Text('คลังแบบฝึกและทดสอบ')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          // Wrong-Word Clinic
          AppCard(
            color: wrongWords.isEmpty ? c.surface : c.errorBg,
            onTap: wrongWords.isEmpty
                ? null
                : () => _launchMode(
                      context,
                      PracticeMode.meaningQuiz,
                      kind: SessionKind.wrongClinic,
                      customBatch: wrongWords.take(10).toList(),
                    ),
            child: Row(
              children: [
                Icon(
                  Icons.healing_rounded,
                  color: wrongWords.isEmpty ? c.mutedInk : c.error,
                  size: 28,
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'คลินิกซ่อมคำผิด (${wrongWords.length} คำ)',
                        style: TextStyle(
                          fontWeight: FontWeight.w800,
                          color: wrongWords.isEmpty ? c.ink : c.error,
                        ),
                      ),
                      Text(
                        wrongWords.isEmpty
                            ? 'ยอดเยี่ยม! ไม่มีคำที่เคยตอบผิดค้างอยู่'
                            : 'แตะเพื่อซ่อมคำที่เคยจำพลาดทันที',
                        style: TextStyle(color: c.mutedInk, fontSize: 12),
                      ),
                    ],
                  ),
                ),
                if (wrongWords.isNotEmpty) const Icon(Icons.chevron_right),
              ],
            ),
          ),
          const SizedBox(height: 14),
          // Pre-test / Post-test Research Assessment Card (Server Timestamp 168h Lock)
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(Icons.science_outlined, color: c.primary),
                    const SizedBox(width: 8),
                    const Expanded(
                      child: Text(
                        'แบบทดสอบวัดผลวิจัย (Pre-test / Post-test)',
                        style: TextStyle(fontWeight: FontWeight.w800),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 6),
                Text(
                  'คะแนนส่วนนี้แยกอิสระจากระบบทบทวนคำศัพท์ · แบบทดสอบหลังเรียน (Post-test) จะปลดล็อกเมื่อครบ 7 วัน (168 ชั่วโมง) ตามเวลาจากระบบกลาง',
                  style: TextStyle(color: c.mutedInk, fontSize: 12),
                ),
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: OutlinedButton(
                        onPressed:
                            preDone ? null : () => _confirmAndLaunchPreTest(context),
                        child: Text(
                          preDone
                              ? 'Pre-test แล้ว (${profile.preTestScore ?? 0})'
                              : 'เริ่ม Pre-test',
                        ),
                      ),
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: FilledButton(
                        onPressed: postUnlocked
                            ? () async {
                                final fs = context.read<FirestoreService>();
                                final serverNow = await fs.fetchServerNow(uid);
                                if (!context.mounted) return;
                                if (serverNow == null) {
                                  ScaffoldMessenger.of(context).showSnackBar(
                                    const SnackBar(
                                      content: Text(
                                        'กรุณาเชื่อมต่ออินเทอร์เน็ตเพื่อตรวจสอบเวลาจากระบบกลางก่อนเริ่ม Post-test',
                                      ),
                                    ),
                                  );
                                  return;
                                }
                                if (!FirestoreService.canTakePostTest(
                                      profile,
                                      serverNow: serverNow,
                                    )) {
                                  final rem = FirestoreService
                                      .remainingPostTestLock(
                                    profile,
                                    serverNow: serverNow,
                                  );
                                  ScaffoldMessenger.of(context).showSnackBar(
                                    SnackBar(
                                      content: Text(
                                        'แบบทดสอบหลังเรียนยังไม่เปิดให้ทำ (เหลือเวลาอีก ${rem.inHours} ชั่วโมง)',
                                      ),
                                    ),
                                  );
                                  return;
                                }
                                _launchMode(
                                  context,
                                  PracticeMode.meaningQuiz,
                                  kind: SessionKind.postTest,
                                );
                              }
                            : null,
                        child: Text(
                          postDone
                              ? 'Post-test แล้ว (${profile.postTestScore ?? 0})'
                              : !preDone
                                  ? 'รอทำแบบทดสอบก่อนเรียน'
                                  : postUnlocked
                                      ? 'เริ่ม Post-test'
                                      : 'ปลดล็อกอีก ${remaining.inHours} ชม.',
                        ),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
          const SizedBox(height: 16),
          Text(
            'โหมดฝึกปฏิบัติ 6 รูปแบบ',
            style: TextStyle(
              fontWeight: FontWeight.w800,
              color: c.ink,
              fontSize: 14,
            ),
          ),
          const SizedBox(height: 10),
          GridView.count(
            crossAxisCount: 2,
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            mainAxisSpacing: 10,
            crossAxisSpacing: 10,
            childAspectRatio: 1.35,
            children: [
              _ModeCard(
                icon: Icons.style_rounded,
                title: 'แฟลชการ์ด 3D',
                subtitle: 'ทบทวนคำศัพท์ด้วยระบบ FSRS',
                onTap: () => _launchMode(context, PracticeMode.flashcard),
              ),
              _ModeCard(
                icon: Icons.quiz_outlined,
                title: 'ทดสอบความหมาย',
                subtitle: 'เลือกความหมายจาก 4 ตัวเลือก',
                onTap: () => _launchMode(context, PracticeMode.meaningQuiz),
              ),
              _ModeCard(
                icon: Icons.hearing_rounded,
                title: 'ฟังและสะกดคำ',
                subtitle: 'ฟังเสียงและฝึกสะกดคำศัพท์',
                onTap: () => _launchMode(context, PracticeMode.audioDictation),
              ),
              _ModeCard(
                icon: Icons.grid_view_rounded,
                title: 'จับคู่ 3 หัวใจ',
                subtitle: 'จับคู่คำศัพท์ภาษาอังกฤษกับไทย',
                onTap: () => _launchMode(context, PracticeMode.matchingPairs),
              ),
              _ModeCard(
                icon: Icons.mic_rounded,
                title: 'ฝึกพูดออกเสียง',
                subtitle: 'ฝึกออกเสียงผ่านไมโครโฟน',
                onTap: () => _launchMode(context, PracticeMode.speakPractice),
              ),
              _ModeCard(
                icon: Icons.view_carousel_outlined,
                title: 'เรียงประโยค A1',
                subtitle: 'เรียงคำศัพท์ให้เป็นประโยคสมบูรณ์',
                onTap: () => _launchMode(context, PracticeMode.sentenceBuilder),
              ),
            ],
          ),
          const SizedBox(height: 12),
          FilledButton.icon(
            onPressed: () => _launchMode(context, PracticeMode.mixed4Skills),
            icon: const Icon(Icons.bolt_rounded),
            label: const Text('โหมดผสม 4 ทักษะ (10 คำ)'),
          ),
        ],
      ),
    );
  }
}

class _ModeCard extends StatelessWidget {
  const _ModeCard({
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.onTap,
  });

  final IconData icon;
  final String title;
  final String subtitle;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final c = context.lexi;
    return AppCard(
      onTap: onTap,
      padding: const EdgeInsets.all(14),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(icon, color: c.primary, size: 24),
          const SizedBox(height: 8),
          Text(
            title,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 14),
          ),
          Text(
            subtitle,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: TextStyle(color: c.mutedInk, fontSize: 11),
          ),
        ],
      ),
    );
  }
}
