# รายงานวิเคราะห์ระบบและแผนอัปเกรด (SE Gap Analysis & Upgrade Blueprint)
**โปรเจกต์:** LexiQuest — *Development of an Application for English Vocabulary Learning and Retention with a Motivational System*  
**มุมมองการวิเคราะห์:** Senior Software Engineer (SDLC / Clean Architecture / UX-UI Modernization)  
**เอกสารอ้างอิง:** `docs/thesis_2567.md` (แปลง 100% จากเล่มต้นฉบับ .docx)  
**ฐานโค้ดที่ตรวจสอบ:** `LexiQuest-Thesis` (`main` @ `b07c1c0` — 2025-03-29)

> ดูรายละเอียดฉบับเต็มและติดตามความคืบหน้าได้ในเอกสารนี้

## สรุปประเด็นหลักที่ต้องทำ

### P0 — Critical Defects (ต้องแก้ก่อน)
- แทนที่ Dead ngrok URL ใน `lib/services/SentenceService.dart` ด้วย Offline-first Sentence Generator + Loading/Error UI
- แก้ Firestore Split-Brain (`users` vs `state`) ให้เหลือ Single Source of Truth
- แก้ `Home.dart` ที่ hardcode `LinearProgressIndicator(value: 0.4)` และการ์ดหมวดหมู่ที่กดไม่ได้
- อัปเกรด `pubspec.yaml` (Dart 3 SDK), ย้าย Supabase config ออกจาก hardcoded string ใน `main.dart`, แก้ `BuildContext` across async gaps, ลบ `print()`

### P1 — Thesis Completeness (เติมให้ครบตามเล่ม 100%)
- เพิ่มฟังก์ชันแก้ไขคำศัพท์ (`UC-07-02`) และแก้ไขชื่อหมวดหมู่ (`UC-06-03`) + ค้นหาได้ทั้งไทยและอังกฤษ
- เพิ่ม Daily Streak + ดาวสะสม + สถานะ "เป็นเจ้าของแล้ว / ใช้งานอยู่" ใน `Shop_Page.dart`
- เพิ่มระบบทบทวนคำที่ตอบผิด (Lightweight Spaced Review) + กราฟสถิติ (`fl_chart`) ตามข้อเสนอแนะบทที่ 5.3

### P2 — UX/UI Modernization (2024 → 2026)
- สร้าง Unified Design System (Warm Porcelain + Indigo/Cobalt + Material 3 + Noto Sans Thai)
- เพิ่ม Frosted-glass / Scrim Overlay ในหน้า Quiz เพื่อไม่ให้ Wallpaper บังข้อความ (แก้ปัญหาภาพที่ 4-21)
- ปรับ Layout ทุกหน้าจอให้รองรับขนาดจอหลากหลาย, มี Empty/Loading/Error states ครบ และยังคงโครงสร้าง 4 แท็บหลักตรงตามเล่ม

### P3 — SE Verification & QA
- แยกชั้น State Management ด้วย `provider` (ที่มีอยู่แล้วใน `pubspec.yaml`)
- ผ่าน `flutter analyze` (0 errors/warnings), Unit/Widget Tests, และ `flutter build apk --debug`
