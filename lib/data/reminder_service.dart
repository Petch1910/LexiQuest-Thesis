import 'package:flutter/foundation.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:timezone/data/latest_10y.dart' as tz_data;
import 'package:timezone/timezone.dart' as tz;

class ReminderService {
  ReminderService({FlutterLocalNotificationsPlugin? plugin})
      : _plugin = plugin ?? FlutterLocalNotificationsPlugin();

  final FlutterLocalNotificationsPlugin _plugin;
  bool _initialized = false;
  static const int _dailyReminderId = 2001;

  Future<void> init() async {
    if (_initialized) return;
    tz_data.initializeTimeZones();
    // shortcut: Asia/Bangkok hardcoded for KMUTNB Thai cohort; upgrade to flutter_timezone for international users.
    try {
      tz.setLocalLocation(tz.getLocation('Asia/Bangkok'));
    } catch (_) {}

    const androidSettings = AndroidInitializationSettings('@mipmap/ic_launcher');
    const settings = InitializationSettings(android: androidSettings);
    try {
      await _plugin.initialize(settings: settings);
      _initialized = true;
    } catch (e) {
      debugPrint('ReminderService init skipped: $e');
    }
  }

  Future<bool> requestPermission() async {
    await init();
    final android = _plugin.resolvePlatformSpecificImplementation<
        AndroidFlutterLocalNotificationsPlugin>();
    if (android == null) return true;
    return await android.requestNotificationsPermission() ?? true;
  }

  /// Checks whether [hour]:[minute] falls inside quiet hours (supports overnight
  /// spans such as `22:00` to `07:00`).
  static bool isWithinQuietHours({
    required int hour,
    required int minute,
    String quietStart = '22:00',
    String quietEnd = '07:00',
  }) {
    final target = hour * 60 + minute;
    final start = _parseMinutes(quietStart, 22 * 60);
    final end = _parseMinutes(quietEnd, 7 * 60);
    if (start <= end) {
      return target >= start && target < end;
    }
    return target >= start || target < end;
  }

  static int _parseMinutes(String hhmm, int fallback) {
    final parts = hhmm.split(':');
    if (parts.length != 2) return fallback;
    final h = int.tryParse(parts[0]);
    final m = int.tryParse(parts[1]);
    if (h == null || m == null) return fallback;
    return h.clamp(0, 23) * 60 + m.clamp(0, 59);
  }

  /// Schedules a daily reminder. Returns a user-facing Thai note if blocked or
  /// shifted by Quiet Hours (`22:00-07:00`).
  Future<String?> scheduleDailyReminder({
    required String timeHHmm,
    required bool quietHoursEnabled,
    String quietStart = '22:00',
    String quietEnd = '07:00',
  }) async {
    await init();
    final parts = timeHHmm.split(':');
    final hour = parts.length == 2 ? (int.tryParse(parts[0]) ?? 20) : 20;
    final minute = parts.length == 2 ? (int.tryParse(parts[1]) ?? 0) : 0;

    if (quietHoursEnabled &&
        isWithinQuietHours(
          hour: hour,
          minute: minute,
          quietStart: quietStart,
          quietEnd: quietEnd,
        )) {
      await cancelReminder();
      return 'เวลา $timeHHmm อยู่ในช่วงงดรบกวน ($quietStart–$quietEnd) ระบบจึงงดแจ้งเตือนในช่วงนี้';
    }

    final now = tz.TZDateTime.now(tz.local);
    var scheduled =
        tz.TZDateTime(tz.local, now.year, now.month, now.day, hour, minute);
    if (!scheduled.isAfter(now)) {
      scheduled = scheduled.add(const Duration(days: 1));
    }

    const details = NotificationDetails(
      android: AndroidNotificationDetails(
        'lexiquest_daily_review',
        'เตือนทบทวนคำศัพท์รายวัน',
        channelDescription: 'แจ้งเตือนช่วงเวลาทองสำหรับการทบทวนคำศัพท์ FSRS',
        importance: Importance.high,
        priority: Priority.high,
      ),
    );

    try {
      await _plugin.zonedSchedule(
        id: _dailyReminderId,
        title: 'ได้เวลาทบทวนคำศัพท์กับน้อง Lexi แล้ว!',
        body: 'ใช้เวลาเพียง 3 นาที เก็บคำศัพท์เข้าความจำระยะยาวกันเลย',
        scheduledDate: scheduled,
        notificationDetails: details,
        androidScheduleMode: AndroidScheduleMode.inexactAllowWhileIdle,
        matchDateTimeComponents: DateTimeComponents.time,
      );
    } catch (e) {
      debugPrint('Reminder schedule skipped on host platform: $e');
    }
    return null;
  }

  Future<void> cancelReminder() async {
    try {
      await _plugin.cancel(id: _dailyReminderId);
    } catch (_) {}
  }
}
