import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:vocab_learning_app/core/theme/app_theme.dart';
import 'package:vocab_learning_app/data/models.dart';

double _channel(double c) =>
    c <= 0.03928 ? c / 12.92 : math.pow((c + 0.055) / 1.055, 2.4).toDouble();

double _luminance(Color c) =>
    0.2126 * _channel(c.r) + 0.7152 * _channel(c.g) + 0.0722 * _channel(c.b);

double _contrast(Color a, Color b) {
  final la = _luminance(a);
  final lb = _luminance(b);
  return (math.max(la, lb) + 0.05) / (math.min(la, lb) + 0.05);
}

void main() {
  test('All 11 themes exist, link to shop catalog, and pass WCAG 2.1 contrast', () {
    expect(kLexiThemes.length, 11);
    expect(kLexiThemes['deep_focus']!.reduceMotion, isTrue);
    expect(kLexiThemes['lumina_daylight']!.isFree, isTrue);
    expect(kLexiThemes['warm_paper']!.isFree, isTrue);
    expect(kLexiThemes['midnight_aurora']!.isFree, isFalse);

    final paidThemes = kLexiThemes.values.where((t) => !t.isFree).toList();
    expect(paidThemes.length, 8);
    final shopThemes =
        kShopCatalog.where((i) => i.category == ShopCategory.theme).toList();
    expect(shopThemes.length, 8);
    for (final item in shopThemes) {
      expect(kLexiThemes.containsKey(item.assetKey), isTrue,
          reason: '${item.id} missing in kLexiThemes');
      expect(kLexiThemes[item.assetKey]!.isFree, isFalse,
          reason: '${item.id} should be paid shop theme');
    }

    for (final entry in kLexiThemes.entries) {
      final id = entry.key;
      final t = entry.value;

      // Ink >= 7.0:1 (AAA) on both canvas and surface
      expect(_contrast(t.ink, t.canvas), greaterThanOrEqualTo(7.0),
          reason: '$id ink/canvas');
      expect(_contrast(t.ink, t.surface), greaterThanOrEqualTo(7.0),
          reason: '$id ink/surface');

      // Muted ink >= 4.5:1 (AA) on both canvas and surface
      expect(_contrast(t.mutedInk, t.canvas), greaterThanOrEqualTo(4.5),
          reason: '$id muted/canvas');
      expect(_contrast(t.mutedInk, t.surface), greaterThanOrEqualTo(4.5),
          reason: '$id muted/surface');

      // Hero banner white text >= 4.5:1 (AA) on both heroStart and heroEnd
      expect(_contrast(Colors.white, t.heroStart), greaterThanOrEqualTo(4.5),
          reason: '$id white/heroStart');
      expect(_contrast(Colors.white, t.heroEnd), greaterThanOrEqualTo(4.5),
          reason: '$id white/heroEnd');

      // Primary CTA & semantic status >= 4.5:1 (AA)
      expect(_contrast(t.onPrimary, t.primary), greaterThanOrEqualTo(4.5),
          reason: '$id primary/onPrimary');
      expect(_contrast(t.correct, t.correctBg), greaterThanOrEqualTo(4.5),
          reason: '$id correct');
      expect(_contrast(t.error, t.errorBg), greaterThanOrEqualTo(4.5),
          reason: '$id error');
      expect(_contrast(t.warning, t.warningBg), greaterThanOrEqualTo(4.5),
          reason: '$id warning');

      // Memory Bars L1-L5 >= 3.0:1 (UI) on both canvas and surface
      for (var i = 0; i < t.memoryScale.length; i++) {
        final bar = t.memoryScale[i];
        expect(_contrast(bar, t.canvas), greaterThanOrEqualTo(3.0),
            reason: '$id memL${i + 1}/canvas');
        expect(_contrast(bar, t.surface), greaterThanOrEqualTo(3.0),
            reason: '$id memL${i + 1}/surface');
      }
    }
  });
}
