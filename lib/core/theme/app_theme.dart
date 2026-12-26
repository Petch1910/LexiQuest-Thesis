import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class LexiColors extends ThemeExtension<LexiColors> {
  const LexiColors({
    required this.themeId,
    required this.displayName,
    required this.isFree,
    required this.brightness,
    required this.reduceMotion,
    required this.canvas,
    required this.surface,
    required this.border,
    required this.ink,
    required this.mutedInk,
    required this.primary,
    required this.onPrimary,
    required this.heroStart,
    required this.heroEnd,
    required this.correct,
    required this.correctBg,
    required this.error,
    required this.errorBg,
    required this.warning,
    required this.warningBg,
    required this.memL1,
    required this.memL2,
    required this.memL3,
    required this.memL4,
    required this.memL5,
  });

  final String themeId;
  final String displayName;
  final bool isFree;
  final Brightness brightness;
  final bool reduceMotion;
  final Color canvas;
  final Color surface;
  final Color border;
  final Color ink;
  final Color mutedInk;
  final Color primary;
  final Color onPrimary;
  final Color heroStart;
  final Color heroEnd;
  final Color correct;
  final Color correctBg;
  final Color error;
  final Color errorBg;
  final Color warning;
  final Color warningBg;
  final Color memL1;
  final Color memL2;
  final Color memL3;
  final Color memL4;
  final Color memL5;

  Color memoryColor(int level) => switch (level.clamp(1, 5)) {
        1 => memL1,
        2 => memL2,
        3 => memL3,
        4 => memL4,
        _ => memL5,
      };

  List<Color> get memoryScale => [memL1, memL2, memL3, memL4, memL5];

  @override
  LexiColors copyWith({
    String? themeId,
    String? displayName,
    bool? isFree,
    Brightness? brightness,
    bool? reduceMotion,
    Color? canvas,
    Color? surface,
    Color? border,
    Color? ink,
    Color? mutedInk,
    Color? primary,
    Color? onPrimary,
    Color? heroStart,
    Color? heroEnd,
    Color? correct,
    Color? correctBg,
    Color? error,
    Color? errorBg,
    Color? warning,
    Color? warningBg,
    Color? memL1,
    Color? memL2,
    Color? memL3,
    Color? memL4,
    Color? memL5,
  }) =>
      LexiColors(
        themeId: themeId ?? this.themeId,
        displayName: displayName ?? this.displayName,
        isFree: isFree ?? this.isFree,
        brightness: brightness ?? this.brightness,
        reduceMotion: reduceMotion ?? this.reduceMotion,
        canvas: canvas ?? this.canvas,
        surface: surface ?? this.surface,
        border: border ?? this.border,
        ink: ink ?? this.ink,
        mutedInk: mutedInk ?? this.mutedInk,
        primary: primary ?? this.primary,
        onPrimary: onPrimary ?? this.onPrimary,
        heroStart: heroStart ?? this.heroStart,
        heroEnd: heroEnd ?? this.heroEnd,
        correct: correct ?? this.correct,
        correctBg: correctBg ?? this.correctBg,
        error: error ?? this.error,
        errorBg: errorBg ?? this.errorBg,
        warning: warning ?? this.warning,
        warningBg: warningBg ?? this.warningBg,
        memL1: memL1 ?? this.memL1,
        memL2: memL2 ?? this.memL2,
        memL3: memL3 ?? this.memL3,
        memL4: memL4 ?? this.memL4,
        memL5: memL5 ?? this.memL5,
      );

  @override
  LexiColors lerp(ThemeExtension<LexiColors>? other, double t) {
    if (other is! LexiColors) return this;
    return LexiColors(
      themeId: t < 0.5 ? themeId : other.themeId,
      displayName: t < 0.5 ? displayName : other.displayName,
      isFree: t < 0.5 ? isFree : other.isFree,
      brightness: t < 0.5 ? brightness : other.brightness,
      reduceMotion: t < 0.5 ? reduceMotion : other.reduceMotion,
      canvas: Color.lerp(canvas, other.canvas, t)!,
      surface: Color.lerp(surface, other.surface, t)!,
      border: Color.lerp(border, other.border, t)!,
      ink: Color.lerp(ink, other.ink, t)!,
      mutedInk: Color.lerp(mutedInk, other.mutedInk, t)!,
      primary: Color.lerp(primary, other.primary, t)!,
      onPrimary: Color.lerp(onPrimary, other.onPrimary, t)!,
      heroStart: Color.lerp(heroStart, other.heroStart, t)!,
      heroEnd: Color.lerp(heroEnd, other.heroEnd, t)!,
      correct: Color.lerp(correct, other.correct, t)!,
      correctBg: Color.lerp(correctBg, other.correctBg, t)!,
      error: Color.lerp(error, other.error, t)!,
      errorBg: Color.lerp(errorBg, other.errorBg, t)!,
      warning: Color.lerp(warning, other.warning, t)!,
      warningBg: Color.lerp(warningBg, other.warningBg, t)!,
      memL1: Color.lerp(memL1, other.memL1, t)!,
      memL2: Color.lerp(memL2, other.memL2, t)!,
      memL3: Color.lerp(memL3, other.memL3, t)!,
      memL4: Color.lerp(memL4, other.memL4, t)!,
      memL5: Color.lerp(memL5, other.memL5, t)!,
    );
  }
}

const Map<String, LexiColors> kLexiThemes = {
  'lumina_daylight': LexiColors(
    themeId: 'lumina_daylight',
    displayName: 'Lumina Daylight',
    isFree: true,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFF6F7FB),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFE2E8F0),
    ink: Color(0xFF111827),
    mutedInk: Color(0xFF475569),
    primary: Color(0xFF4F46E5),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF1E1B4B),
    heroEnd: Color(0xFF312E81),
    correct: Color(0xFF047857),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF64748B),
    memL2: Color(0xFFE11D48),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFF4F46E5),
    memL5: Color(0xFF059669),
  ),
  'deep_focus': LexiColors(
    themeId: 'deep_focus',
    displayName: 'Deep Focus',
    isFree: true,
    brightness: Brightness.light,
    reduceMotion: true,
    canvas: Color(0xFFF4F5F7),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFD1D5DB),
    ink: Color(0xFF111827),
    mutedInk: Color(0xFF374151),
    primary: Color(0xFF1F2937),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF111827),
    heroEnd: Color(0xFF1F2937),
    correct: Color(0xFF047857),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF6B7280),
    memL2: Color(0xFF4B5563),
    memL3: Color(0xFF4338CA),
    memL4: Color(0xFF3730A3),
    memL5: Color(0xFF047857),
  ),
  'warm_paper': LexiColors(
    themeId: 'warm_paper',
    displayName: 'Warm Paper',
    isFree: true,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFFAF6EE),
    surface: Color(0xFFFFFDF8),
    border: Color(0xFFE7DFD1),
    ink: Color(0xFF292524),
    mutedInk: Color(0xFF57534E),
    primary: Color(0xFF4338CA),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF312E81),
    heroEnd: Color(0xFF4338CA),
    correct: Color(0xFF065F46),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFF9F1239),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF78716C),
    memL2: Color(0xFFBE123C),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFF4338CA),
    memL5: Color(0xFF047857),
  ),
  'midnight_aurora': LexiColors(
    themeId: 'midnight_aurora',
    displayName: 'Midnight Aurora',
    isFree: false,
    brightness: Brightness.dark,
    reduceMotion: false,
    canvas: Color(0xFF0F172A),
    surface: Color(0xFF1E293B),
    border: Color(0xFF334155),
    ink: Color(0xFFF8FAFC),
    mutedInk: Color(0xFFCBD5E1),
    primary: Color(0xFF818CF8),
    onPrimary: Color(0xFF0F172A),
    heroStart: Color(0xFF1E1B4B),
    heroEnd: Color(0xFF312E81),
    correct: Color(0xFF6EE7B7),
    correctBg: Color(0xFF064E3B),
    error: Color(0xFFFDA4AF),
    errorBg: Color(0xFF4C0519),
    warning: Color(0xFFFDE68A),
    warningBg: Color(0xFF451A03),
    memL1: Color(0xFF94A3B8),
    memL2: Color(0xFFFB7185),
    memL3: Color(0xFFFBBF24),
    memL4: Color(0xFF818CF8),
    memL5: Color(0xFF34D399),
  ),
  'sakura_study': LexiColors(
    themeId: 'sakura_study',
    displayName: 'Sakura Study',
    isFree: false,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFFDF2F8),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFFBCFE8),
    ink: Color(0xFF1F2937),
    mutedInk: Color(0xFF4B5563),
    primary: Color(0xFFBE185D),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF831843),
    heroEnd: Color(0xFFBE185D),
    correct: Color(0xFF047857),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF64748B),
    memL2: Color(0xFFBE123C),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFF9D174D),
    memL5: Color(0xFF047857),
  ),
  'matcha_zen': LexiColors(
    themeId: 'matcha_zen',
    displayName: 'Matcha Zen',
    isFree: false,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFF0FDF4),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFBBF7D0),
    ink: Color(0xFF14532D),
    mutedInk: Color(0xFF374151),
    primary: Color(0xFF047857),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF064E3B),
    heroEnd: Color(0xFF047857),
    correct: Color(0xFF065F46),
    correctBg: Color(0xFFDCFCE7),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF64748B),
    memL2: Color(0xFFBE123C),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFF15803D),
    memL5: Color(0xFF047857),
  ),
  'ocean_breeze': LexiColors(
    themeId: 'ocean_breeze',
    displayName: 'Ocean Breeze',
    isFree: false,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFF0F9FF),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFBAE6FD),
    ink: Color(0xFF0C4A6E),
    mutedInk: Color(0xFF334155),
    primary: Color(0xFF0369A1),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF0C4A6E),
    heroEnd: Color(0xFF0369A1),
    correct: Color(0xFF047857),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF475569),
    memL2: Color(0xFFBE123C),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFF0369A1),
    memL5: Color(0xFF047857),
  ),
  'sunset_amber': LexiColors(
    themeId: 'sunset_amber',
    displayName: 'Sunset Amber',
    isFree: false,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFFFF7ED),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFFED7AA),
    ink: Color(0xFF431407),
    mutedInk: Color(0xFF57534E),
    primary: Color(0xFFC2410C),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF7C2D12),
    heroEnd: Color(0xFFC2410C),
    correct: Color(0xFF047857),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF57534E),
    memL2: Color(0xFFBE123C),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFFC2410C),
    memL5: Color(0xFF047857),
  ),
  'lavender_dream': LexiColors(
    themeId: 'lavender_dream',
    displayName: 'Lavender Dream',
    isFree: false,
    brightness: Brightness.light,
    reduceMotion: false,
    canvas: Color(0xFFF5F3FF),
    surface: Color(0xFFFFFFFF),
    border: Color(0xFFDDD6FE),
    ink: Color(0xFF2E1065),
    mutedInk: Color(0xFF475569),
    primary: Color(0xFF6D28D9),
    onPrimary: Color(0xFFFFFFFF),
    heroStart: Color(0xFF3B0764),
    heroEnd: Color(0xFF6D28D9),
    correct: Color(0xFF047857),
    correctBg: Color(0xFFECFDF5),
    error: Color(0xFFBE123C),
    errorBg: Color(0xFFFFF1F2),
    warning: Color(0xFF92400E),
    warningBg: Color(0xFFFEF3C7),
    memL1: Color(0xFF475569),
    memL2: Color(0xFFBE123C),
    memL3: Color(0xFFB45309),
    memL4: Color(0xFF6D28D9),
    memL5: Color(0xFF047857),
  ),
  'cyber_slate': LexiColors(
    themeId: 'cyber_slate',
    displayName: 'Cyber Slate',
    isFree: false,
    brightness: Brightness.dark,
    reduceMotion: false,
    canvas: Color(0xFF0B1120),
    surface: Color(0xFF162032),
    border: Color(0xFF283548),
    ink: Color(0xFFF1F5F9),
    mutedInk: Color(0xFFCBD5E1),
    primary: Color(0xFF38BDF8),
    onPrimary: Color(0xFF082F49),
    heroStart: Color(0xFF082F49),
    heroEnd: Color(0xFF0E7490),
    correct: Color(0xFF6EE7B7),
    correctBg: Color(0xFF064E3B),
    error: Color(0xFFFDA4AF),
    errorBg: Color(0xFF4C0519),
    warning: Color(0xFFFDE68A),
    warningBg: Color(0xFF451A03),
    memL1: Color(0xFF94A3B8),
    memL2: Color(0xFFFB7185),
    memL3: Color(0xFFFBBF24),
    memL4: Color(0xFF38BDF8),
    memL5: Color(0xFF34D399),
  ),
  'royal_espresso': LexiColors(
    themeId: 'royal_espresso',
    displayName: 'Royal Espresso',
    isFree: false,
    brightness: Brightness.dark,
    reduceMotion: false,
    canvas: Color(0xFF1C1917),
    surface: Color(0xFF292524),
    border: Color(0xFF44403C),
    ink: Color(0xFFFAFAF9),
    mutedInk: Color(0xFFD6D3D1),
    primary: Color(0xFFFBBF24),
    onPrimary: Color(0xFF1C1917),
    heroStart: Color(0xFF292524),
    heroEnd: Color(0xFF78350F),
    correct: Color(0xFF6EE7B7),
    correctBg: Color(0xFF064E3B),
    error: Color(0xFFFDA4AF),
    errorBg: Color(0xFF4C0519),
    warning: Color(0xFFFDE68A),
    warningBg: Color(0xFF451A03),
    memL1: Color(0xFFA8A29E),
    memL2: Color(0xFFFB7185),
    memL3: Color(0xFFFBBF24),
    memL4: Color(0xFFF59E0B),
    memL5: Color(0xFF34D399),
  ),
};

extension LexiThemeContext on BuildContext {
  LexiColors get lexi =>
      Theme.of(this).extension<LexiColors>() ?? kLexiThemes['lumina_daylight']!;
}

class AppTheme {
  static LexiColors palette(String themeId) =>
      kLexiThemes[themeId] ?? kLexiThemes['lumina_daylight']!;

  static ThemeData build(String themeId) {
    final c = palette(themeId);
    final base = ThemeData(
      useMaterial3: true,
      brightness: c.brightness,
      fontFamily: 'NotoSansThai',
      scaffoldBackgroundColor: c.canvas,
      colorScheme: ColorScheme(
        brightness: c.brightness,
        primary: c.primary,
        onPrimary: c.onPrimary,
        secondary: c.correct,
        onSecondary: c.onPrimary,
        error: c.error,
        onError: c.onPrimary,
        surface: c.surface,
        onSurface: c.ink,
      ),
    );
    final textTheme = base.textTheme.apply(
      fontFamily: 'NotoSansThai',
      bodyColor: c.ink,
      displayColor: c.ink,
    );
    return base.copyWith(
      textTheme: textTheme,
      extensions: [c],
      appBarTheme: AppBarTheme(
        backgroundColor: c.canvas,
        foregroundColor: c.ink,
        elevation: 0,
        scrolledUnderElevation: 0,
        titleTextStyle: textTheme.titleMedium?.copyWith(
          fontWeight: FontWeight.w700,
          color: c.ink,
        ),
      ),
      cardTheme: CardThemeData(
        color: c.surface,
        elevation: 0,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
          side: BorderSide(color: c.border),
        ),
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: c.surface,
        contentPadding:
            const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: BorderSide(color: c.border),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: BorderSide(color: c.border),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: BorderSide(color: c.primary, width: 1.8),
        ),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          backgroundColor: c.primary,
          foregroundColor: c.onPrimary,
          minimumSize: const Size(0, 48),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(14),
          ),
          textStyle: textTheme.labelLarge?.copyWith(
            fontWeight: FontWeight.w700,
          ),
        ),
      ),
      outlinedButtonTheme: OutlinedButtonThemeData(
        style: OutlinedButton.styleFrom(
          foregroundColor: c.ink,
          side: BorderSide(color: c.border),
          minimumSize: const Size(0, 46),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(14),
          ),
        ),
      ),
      navigationBarTheme: NavigationBarThemeData(
        backgroundColor: c.surface,
        indicatorColor: c.primary.withValues(alpha: 0.14),
        iconTheme: WidgetStateProperty.resolveWith(
          (states) => IconThemeData(
            color: states.contains(WidgetState.selected)
                ? c.primary
                : c.mutedInk,
          ),
        ),
        labelTextStyle: WidgetStateProperty.resolveWith(
          (states) => textTheme.labelSmall?.copyWith(
            color: states.contains(WidgetState.selected) ? c.primary : c.ink,
            fontWeight: states.contains(WidgetState.selected)
                ? FontWeight.w800
                : FontWeight.w600,
          ),
        ),
      ),
      progressIndicatorTheme: ProgressIndicatorThemeData(
        color: c.primary,
        linearTrackColor: c.border,
      ),
      chipTheme: base.chipTheme.copyWith(
        backgroundColor: c.surface,
        selectedColor: c.primary,
        checkmarkColor: c.onPrimary,
        side: BorderSide(color: c.border),
        labelStyle: textTheme.labelMedium?.copyWith(
          color: c.ink,
          fontWeight: FontWeight.w600,
        ),
        secondaryLabelStyle: textTheme.labelMedium?.copyWith(
          color: c.onPrimary,
          fontWeight: FontWeight.w700,
        ),
      ),
      segmentedButtonTheme: SegmentedButtonThemeData(
        style: ButtonStyle(
          backgroundColor: WidgetStateProperty.resolveWith(
            (states) =>
                states.contains(WidgetState.selected) ? c.primary : c.surface,
          ),
          foregroundColor: WidgetStateProperty.resolveWith(
            (states) =>
                states.contains(WidgetState.selected) ? c.onPrimary : c.ink,
          ),
          iconColor: WidgetStateProperty.resolveWith(
            (states) =>
                states.contains(WidgetState.selected) ? c.onPrimary : c.ink,
          ),
          side: WidgetStatePropertyAll(BorderSide(color: c.border)),
        ),
      ),
    );
  }
}

class ThemeController extends ChangeNotifier {
  static const _prefKey = 'lexiquest_active_theme_id';

  String _activeThemeId = 'lumina_daylight';
  String? _previewThemeId;

  String get activeThemeId => _activeThemeId;
  String? get previewThemeId => _previewThemeId;
  String get effectiveThemeId => _previewThemeId ?? _activeThemeId;
  LexiColors get colors => AppTheme.palette(effectiveThemeId);
  bool get reduceMotion => colors.reduceMotion;

  Future<void> loadSaved() async {
    final prefs = await SharedPreferences.getInstance();
    final saved = prefs.getString(_prefKey);
    if (saved != null && kLexiThemes.containsKey(saved)) {
      _activeThemeId = saved;
      notifyListeners();
    }
  }

  Future<void> setTheme(String themeId) async {
    if (!kLexiThemes.containsKey(themeId)) return;
    _activeThemeId = themeId;
    _previewThemeId = null;
    notifyListeners();
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_prefKey, themeId);
  }

  void syncFromProfile(String themeId) {
    if (!kLexiThemes.containsKey(themeId) || _activeThemeId == themeId) return;
    _activeThemeId = themeId;
    notifyListeners();
  }

  void setPreview(String? themeId) {
    if (themeId != null && !kLexiThemes.containsKey(themeId)) return;
    _previewThemeId = themeId;
    notifyListeners();
  }

  void clearPreview() {
    if (_previewThemeId == null) return;
    _previewThemeId = null;
    notifyListeners();
  }
}
