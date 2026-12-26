import 'dart:async';
import 'package:flutter/foundation.dart';
import 'package:flutter_tts/flutter_tts.dart';
import 'package:speech_to_text/speech_to_text.dart';

class SpeechService extends ChangeNotifier {
  final FlutterTts _tts = FlutterTts();
  final SpeechToText _stt = SpeechToText();

  bool _sttInitialized = false;
  bool _sttAvailable = false;
  bool _isListening = false;
  String? _lastError;
  final Set<Timer> _activeTimers = {};

  bool get isListening => _isListening;
  bool get isSttAvailable => _sttAvailable;
  String? get lastError => _lastError;

  Future<T> _guarded<T>(Future<T> future, Duration limit) {
    final completer = Completer<T>();
    late final Timer timer;
    timer = Timer(limit, () {
      _activeTimers.remove(timer);
      if (!completer.isCompleted) {
        completer.completeError(TimeoutException('TTS timeout', limit));
      }
    });
    _activeTimers.add(timer);
    future.then((v) {
      timer.cancel();
      _activeTimers.remove(timer);
      if (!completer.isCompleted) completer.complete(v);
    }, onError: (Object e, StackTrace st) {
      timer.cancel();
      _activeTimers.remove(timer);
      if (!completer.isCompleted) completer.completeError(e, st);
    });
    return completer.future;
  }

  /// Speaks [text] in [accent] (`en-US` / `en-GB`), automatically falling back
  /// to generic `en` if the device lacks the specific regional voice pack.
  Future<void> speak(
    String text, {
    String accent = 'en-US',
    double rate = 0.5, // ~1.0x normal TTS speed; pass 0.35 for 0.8x slow
  }) async {
    final clean = text.trim();
    if (clean.isEmpty) return;
    try {
      await _guarded(_tts.stop(), const Duration(seconds: 2));
      final supported =
          await _guarded(_tts.isLanguageAvailable(accent), const Duration(seconds: 2));
      if (supported == true) {
        await _guarded(_tts.setLanguage(accent), const Duration(seconds: 2));
      } else {
        await _guarded(_tts.setLanguage('en'), const Duration(seconds: 2));
      }
      await _guarded(_tts.setSpeechRate(rate), const Duration(seconds: 2));
      await _guarded(_tts.speak(clean), const Duration(seconds: 3));
    } catch (e) {
      _lastError = e.toString();
    }
  }

  void _cancelTimers() {
    for (final t in _activeTimers.toList()) {
      t.cancel();
    }
    _activeTimers.clear();
  }

  Future<void> stopSpeaking() async {
    _cancelTimers();
    unawaited(_tts.stop().catchError((_) {}));
  }

  Future<bool> initStt() async {
    if (_sttInitialized) return _sttAvailable;
    try {
      _sttAvailable = await _stt.initialize(
        onStatus: (status) {
          if (status == 'done' || status == 'notListening') {
            _isListening = false;
            notifyListeners();
          }
        },
        onError: (err) {
          _lastError = err.errorMsg;
          _isListening = false;
          notifyListeners();
        },
      );
      _sttInitialized = true;
    } catch (e) {
      _lastError = e.toString();
      _sttAvailable = false;
    }
    notifyListeners();
    return _sttAvailable;
  }

  Future<bool> startListening({
    required void Function(String recognized, List<String> alternates, bool isFinal)
        onResult,
    String localeId = 'en_US',
  }) async {
    final ok = await initStt();
    if (!ok) return false;
    _lastError = null;
    _isListening = true;
    notifyListeners();

    await _stt.listen(
      listenOptions: SpeechListenOptions(
        localeId: localeId,
        pauseFor: const Duration(seconds: 3),
        listenFor: const Duration(seconds: 10),
        partialResults: true,
        cancelOnError: true,
      ),
      onResult: (res) {
        final alts = res.alternates.map((a) => a.recognizedWords).toList();
        onResult(res.recognizedWords, alts, res.finalResult);
        if (res.finalResult) {
          _isListening = false;
          notifyListeners();
        }
      },
    );
    return true;
  }

  Future<void> stopListening() async {
    try {
      await _stt.stop();
    } catch (_) {}
    _isListening = false;
    notifyListeners();
  }

  @override
  void dispose() {
    _cancelTimers();
    unawaited(_tts.stop().catchError((_) {}));
    unawaited(_stt.stop().catchError((_) {}));
    super.dispose();
  }
}
