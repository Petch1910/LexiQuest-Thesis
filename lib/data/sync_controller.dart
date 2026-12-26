import 'dart:async';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:connectivity_plus/connectivity_plus.dart';
import 'package:flutter/foundation.dart';

enum SyncStatus { synced, syncing, offlinePending, error }

class SyncController extends ChangeNotifier {
  SyncController({
    Connectivity? connectivity,
    FirebaseFirestore? firestore,
  })  : _connectivity = connectivity ?? Connectivity(),
        _db = firestore ?? FirebaseFirestore.instance;

  final Connectivity _connectivity;
  final FirebaseFirestore _db;

  StreamSubscription<List<ConnectivityResult>>? _connSub;
  StreamSubscription<DocumentSnapshot<Map<String, dynamic>>>? _metaSub;

  bool _isOnline = true;
  bool _hasPendingWrites = false;
  bool _hasError = false;

  bool get isOnline => _isOnline;
  bool get hasPendingWrites => _hasPendingWrites;

  SyncStatus get status {
    if (_hasError) return SyncStatus.error;
    if (!_isOnline) return SyncStatus.offlinePending;
    if (_hasPendingWrites) return SyncStatus.syncing;
    return SyncStatus.synced;
  }

  String get labelTh => switch (status) {
        SyncStatus.synced => 'ซิงก์แล้ว',
        SyncStatus.syncing => 'กำลังซิงก์...',
        SyncStatus.offlinePending =>
          _hasPendingWrites ? 'ออฟไลน์ · รอซิงก์' : 'โหมดออฟไลน์',
        SyncStatus.error => 'ซิงก์ขัดข้อง',
      };

  Future<void> start(String? uid) async {
    await _connSub?.cancel();
    await _metaSub?.cancel();

    try {
      final initial = await _connectivity.checkConnectivity();
      _isOnline = _anyConnected(initial);
    } catch (_) {
      _isOnline = true;
    }

    _connSub = _connectivity.onConnectivityChanged.listen((results) {
      final next = _anyConnected(results);
      if (next != _isOnline) {
        _isOnline = next;
        notifyListeners();
      }
    });

    if (uid != null && uid.isNotEmpty) {
      _metaSub = _db
          .collection('users')
          .doc(uid)
          .snapshots(includeMetadataChanges: true)
          .listen(
        (snap) {
          _hasError = false;
          final pending = snap.metadata.hasPendingWrites;
          if (pending != _hasPendingWrites) {
            _hasPendingWrites = pending;
            notifyListeners();
          }
        },
        onError: (_) {
          _hasError = true;
          notifyListeners();
        },
      );
    }
    notifyListeners();
  }

  @visibleForTesting
  void setTestState({bool? isOnline, bool? hasPendingWrites, bool? hasError}) {
    if (isOnline != null) _isOnline = isOnline;
    if (hasPendingWrites != null) _hasPendingWrites = hasPendingWrites;
    if (hasError != null) _hasError = hasError;
    notifyListeners();
  }

  bool _anyConnected(List<ConnectivityResult> results) =>
      results.any((r) => r != ConnectivityResult.none);

  @override
  void dispose() {
    _connSub?.cancel();
    _metaSub?.cancel();
    super.dispose();
  }
}
