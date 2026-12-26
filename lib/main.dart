import 'dart:async';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/auth_service.dart';
import 'package:vocab_learning_app/data/firestore_service.dart';
import 'package:vocab_learning_app/data/models.dart';
import 'package:vocab_learning_app/data/reminder_service.dart';
import 'package:vocab_learning_app/data/speech_service.dart';
import 'package:vocab_learning_app/data/sync_controller.dart';
import 'package:vocab_learning_app/features/auth/auth_recovery_screen.dart';
import 'package:vocab_learning_app/features/auth/login_screen.dart';
import 'package:vocab_learning_app/features/auth/onboarding_screen.dart';
import 'package:vocab_learning_app/features/home/app_shell.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  LicenseRegistry.addLicense(() async* {
    final license = await rootBundle.loadString('assets/fonts/OFL-NotoSansThai.txt');
    yield LicenseEntryWithLineBreaks(const ['NotoSansThai'], license);
  });
  await Firebase.initializeApp();

  final themeController = ThemeController();
  await themeController.loadSaved();
  final reminderService = ReminderService();
  // Defer timezone & notification channel init so first frame paints immediately
  unawaited(reminderService.init());

  runApp(LexiQuestApp(
    themeController: themeController,
    reminderService: reminderService,
  ));
}

class LexiQuestApp extends StatelessWidget {
  const LexiQuestApp({
    super.key,
    required this.themeController,
    required this.reminderService,
  });

  final ThemeController themeController;
  final ReminderService reminderService;

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider.value(value: themeController),
        Provider<AuthService>(create: (_) => AuthService()),
        Provider<FirestoreService>(
          create: (_) => FirestoreService(),
          dispose: (_, s) => s.dispose(),
        ),
        ChangeNotifierProvider<SyncController>(create: (_) => SyncController()),
        ChangeNotifierProvider<SpeechService>(create: (_) => SpeechService()),
        Provider<ReminderService>.value(value: reminderService),
      ],
      child: Consumer<ThemeController>(
        builder: (_, theme, _) => MaterialApp(
          title: 'LexiQuest',
          debugShowCheckedModeBanner: false,
          theme: AppTheme.build(theme.effectiveThemeId),
          builder: (ctx, child) => MediaQuery.withClampedTextScaling(
            maxScaleFactor: 1.3,
            child: child ?? const SizedBox.shrink(),
          ),
          home: const _AuthGate(),
        ),
      ),
    );
  }
}

class _AuthGate extends StatefulWidget {
  const _AuthGate();

  @override
  State<_AuthGate> createState() => _AuthGateState();
}

class _AuthGateState extends State<_AuthGate> {
  String? _profileUid;
  Stream<UserProfile?>? _profileStream;

  Stream<UserProfile?> _getProfileStream(FirestoreService fs, String uid) {
    if (_profileUid != uid || _profileStream == null) {
      _profileUid = uid;
      _profileStream = fs.watchProfile(uid);
    }
    return _profileStream!;
  }

  @override
  Widget build(BuildContext context) {
    final auth = context.read<AuthService>();
    final fs = context.read<FirestoreService>();

    return StreamBuilder<User?>(
      stream: auth.authStateChanges,
      builder: (_, authSnap) {
        if (authSnap.connectionState == ConnectionState.waiting) {
          return const Scaffold(
            body: Center(child: CircularProgressIndicator()),
          );
        }
        final user = authSnap.data;
        if (user == null) {
          _profileUid = null;
          _profileStream = null;
          return const LoginScreen();
        }
        if (!user.emailVerified) {
          return AuthRecoveryScreen(
            initialTab: 0,
            onVerified: () => setState(() {}),
          );
        }

        return StreamBuilder<UserProfile?>(
          stream: _getProfileStream(fs, user.uid),
          builder: (_, profSnap) {
            if (profSnap.connectionState == ConnectionState.waiting) {
              return const Scaffold(
                body: Center(child: CircularProgressIndicator()),
              );
            }
            final profile = profSnap.data;
            if (profile == null || !profile.onboardingDone) {
              return OnboardingScreen(uid: user.uid);
            }
            return AppShell(uid: user.uid, profile: profile);
          },
        );
      },
    );
  }
}
