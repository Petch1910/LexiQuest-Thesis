import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/home/unified_home_screen.dart';
import 'package:vocab_learning_app/features/motivation/profile_settings_screen.dart';
import 'package:vocab_learning_app/features/practice/exam_hub_screen.dart';
import 'package:vocab_learning_app/features/practice/flashcard_screen.dart';
import 'package:vocab_learning_app/features/practice/review_session_coordinator.dart';
import 'package:vocab_learning_app/features/vocab/categories_screen.dart';

class AppShell extends StatefulWidget {
  const AppShell({
    super.key,
    required this.uid,
    required this.profile,
  });

  final String uid;
  final UserProfile profile;

  @override
  State<AppShell> createState() => _AppShellState();
}

class _AppShellState extends State<AppShell> {
  int _tabIndex = 0;
  late Stream<List<CategoryItem>> _catStream;
  late Stream<List<VocabCard>> _wordStream;
  late Stream<List<ReviewLogEntry>> _logStream;

  void _initStreams() {
    final fs = context.read<FirestoreService>();
    // shortcut: 3 top-level streams fit thesis <= 1,000 words/user; scope per tab if scaling past 2,000 words.
    _catStream = fs.watchCategories(widget.uid);
    _wordStream = fs.watchWords(widget.uid);
    _logStream = fs.watchReviewLogs(widget.uid);
  }

  @override
  void initState() {
    super.initState();
    _initStreams();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted) return;
      context.read<SyncController>().start(widget.uid);
      context.read<ThemeController>().syncFromProfile(widget.profile.activeThemeId);
    });
  }

  @override
  void didUpdateWidget(covariant AppShell oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (oldWidget.uid != widget.uid) {
      _initStreams();
    }
    if (oldWidget.profile.activeThemeId != widget.profile.activeThemeId) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted) {
          context
              .read<ThemeController>()
              .syncFromProfile(widget.profile.activeThemeId);
        }
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final fs = context.read<FirestoreService>();

    return StreamBuilder<List<CategoryItem>>(
      stream: _catStream,
      builder: (_, catSnap) {
        return StreamBuilder<List<VocabCard>>(
          stream: _wordStream,
          builder: (_, wordSnap) {
            if (catSnap.hasError || wordSnap.hasError) {
              return Scaffold(
                body: Center(
                  child: Padding(
                    padding: const EdgeInsets.all(24),
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        const Icon(Icons.cloud_off_rounded, size: 48),
                        const SizedBox(height: 10),
                        const Text(
                          'ไม่สามารถโหลดข้อมูลจากคลาวด์ได้ชั่วคราว',
                          textAlign: TextAlign.center,
                          style: TextStyle(fontWeight: FontWeight.w800),
                        ),
                        const SizedBox(height: 12),
                        FilledButton.icon(
                          onPressed: () => setState(_initStreams),
                          icon: const Icon(Icons.refresh_rounded),
                          label: const Text('ลองเชื่อมต่อใหม่'),
                        ),
                      ],
                    ),
                  ),
                ),
              );
            }
            if (wordSnap.connectionState == ConnectionState.waiting &&
                !wordSnap.hasData) {
              return const Scaffold(
                body: Center(child: CircularProgressIndicator()),
              );
            }

            final categories = catSnap.data ?? const <CategoryItem>[];
            final words = wordSnap.data ?? const <VocabCard>[];
            return StreamBuilder<List<ReviewLogEntry>>(
              stream: _logStream,
              builder: (_, logSnap) {
                final logs = logSnap.data ?? const <ReviewLogEntry>[];

                return Scaffold(
                  body: IndexedStack(
                    index: _tabIndex,
                    children: [
                      UnifiedHomeScreen(
                        uid: widget.uid,
                        profile: widget.profile,
                        words: words,
                        logs: logs,
                        onSwitchTab: (i) => setState(() => _tabIndex = i),
                      ),
                      CategoriesScreen(
                        uid: widget.uid,
                        categories: categories,
                        words: words,
                        onQuickReviewCategory: (catWords) {
                          final coord = ReviewSessionCoordinator(
                            uid: widget.uid,
                            kind: SessionKind.practice,
                            mode: PracticeMode.flashcard,
                            words: catWords.take(10).toList(),
                            allPoolWords: words,
                            profile: widget.profile,
                            firestoreService: fs,
                          );
                          Navigator.of(context).push(
                            MaterialPageRoute(
                              builder: (_) =>
                                  FlashcardScreen(coordinator: coord),
                            ),
                          );
                        },
                      ),
                      ExamHubScreen(
                        uid: widget.uid,
                        profile: widget.profile,
                        words: words,
                      ),
                      ProfileSettingsScreen(
                        uid: widget.uid,
                        profile: widget.profile,
                        words: words,
                        logs: logs,
                      ),
                    ],
                  ),
                  bottomNavigationBar: NavigationBar(
                    selectedIndex: _tabIndex,
                    onDestinationSelected: (i) => setState(() => _tabIndex = i),
                    destinations: const [
                      NavigationDestination(
                        icon: Icon(Icons.home_outlined),
                        selectedIcon: Icon(Icons.home_rounded),
                        label: 'หน้าหลัก',
                      ),
                      NavigationDestination(
                        icon: Icon(Icons.book_outlined),
                        selectedIcon: Icon(Icons.book_rounded),
                        label: 'คลังคำ',
                      ),
                      NavigationDestination(
                        icon: Icon(Icons.school_outlined),
                        selectedIcon: Icon(Icons.school_rounded),
                        label: 'ฝึกฝน',
                      ),
                      NavigationDestination(
                        icon: Icon(Icons.person_outline_rounded),
                        selectedIcon: Icon(Icons.person_rounded),
                        label: 'โปรไฟล์',
                      ),
                    ],
                  ),
                );
              },
            );
          },
        );
      },
    );
  }
}
