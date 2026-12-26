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

  bool get isListening => _isListening;
  bool get isSttAvailable => _sttAvailable;
  String? get lastError => _lastError;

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
      await _tts.stop();
      final supported = await _tts.isLanguageAvailable(accent);
      if (supported == true) {
        await _tts.setLanguage(accent);
      } else {
        await _tts.setLanguage('en');
      }
      await _tts.setSpeechRate(rate);
      await _tts.speak(clean);
    } catch (e) {
      _lastError = e.toString();
    }
  }

  Future<void> stopSpeaking() async {
    try {
      await _tts.stop();
    } catch (_) {}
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
    unawaited(_tts.stop().catchError((_) {}));
    unawaited(_stt.stop().catchError((_) {}));
    super.dispose();
  }
}
