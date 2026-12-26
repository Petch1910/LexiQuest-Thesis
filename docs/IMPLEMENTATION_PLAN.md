# LexiQuest-Thesis — Master Execution Plan (100% Self-Contained · Superpowers × Ponytail Senior Edition)

> **เอกสารนี้เป็นแผนพัฒนาฉบับสมบูรณ์แบบต่อเนื่อง (Sequential End-to-End Plan)** ออกแบบมาเพื่อให้เปิดแชทใหม่แล้วส่งต่อให้ AI Agent ลงมือพัฒนาแอปพลิเคชัน Flutter ได้ทันทีตั้งแต่ต้นจนจบโดยไม่ขาดบริบท ไม่แบ่งเป็น Part/Phase แต่เรียงลำดับการทำงานที่ขึ้นต่อกันจริง (**ลำดับที่ 1 → 16**) พร้อมเวอร์ชันเครื่องมือและแพ็กเกจที่ตรวจสอบความเข้ากันได้จริงบนเครื่องนี้แล้ว 100%

### Prompt สำหรับเปิดแชทใหม่ (ก๊อปปี้ไปวางได้เลย)
```text
ทำงานใน workspace D:\LexiQuest-Thesis โดยอ่านและปฏิบัติตามแผนฉบับเต็มใน
D:\LexiQuest-Thesis\docs\IMPLEMENTATION_PLAN.md ทีละลำดับตั้งแต่ลำดับที่ 1 ถึง 16
ให้ยึดกฎ Ponytail (.agents/rules/ponytail.md) + สเปกหน้าจอ V6.4 (docs/design/figcraft_frontend_showcase_v6.md)
และรันคำสั่งตรวจสอบจริงตามเกณฑ์ทุกจุดก่อนไปลำดับถัดไป ห้ามเดาและห้ามข้ามเทสต์
```

---

## กฎเหล็กและขอบเขตระบบ (Invariants & Scope Lock)

1. **Project Root Lock (Drive D เท่านั้น):** เขียน/แก้ไขไฟล์ทั้งหมดเฉพาะใน `D:\LexiQuest-Thesis` · ห้ามแตะหรือแก้ `C:\Users\Phet\Documents\LexiQuest` · ห้าม push ไป `Phoomxo/LexiQuest` (origin ของโปรเจกต์นี้คือ `https://github.com/Petch1910/LexiQuest-Thesis.git` branch `main`) · ห้ามลบทับโฟลเดอร์งานออกแบบเก่า `docs/design/` (`16-screen`, `V1`–`V6.4`)
2. **Application ID Lock (ห้ามเปลี่ยน):** คงค่า `applicationId = "com.example.vocab_learning_app"` และ `namespace = "com.example.vocab_learning_app"` ไว้ให้ตรงกับ `android/app/google-services.json` (Firebase Project `vocab-learning-app-219ef`) — เปลี่ยนเฉพาะชื่อแสดงผลเป็น `android:label="LexiQuest"`
3. **ขอบเขตงานวิจัยปริญญาตรี มจพ. (Zero Master's-Level Bloat):** โฟกัสเฉพาะ **การเรียนรู้และจดจำคำศัพท์ภาษาอังกฤษ (FSRS 5-Level) + ระบบแรงจูงใจ (ARCS × SDT)** ครบ 24 หน้าจอตาม `docs/design/figcraft_frontend_showcase_v6.md` · **ห้ามเพิ่ม** AI Camera/OCR, AI Chat Tutor/Avatar, Pet-Care Simulation, หรือ Online PvP
4. **วินัย Ponytail Senior Dev (`D:\LexiQuest-Thesis\.agents\rules\ponytail.md`):**
   - **ห้ามใช้ 4-Layer Clean Architecture Ceremony** (ไม่สร้าง `AbstractRepository`/`RepoImpl`/`UseCase`/`DTO`/`Mapper` ที่มี 1 implementation ต่อ 1 interface)
   - ใช้โครงสร้าง **Flat Feature-First 3 โฟลเดอร์บางๆ (`lib/core/`, `lib/data/`, `lib/features/`)** เป้าหมายรวมทั้งระบบ **~35–42 ไฟล์**
   - ใช้ Platform Built-in และแพ็กเกจชุมชนที่พิสูจน์แล้วก่อนเขียนเองเสมอ
   - **Never Cut (ห้ามลดทอนเด็ดขาด):** Thai PDPA มาตรา 20 (`<20` แยกส่วนผู้ปกครอง + ลบบัญชีถาวร), `user.reload()` + คูลดาวน์ `60s`, Pre/Post-test Server Timestamp Lock + Assessment Isolation, Online-Only Atomic `runTransaction` Shop + Dual-Currency, Soft-Delete `6s` Undo + Fresh-UUID Tombstone Wins, WCAG 2.1 ทั้ง 6 ธีม, และ Unit/Widget Tests จริง
5. **เครื่องมือประหยัด Context & ขอบเขต REA:**
   - ระหว่างเขียน/แก้โค้ด Dart ให้ใช้ `godkiller-mcp` (`gk_code`, `gk_scan`, `gk_verify`) เพื่ออ่านเฉพาะสัญลักษณ์ที่ต้องแก้ และรัน `/ponytail-review` เมื่อจบแต่ละหมวดงาน
   - **REA (`reverse-engineer-anything`):** ไม่ใช้กับซอร์สโค้ด Dart ที่มีอยู่แล้ว ให้ใช้เฉพาะใน **ลำดับที่ 16** เพื่อตรวจสอบไฟล์ `.apk` ที่บิลด์จริง (`open_binary` / `inspect_android_package`) ยืนยันว่าไม่มี Secret/ngrok รั่วและ Permission สะอาด

---

## ตารางเวอร์ชันเครื่องมือและแพ็กเกจที่ตรวจสอบแล้ว 100% (Verified Toolchain & pub.dev Matrix)

> ตรวจสอบจริงกับเครื่องพัฒนา (`Flutter 3.44.7` / `Dart 3.12.2` / `Android SDK 36.1.0` / `Android Studio JBR OpenJDK 21.0.10`) และเช็ก `environment.sdk` + dependency constraint จาก `pub.dev` ครบทุกตัวแล้ว **ไม่มี version solver conflict**

### A. SDK & Android Build Toolchain (Mainstream Stable สำหรับ Flutter 3.44.7 + JDK 21)
| เครื่องมือ / คอนฟิก | ค่าเดิมใน Repo (เก่า) | ค่าที่อัปเดต (Verified Mainstream Stable) | ตำแหน่งไฟล์ |
| :--- | :--- | :--- | :--- |
| **Flutter / Dart SDK** | `sdk: '>=2.19.0 <3.0.0'` | **`sdk: '>=3.12.0 <4.0.0'`** (ตรงกับ Dart `3.12.2`) | `pubspec.yaml` |
| **Gradle Wrapper** | `gradle-8.3-all.zip` | **`gradle-8.11.1-all.zip`** (เสถียรกับ JDK 21 + AGP 8.7) | `android/gradle/wrapper/gradle-wrapper.properties` |
| **Android Gradle Plugin (AGP)** | `8.1.0` | **`8.7.3`** | `android/settings.gradle` |
| **Kotlin Android Plugin** | `1.8.22` | **`2.1.0`** | `android/settings.gradle` |
| **Google Services Plugin** | `4.4.2` | **`4.4.2`** (คงไว้ เสถียรแล้ว) | `android/build.gradle` |
| **Java / Kotlin Target** | `JavaVersion.VERSION_1_8` / `1.8` | **`JavaVersion.VERSION_17`** / `jvmTarget = '17'` | `android/app/build.gradle` |
| **Core Library Desugaring** | ไม่มี | `coreLibraryDesugaringEnabled true` + **`com.android.tools:desugar_jdk_libs:2.1.5`** | `android/app/build.gradle` |
| **Android SDK Levels** | `minSdk 23`, `targetSdk 33` | `minSdk = 23`, **`targetSdk = flutter.targetSdkVersion`**, `compileSdk = flutter.compileSdkVersion` | `android/app/build.gradle` |
| **Jetifier Flag** | `android.enableJetifier=true` | **ลบบรรทัดนี้ทิ้ง** (deprecated ใน AGP 8.7+) | `android/gradle.properties` |

### B. `pubspec.yaml` Dependencies (ตัดของเก่าทิ้ง · ใช้ชุดที่พิสูจน์แล้ว)
- **ลบออกถาวร:** `supabase_flutter`, `mailer`, `flutter_speed_dial`, `fluttertoast`, `cached_network_image`, `image_picker`, `firebase_storage`
- **ติดตั้ง/อัปเกรดเป็นเวอร์ชันที่เข้ากันได้ 100% กับ Dart 3.12.2:**
```yaml
environment:
  sdk: '>=3.12.0 <4.0.0'

dependencies:
  flutter:
    sdk: flutter
  cupertino_icons: ^1.0.8
  firebase_core: ^5.3.0
  firebase_auth: ^7.2.0
  cloud_firestore: ^7.3.0
  provider: ^6.1.6
  google_fonts: ^8.2.1              # ห้ามใช้ 9.0.0 เพราะต้องการ Dart 3.13+
  fsrs: ^2.0.1                      # Official open-spaced-repetition Pure Dart FSRS
  connectivity_plus: ^7.3.2
  speech_to_text: ^7.5.0
  flutter_tts: ^4.2.5
  fl_chart: ^1.3.2
  http: ^1.7.0
  shared_preferences: ^2.5.6
  file_picker: ^13.6.3
  confetti: ^0.8.0
  csv: ^9.0.0
  uuid: ^4.7.0
  flutter_local_notifications: ^23.2.0
  timezone: ^0.11.2
  url_launcher: ^6.3.3
  share_plus: ^13.3.1

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^6.0.0
  fake_cloud_firestore: ^4.5.0      # แมตช์กับ cloud_firestore ^7.x 100%
  firebase_auth_mocks: ^0.16.0      # แมตช์กับ firebase_auth ^7.x 100%
```

---

## สเปกแกนกลางที่ล็อกไว้ครบถ้วน (ห้ามเปลี่ยนค่า)

### 1. Color Token Matrix ครบทั้ง 6 ธีม (WCAG 2.1 Verified ทางคณิตศาสตร์ 100%)
เกณฑ์บังคับ: `Ink ≥ 7.0:1 (AAA)`, `Muted Ink / CTA / Status ≥ 4.5:1 (AA)`, `Memory Bars L1–L5 ≥ 3.0:1 (UI)` บนทั้ง Canvas และ Surface

| Token | **ฟรี: Lumina Daylight** | **ฟรี: Deep Focus** | **ฟรี: Warm Paper** | **ร้านค้า: Midnight Aurora** | **ร้านค้า: Sakura Study** | **ร้านค้า: Matcha Zen** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Canvas / Surface** | `#F6F7FB` / `#FFFFFF` | `#F4F5F7` / `#FFFFFF` | `#FAF6EE` / `#FFFDF8` | `#0F172A` / `#1E293B` | `#FDF2F8` / `#FFFFFF` | `#F0FDF4` / `#FFFFFF` |
| **Ink / Muted Ink** | `#111827` / `#475569` | `#111827` / `#374151` | `#292524` / `#57534E` | `#F8FAFC` / `#CBD5E1` | `#1F2937` / `#4B5563` | `#14532D` / `#374151` |
| **Primary CTA (Bg/Fg)** | `#4F46E5` / `#FFFFFF` | `#1F2937` / `#FFFFFF` | `#4338CA` / `#FFFFFF` | `#818CF8` / `#0F172A` | `#BE185D` / `#FFFFFF` | `#047857` / `#FFFFFF` |
| **Correct (Fg/Bg)** | `#047857` / `#ECFDF5` | `#047857` / `#ECFDF5` | `#065F46` / `#ECFDF5` | `#6EE7B7` / `#064E3B` | `#047857` / `#ECFDF5` | `#065F46` / `#DCFCE7` |
| **Error (Fg/Bg)** | `#BE123C` / `#FFF1F2` | `#BE123C` / `#FFF1F2` | `#9F1239` / `#FFF1F2` | `#FDA4AF` / `#4C0519` | `#BE123C` / `#FFF1F2` | `#BE123C` / `#FFF1F2` |
| **Warning (Fg/Bg)** | `#92400E` / `#FEF3C7` | `#92400E` / `#FEF3C7` | `#92400E` / `#FEF3C7` | `#FDE68A` / `#451A03` | `#92400E` / `#FEF3C7` | `#92400E` / `#FEF3C7` |
| **Memory L1 / L2** | `#64748B` / `#E11D48` | `#6B7280` / `#4B5563` | `#78716C` / `#BE123C` | `#94A3B8` / `#FB7185` | `#64748B` / `#BE123C` | `#64748B` / `#BE123C` |
| **Memory L3 / L4 / L5** | `#B45309`/`#4F46E5`/`#059669` | `#4338CA`/`#3730A3`/`#047857` | `#B45309`/`#4338CA`/`#047857` | `#FBBF24`/`#818CF8`/`#34D399` | `#B45309`/`#9D174D`/`#047857` | `#B45309`/`#15803D`/`#047857` |

### 2. Unified Firestore Schema (`users/{uid}` Single Source of Truth)
ยุบความซ้ำซ้อนของ `users` vs `state` ปี 2024 ให้เหลือรากเดียวใต้ `users/{uid}` (และรองรับการย้ายค่า `state/{uid}.totalPoints` อัตโนมัติครั้งเดียวแบบ idempotent สำหรับบัญชีเก่าโดยไม่ลบของเดิม):
```text
users/{uid}
  ├── displayName, email, age, isMinor (age < 20)
  ├── pdpaConsent: { accepted, acceptedAt, guardianName?, guardianRelation?, guardianContact?, guardianVerified }
  ├── onboardingDone, dailyGoal (10|20|30), ttsAccent ("en-US"|"en-GB"), reminderTime ("20:00"),
  │   quietHoursEnabled (true), quietStart ("22:00"), quietEnd ("07:00")
  ├── activeThemeId ("lumina_daylight"|"deep_focus"|"warm_paper"|"midnight_aurora"|"sakura_study"|"matcha_zen")
  ├── equippedLexiOutfit ("default"|...), streakDays, lastStudyDate, xp, level
  ├── cumulativeScore (IMMUTABLE — เพิ่มได้อย่างเดียวสำหรับงานวิจัย ห้ามหัก!)
  ├── spendablePoints (หักผ่าน runTransaction ในร้านค้าเท่านั้น)
  ├── preTestCompletedAt (ServerTimestamp?), preTestScore?, postTestCompletedAt?, postTestScore?
  ├── bestSessionSeconds?, migratedFrom2024 (bool), updatedAt (ServerTimestamp)
  ├── categories/{catId}                 # name, iconKey, colorHex, createdAt, deletedAt?
  ├── words/{uuid}                       # Fresh UUID v4 เสมอเมื่อเพิ่ม/เพิ่มซ้ำ · deletedAt? (Tombstone Wins!)
  │     └── term, meaningTh, ipa, pos, exampleEn, exampleTh, categoryId, isPinned,
  │         fsrsCard (Map จาก package:fsrs), memoryLevel (1..5), wrongCount, createdAt, updatedAt, deletedAt?
  ├── review_logs/{logId}                # Append-Only (wordId, mode, rating 1..4, isCorrect, durationMs, reviewedAt)
  ├── assessments/{pre_test|post_test}   # Isolated 100% — ไม่เขียนลง words/fsrs หรือ review_logs
  ├── inventory/{itemId}                 # Server Ledger กันซื้อซ้ำ (itemId, category, cost, purchasedAt ServerTimestamp)
  ├── quests/{yyyy-MM-dd}                # dailyCounters + claimedIds (Idempotent Claim)
  └── telemetry/{eventId}                # เขียนเฉพาะเมื่อ pdpaConsent.accepted == true (และ guardianVerified ถ้า age < 20)
```

### 3. โครงสร้างไฟล์เป้าหมาย (Flat Feature-First ~38 ไฟล์)
```text
D:\LexiQuest-Thesis\
├── assets/data/starter_a1.json
├── firestore.rules
├── lib/
│   ├── main.dart
│   ├── core/
│   │   ├── theme/app_theme.dart
│   │   ├── fsrs/fsrs_helper.dart
│   │   ├── utils/text_matching.dart
│   │   ├── utils/csv_vocab_codec.dart
│   │   └── widgets/shared_widgets.dart  # SyncPill, MemoryGauge (20-bar), LexiMascot, AppCard
│   ├── data/
│   │   ├── models.dart
│   │   ├── auth_service.dart
│   │   ├── firestore_service.dart
│   │   ├── sync_controller.dart
│   │   ├── speech_service.dart
│   │   └── reminder_service.dart
│   └── features/
│       ├── auth/                        # login_screen (01), register_screen (02), auth_recovery_screen (03), onboarding_screen (04)
│       ├── home/                        # app_shell, unified_home_screen (05), home_empty_state (06)
│       ├── vocab/                       # categories_screen (07), vocab_list_screen (08), word_detail_screen (09), import_vocab_screen (10)
│       ├── practice/                    # review_session_coordinator, exam_hub_screen (11), speak_practice_screen (12),
│       │                                # flashcard_screen (13), meaning_quiz_screen (14), audio_dictation_screen (15),
│       │                                # matching_pairs_screen (16), sentence_builder_screen (17), celebration_score_screen (18)
│       └── motivation/                  # analytics_screen (19), quests_badges_screen (20), reward_shop_screen (21),
│                                        # theme_preview_screen (22), profile_settings_screen (23), profile_reminder_modal (24)
└── test/
    ├── core/                            # wcag_contrast_test, fsrs_helper_test, text_matching_test, csv_codec_test
    ├── data/                            # auth_pdpa_test, sync_tombstone_test, shop_transaction_test, assessment_isolation_test
    └── features/                        # review_coordinator_test, home_360x800_test, practice_modes_widget_test
```

---

## แผนปฏิบัติการเรียงลำดับตั้งแต่ต้นจนจบ (Sequential Execution Steps 1 → 16)

> ปฏิบัติตามลำดับ 1 ถึง 16 ต่อเนื่องกัน ห้ามข้ามลำดับ และรันคำสั่งตรวจสอบที่ระบุไว้ทันทีเมื่อทำแต่ละช่วงเสร็จ

### ลำดับที่ 1 — ทำความสะอาด Repo และอัปเกรด Toolchain / `pubspec.yaml` / Android Config
1. ลบไฟล์ขยะปี 2024 ที่ไม่ได้ใช้: `lib/add_default_categories.js`, `package.json`, `package-lock.json`, `node_modules/`, `lib/img/img1.webp`, `lib/utils/index.dart`, `lib/widgets/index.dart`, `v`, รวมถึงไฟล์เก่าทั้งหมดใน `lib/models/`, `lib/services/`, `lib/screens/` (ที่จะถูกสร้างใหม่แบบสะอาดหมดจดในลำดับถัดไป)
2. อัปเดต `pubspec.yaml` ตามตารางเวอร์ชันด้านบน (ลบ `supabase_flutter`, `mailer`, `flutter_speed_dial`, `fluttertoast`, `cached_network_image`, `image_picker`, `firebase_storage` ออกให้หมด และเพิ่ม `assets: - assets/data/starter_a1.json`)
3. อัปเดต Android Config:
   - `android/gradle/wrapper/gradle-wrapper.properties` → `gradle-8.11.1-all.zip`
   - `android/settings.gradle` → AGP `8.7.3`, Kotlin `2.1.0`
   - `android/gradle.properties` → ลบ `android.enableJetifier=true`
   - `android/app/build.gradle` → คง `applicationId`/`namespace = "com.example.vocab_learning_app"`, อัปเกรด `JavaVersion.VERSION_17`, `jvmTarget = '17'`, `targetSdk = flutter.targetSdkVersion`, เปิด `coreLibraryDesugaringEnabled true` + เพิ่ม `coreLibraryDesugaring 'com.android.tools:desugar_jdk_libs:2.1.5'`
   - `android/app/src/main/AndroidManifest.xml` → เปลี่ยน `android:label="LexiQuest"`, ลบ `CAMERA` และ `READ_EXTERNAL_STORAGE`, เพิ่ม `POST_NOTIFICATIONS`, `RECEIVE_BOOT_COMPLETED`, และ `<queries>` สำหรับ `https`, `android.speech.RecognitionService`, `android.intent.action.TTS_SERVICE`
4. รัน `flutter pub get` (และเช็ก `flutter doctor --android-licenses` หาก build Android แจ้งเตือน) และตรวจ grep ยืนยันว่าไม่มี `supabase`, `ngrok`, `defaultPassword123`, `mailer` เหลือใน `lib/`

### ลำดับที่ 2 — สร้างคลังคำศัพท์และประโยค A1 ออฟไลน์ (`assets/data/starter_a1.json`)
1. สร้าง `assets/data/starter_a1.json` บรรจุ 3 ชุดคำ A1 สำหรับ Onboarding (`04`), Empty State (`06`), 4-Way Import (`10`), และ Sentence Builder ออฟไลน์ (`17`):
   - `Travel` (30 คำ), `Food` (25 คำ), `Daily` (25 คำ) รวม 80 คำ
   - ทุกคำต้องมี `term`, `meaningTh`, `ipa`, `pos` (`noun`/`verb`/`adj`/`adv`/`prep`), `exampleEn`, `exampleTh`, และ `sentenceTokens` (รายการคำ+POS สำหรับโหมด 17 เรียงประโยคออฟไลน์ 100%)
2. ตรวจสอบความถูกต้องของ JSON schema (ไม่มีคำซ้ำ, ไม่ว่าง, UTF-8 ถูกต้อง)

### ลำดับที่ 3 — สร้างระบบ Theme Engine ครบ 6 ธีม + เทสต์ WCAG 2.1 (`lib/core/theme/app_theme.dart`)
1. สร้าง `LexiColors extends ThemeExtension<LexiColors>` และ `AppTheme.build(String themeId)` ครอบคลุมทั้ง **6 ธีม** ตามตาราง Color Token Matrix ด้านบน (`lumina_daylight`, `deep_focus`, `warm_paper` ฟรีใน Settings `23` และ `midnight_aurora`, `sakura_study`, `matcha_zen` จากร้านค้า `21`/`22`)
2. ใช้ `google_fonts` (`Noto Sans Thai` + `Plus Jakarta Sans` หรือ `Inter` ตามความคมชัดภาษาไทย) และตั้ง flag `reduceMotion = (themeId == 'deep_focus')`
3. เขียนและรัน `test/core/wcag_contrast_test.dart` คำนวณ relative luminance & contrast ratio ทางคณิตศาสตร์ยืนยันทุกคู่สีของทั้ง 6 ธีมผ่าน WCAG 2.1 (`Ink ≥ 7.0`, `Muted/CTA/Status ≥ 4.5`, `Memory L1–L5 ≥ 3.0`)

### ลำดับที่ 4 — สร้างแกนคำนวณ Pure Dart (`fsrs_helper.dart`, `text_matching.dart`, `csv_vocab_codec.dart`) + Unit Tests
1. **`lib/core/fsrs/fsrs_helper.dart`** (หุ้ม `package:fsrs: ^2.0.1` ไม่เขียนสูตร FSRS เอง):
   - `reviewWord(VocabCard, Rating)` → คืน `(updatedCard, ReviewLogEntry)`
   - `memoryLevelFromCard(Card)` → แปลงสถานะ/stability เป็น 5 ระดับ (`L1`–`L5`, ซึ่งหน้า `09` คูณ 4 แสดงเป็นเกจ 20 ช่อง และหน้า `19` แสดง 5 แท่ง)
   - `replayLogs(List<ReviewLogEntry>)` → Deterministic FSRS replay จาก Append-Only logs
   - `isGoldenTime(Card, DateTime now)` → ตรวจ `due <= now` หรือ `retrievability` อยู่ในช่วง `0.75..0.90`
2. **`lib/core/utils/text_matching.dart`:**
   - `evaluateWordMatch(String target, String recognized, List<String> alternates)` สำหรับหน้า `12`: `distance == 0` → `exact`, `Levenshtein ≤ 1` (คำ ≤5 ตัว) หรือ `≤ 2` (คำ ≥6 ตัว) หรือพบใน `alternates` → `close`, อื่นๆ → `retry`
   - `alignCharacterDiff(String target, String typed)` สำหรับหน้า `15`: ใช้ **LCS / Levenshtein Alignment Diff** คืน token list (`match`, `missing`, `extra`, `wrong`) เพื่อไม่ให้พิมพ์ตก 1 ตัว (`aiport`) แล้วแดงลามทุกตัวหลัง
3. **`lib/core/utils/csv_vocab_codec.dart`:**
   - ใช้ `package:csv` + `utf8.decode(bytes, allowMalformed: false)` แจ้ง error ชัดเมื่อไฟล์ไม่ใช่ UTF-8 หรือแถวเสีย, กันคำซ้ำ (case-insensitive trimmed), และสร้าง Personal CSV Export สำหรับหน้า `23`
4. เขียนและรัน `flutter test test/core/` ให้ผ่าน 100%

### ลำดับที่ 5 — สร้าง Data Models, Services & Shared Widgets (`lib/data/*`, `lib/core/widgets/shared_widgets.dart`)
1. **`lib/data/models.dart`:** Data classes ที่กระชับพร้อม `fromMap`/`toMap` สำหรับ `UserProfile`, `PdpaConsent`, `CategoryItem`, `VocabCard`, `ReviewLogEntry`, `ShopItem`, `QuestDay`
2. **`lib/data/auth_service.dart`:** รับ `FirebaseAuth` + `FirebaseFirestore` ผ่าน Constructor (เพื่อเทสต์ด้วย `firebase_auth_mocks` + `fake_cloud_firestore`):
   - `signIn`, `register` (เขียน `users/{uid}` + `pdpaConsent` + ตรวจย้ายแต้มเก่า `state/{uid}` แบบ idempotent ครั้งเดียว)
   - `sendEmailVerification()`, `sendPasswordResetEmail()`, `reloadAndCheckVerified()` (เรียก `await user.reload()` จริง)
   - `deleteAccountAndWithdrawConsent()` (ลบ subcollections ทั้งหมดใต้ `users/{uid}`, ลบ `users/{uid}`, และเรียก `user.delete()` พร้อมจับ `requires-recent-login` ให้ผู้ใช้ยืนยันรหัสผ่านใหม่)
3. **`lib/data/firestore_service.dart`:** รับ `FirebaseFirestore` ผ่าน Constructor:
   - เปิด Firestore Offline Persistence (default บน mobile)
   - CRUD หมวดหมู่/คำศัพท์: ทุกการเพิ่ม/เพิ่มคำซ้ำต้องสร้าง `const Uuid().v4()` ใหม่เสมอ + Query กรอง `deletedAt == null` (**Tombstone Wins** โดยไม่ต้องมีฟิลด์ `revision`)
   - `softDeleteWordsWithUndo(...)` (Delay 6 วินาทีก่อน commit `deletedAt: FieldValue.serverTimestamp()`, กด Undo ยกเลิก Timer ได้ 100%)
   - `purchaseShopItemAtomic(...)` (ตรวจออนไลน์ก่อน + `runTransaction` เช็ก `spendablePoints >= cost` และ `!inventory.exists` แล้วหักเฉพาะ `spendablePoints` ห้ามแตะ `cumulativeScore`)
   - `claimQuestRewardAtomic(...)` (Idempotent Claim เช็ก `!claimedIds.contains(questId)`)
   - `recordAssessment(...)` & `canTakePostTest(DateTime serverNow)` (แยกขาดจาก FSRS/คลินิก, ล็อก Post-test 168 ชม. อิง `FieldValue.serverTimestamp()`)
4. **`lib/data/sync_controller.dart`:** รวม `connectivity_plus` + `snapshots(includeMetadataChanges: true)` (`metadata.hasPendingWrites`) เป็น 4 สถานะ (`synced`, `syncing`, `offlinePending`, `error`)
5. **`lib/data/speech_service.dart`:** หุ้ม `flutter_tts` (`en-US`, `en-GB`, ความเร็ว `0.8x`/`1.0x`, fallback `en` อัตโนมัติ) + `speech_to_text` (`pauseFor: Duration(seconds: 3)`, เช็ก availability/mic permission สำหรับ fallback ไปหน้า `15`)
6. **`lib/data/reminder_service.dart`:** หุ้ม `flutter_local_notifications` + `timezone` ตั้งเตือนรายวัน (default `20:00`) + เคารพ Quiet Hours (`22:00–07:00`) + ขอสิทธิ์ Notification บน Android 13+
7. **`lib/core/widgets/shared_widgets.dart`:** สร้างเฉพาะ 4 คอมโพเนนต์ใช้ซ้ำจริง: `SyncPill`, `MemoryGauge20` (`5×4` ช่อง), `LexiMascot` (วาดด้วย CustomPainter/Vector สลับชุดแต่งกายตาม `equippedLexiOutfit`), และ `AppCard`
8. เขียนและรัน `flutter test test/data/` (ตรวจ PDPA `<20`/`≥20`, `reload()`, Fresh-UUID Tombstone Wins, Online-Only Atomic Shop Double-Spend & Dual-Currency, และ Assessment Isolation) ให้ผ่าน 100%

### ลำดับที่ 6 — พัฒนาโมดูล Auth & Onboarding (`01_login`, `02_register`, `03_auth_recovery`, `04_onboarding_setup`, `06_home_empty_state`)
1. **`01_login`:** ฟอร์ม Email/Password กึ่งกลางจอสมดุล, ลิงก์ `ลืมรหัสผ่าน?` → `03` (แท็บรีเซ็ต), หาก `emailVerified == false` แสดงแบนเนอร์พร้อมปุ่มลัดไป `03` (แท็บยืนยันอีเมล)
2. **`02_register`:** ฟอร์มหน้าเดียว + ช่อง **อายุ (ปี)** + **PDPA ไทย มาตรา 20:**
   - เมื่อ `age >= 20`: แสดง Checkbox ยินยอม PDPA ปกติ
   - เมื่อ `age < 20`: แสดงการ์ด **ยืนยันตัวตนและความยินยอมผู้ปกครองแยกต่างหาก** (ชื่อผู้ปกครอง, ความสัมพันธ์, เบอร์/อีเมลติดต่อ, และ Checkbox ยืนยันโดยผู้ปกครอง) ปิดปุ่มสมัครจนกว่าจะครบ
3. **`03_auth_recovery`:** 2 แท็บ (`ยืนยันอีเมล` / `รีเซ็ตรหัสผ่าน`), ตัวนับคูลดาวน์ส่งซ้ำ **`60 วินาที (01:00)`**, ปุ่ม `"ฉันแตะลิงก์แล้ว • ตรวจสอบสถานะ"` (เรียก `reloadAndCheckVerified()`), ปุ่ม `"เปิดแอปอีเมลบนเครื่อง"` (`url_launcher` พร้อมข้อความ Fallback เปิดผ่านเว็บเบราว์เซอร์ได้หากไม่มีแอปเมล)
4. **`04_onboarding_setup`:** หน้าเดียว (เป้า 10/20/30, เลือกชุด A1 จาก `starter_a1.json` แสดงผลรวมคำจริง เช่น `Travel 30 + Food 25 = 55 คำ`, เวลาเตือน) + ปุ่ม `ข้ามไปก่อน` มุมขวาบน · **Branch:** เลือก `≥1` ชุด → โหลดคำเข้าคลังแล้วไป `05`, กดข้าม/0 ชุด → ไป `06`
5. **`06_home_empty_state`:** Day-1 0 คำ · ปุ่ม 1 แตะโหลดชุด A1 30 คำ → `05` หรือ `+ เพิ่มคำเอง` → `10`

### ลำดับที่ 7 — พัฒนา App Shell และหน้าหลักวันนี้ (`app_shell.dart`, `05_unified_home`)
1. **`app_shell.dart`:** 4 แท็บหลักด้วย `IndexedStack` (`หน้าหลัก`, `คลังคำ`, `ฝึกฝน`, `โปรไฟล์`) คง State ระหว่างสลับแท็บ + `NavigationBar` สไตล์สะอาดเข้ากับทั้ง 6 ธีม
2. **`05_unified_home`:**
   - Top bar แสดงชื่อผู้ใช้ + `SyncPill` 4 สถานะ + สตรีค
   - **1 Hero CTA เด่นสุดเหนือพับจอ `360×800`** รวมสถานะช่วงเวลาทอง (Golden Time) + ปุ่ม `"เริ่มทบทวนด่วน ~N นาที · K คำ"` คำนวณจากคำที่ถึงรอบทวนจริง
   - การ์ดคำแนะนำวันนี้ (ไม่แย่ง CTA หลัก), 2×2 Bento ลิงก์ครบทุกฟีเจอร์ (คลังคำ, โหมดฝึก, สถิติ 28 วัน, ร้านค้า/ภารกิจ)
   - กรณีลบคำจนหมด (0 คำ) สลับแสดง `06_home_empty_state` อัตโนมัติ
3. เขียนและรัน `flutter test test/features/home_360x800_test.dart` จำลอง viewport **`360×800`** ยืนยันว่า Hero CTA อยู่เหนือพับจอ (`bottom <= 800`) และไม่มี `RenderFlex overflow`

### ลำดับที่ 8 — พัฒนาโมดูลคลังคำศัพท์ครบวงจร (`07_categories_and_modal`, `08_vocab_list`, `09_word_detail`, `10_4way_import`)
1. **`07_categories_and_modal`:** รายการหมวดหมู่พร้อมวงแหวน % ความจำจริงจาก FSRS, ปุ่มลัดทวนด่วน + Bottom Sheet สร้าง/แก้ไขหมวด (ชื่อ, ไอคอน, สี) กันชื่อซ้ำ/ว่าง + ยืนยันก่อนลบ
2. **`08_vocab_list`:** **ช่องค้นหาด้านบนสุด** (ค้นหาทั้งไทย/อังกฤษ ไม่ชน Bulk Bar และคีย์บอร์ด), ฟิลเตอร์ 1 แตะ (ทั้งหมด / ปักหมุด / ต้องทวน), Search Empty State, โหมดเลือกหลายคำ (แถบ Bulk Action โผล่ด้านล่างเฉพาะตอนเลือก) + Confirmation Dialog + **Soft-Delete 6 วินาที Undo** (`ScaffoldMessenger.showSnackBar`)
3. **`09_word_detail`:** คำศัพท์, IPA, ปุ่มเสียง US / UK / 0.8x (`speech_service`), ปักหมุด `★`, **เกจ 20 ช่อง (`5×4`)**, แก้ไขคำศัพท์, และปุ่มเปิด Longdo Dictionary (`url_launcher` — ปิดปุ่มพร้อมแจ้งเตือนเมื่อออฟไลน์)
4. **`10_4way_import`:** 4 แท็บในหน้าเดียว: (1) พิมพ์เพิ่มเอง (2) นำเข้า CSV/JSON (`file_picker` + `csv_vocab_codec` Preview + กันซ้ำ + แจ้ง error UTF-8) (3) ดึง API Dictionary (`api.dictionaryapi.dev` 1–50 คำ, ปิดแท็บเมื่อออฟไลน์) (4) ชุดคำ A1 ออฟไลน์ (`starter_a1.json`)

### ลำดับที่ 9 — สร้าง `ReviewSessionCoordinator` และหน้า `11_exam_hub`
1. **`lib/features/practice/review_session_coordinator.dart` (`ChangeNotifier`):**
   - ตัวเดียวคุมทั้ง 6 โหมดฝึก + คลินิกซ่อมคำผิด + Pre-test + Post-test
   - **Single-Commit Guard (`bool _committed = false`):** กันบันทึกคะแนน/FSRS ซ้ำ 100% เมื่อหน้าสรุปผล rebuild
   - **Strict Assessment Isolation (`SessionKind.practice | preTest | postTest`):** โหมด `preTest`/`postTest` **ไม่** อัปเดต FSRS, **ไม่** แสดงเฉลย, **ไม่** ส่งคำผิดเข้าคลินิก, บันทึกเฉพาะ `assessments/{kind}` และอัปเดต `preTestCompletedAt = FieldValue.serverTimestamp()`
   - คำนวณคอมโบ `x1.5`, จับเวลาจริงด้วย `Stopwatch`, เก็บ `wrongWords` สำหรับปุ่มซ่อมคำผิดทันทีในหน้า `18`
2. **`11_exam_hub`:**
   - การ์ด 6 โหมดฝึก + โหมดผสม 4 ทักษะ + คลินิกซ่อมคำผิด (แสดงจำนวนคำที่ต้องซ่อมจริง)
   - การ์ด **Pre-test / Post-test:** Pre-test บังคับ Confirmation Dialog ("ทำได้ครั้งเดียว") · Post-test แสดงสถานะปลดล็อกเมื่อครบ **168 ชม. (Day 7) อิง Server Timestamp**
   - ตรวจจำนวนคำก่อนเริ่ม: หากคำในหมวด `<4 คำ` แจ้งเตือนก่อนเข้าโหมดปรนัย (`14`) หรือจับคู่ (`16`)

### ลำดับที่ 10 — พัฒนา 6 โหมดฝึกปฏิบัติ (`12`–`17`) และหน้าสรุปผล (`18_celebration_score`)
1. **`12_speak_practice`:** `speech_to_text` (`pauseFor: 3s`) + `evaluateWordMatch` (`ตรงคำ / ใกล้เคียง / ลองใหม่`) + ฟังเทียบ `0.8x`/`1.0x` + ปุ่ม `"อยู่ห้องเงียบ? สลับไปโหมดสะกดคำทันที"` → `15` + ตรวจอัตโนมัติกรณีออฟไลน์ไม่มี Speech Pack หรือ Mic Denied ถาวร (มีปุ่มไป Settings หรือสลับไป `15`)
2. **`13_flashcard`:** แฟลชการ์ดพลิก 3 มิติ (ลดแอนิเมชันเมื่อ `reduceMotion`) + **ทางไปต่อจังหวะเดียว:** `ปัดซ้าย = ลืม (Again)` / `ปัดขวา = พอได้ (Good)` หรือแตะ 1 ใน 4 ปุ่ม FSRS ไปคำถัดไปทันที (ไม่มีปุ่มล่างซ้ำซ้อน) พร้อมตัวนับ `k/N`
3. **`14_meaning_quiz`:** 4 ตัวเลือก + เฉลยบริบท + น้อง Lexi เชียร์ + คอมโบ `x1.5` + ปุ่ม **`ข้อถัดไป (k/N) →`**
4. **`15_audio_dictation`:** คลื่นเสียง + ปุ่มฟังช้า `0.8x` + **Auto-Scale / Wrap Keycap Box** รองรับคำ 12–15 ตัวอักษรบนจอ `360px` ไม่ล้นกรอบ + แสดงผลด้วย `alignCharacterDiff` (LCS) + ปุ่มตรวจลอยเหนือคีย์บอร์ด (`MediaQuery.viewInsets.bottom`) + โหมดข้ามเสียง
5. **`16_matching_pairs`:** **Instant Match** (แตะใบที่ 2 จับคู่ทันที ไม่มีปุ่มยืนยัน) + 3 หัวใจ + จับเวลา (ขั้นต่ำ 4 คำ · หัวใจหมดสรุปผลและส่งคำผิดเข้าคลินิก)
6. **`17_sentence_builder`:** แตะชิปคำแยกสีตาม POS จาก `starter_a1.json` ออฟไลน์ 100% (ไม่มี ngrok) + ปุ่มล้างประโยคเรียงใหม่
7. **`18_celebration_score`:** `confetti` + การ์ด PB คำนวณจากเวลาจริง (`เร็วขึ้น X วินาที!`) + แชร์ภาพ 9:16 (`RepaintBoundary` + `share_plus`) + ปุ่ม 1 แตะ **`ซ่อม K คำที่ตอบผิดทันที`** (ถ้าเต็ม 100% แสดงป้าย `⭐ +1`)
8. เขียนและรัน `flutter test test/features/review_coordinator_test.dart test/features/practice_modes_widget_test.dart` ให้ผ่าน 100%

### ลำดับที่ 11 — พัฒนาโมดูลวิเคราะห์ผลและแรงจูงใจ (`19_analytics`, `20_quests_badges`)
1. **`19_analytics`:** `fl_chart` (`^1.3.2`) แสดง KPI 3 ค่า (ความแม่นยำ, คำที่จำได้, เวลาเฉลี่ย), กราฟแท่ง 5 ระดับความจำ (`L1–L5` สีตรงตาม Theme Token ปัจจุบัน), กราฟฝึก 7 วัน, ปฏิทิน Heatmap 28 วัน, และข้อความโค้ชชิ่งอัตโนมัติ (มี Empty State วันแรกชวนเริ่มฝึก)
2. **`20_quests_badges`:** แถบ Lv/XP, 3 ภารกิจรายวัน (อัปเดตจริงจาก `review_logs`/`quests`), 4 เหรียญเกียรติยศ, และกดรับรางวัลแบบ **Idempotent Claim** กันกดรับซ้ำ

### ลำดับที่ 12 — พัฒนาร้านค้ารางวัลและตัวอย่างธีม (`21_reward_shop`, `22_theme_preview`)
1. **`21_reward_shop`:** ครบ **5 ฟิลเตอร์ (`ทั้งหมด · ธีม · ชุด Lexi · ตัวช่วย · เกียรติยศ`)** · แสดง Dual-Currency ชัดเจน (`แต้มใช้แลก` แยกจาก `คะแนนสะสมวิจัย`) · ปุ่มแลกเรียก `purchaseShopItemAtomic` (**Online-Only**; เมื่อออฟไลน์ปิดปุ่มพร้อมแจ้ง `"ต้องเชื่อมต่ออินเทอร์เน็ตเพื่อแลกรางวัล"`, แต้มไม่พอ Disable, มีแล้วแสดงปุ่ม `"ใช้งานอยู่ / สวมใส่"`)
2. **`22_theme_preview`:** สวิตช์ลองสด **3 ธีมร้านค้า (`Midnight Aurora`, `Sakura Study`, `Matcha Zen`)** พร้อมป้ายแจ้งชัดว่า `Lumina Daylight / Warm Paper / Deep Focus` ใช้ฟรีในหน้า `23` และปุ่มกลับ `Lumina Daylight` ตลอดเวลา

### ลำดับที่ 13 — พัฒนาหน้าโปรไฟล์ ตั้งค่า แจ้งเตือน และสิทธิ์ PDPA (`23_profile_settings`, `24_profile_reminder_modal`)
1. **`23_profile_settings`:** โปรไฟล์น้อง Lexi (เปลี่ยนชุดตาม `equippedLexiOutfit`), สถิติ 4 ค่า, **ตัวเลือก 3 สถานะฟรี (`Daylight | Warm Paper | Deep Focus`)**, ปุ่ม **ส่งออกสรุปส่วนตัว (CSV)** (`csv_vocab_codec` + `share_plus`), ปุ่มออกจากระบบ (เตือนก่อนหาก `hasPendingWrites == true`), และปุ่ม **ลบบัญชี / ถอนความยินยอม PDPA**
2. **`24_profile_reminder_modal`:** Bottom Sheet / Modal แก้ชื่อ, อายุ (หากเปลี่ยนเป็น `<20` อัปเดตสถานะ PDPA), สำเนียงเสียงอ่าน (`US/UK`), เป้ารายวัน (`10/20/30`), ตั้งเวลาเตือนรายวัน (`20:00`) + สวิตช์ **Quiet Hours (`22:00–07:00`)** ผ่าน `reminder_service` (ขอสิทธิ์ Android 13+), และปุ่มยืนยัน **ลบบัญชีถาวร (PDPA)** (Re-auth dialog หากติด `requires-recent-login`)

### ลำดับที่ 14 — เขียน `lib/main.dart` เชื่อมครบ 24 หน้าจอ + สร้าง `firestore.rules`
1. **`lib/main.dart` (~65 บรรทัด):** `Firebase.initializeApp()` (ไม่มี Supabase!) + `MultiProvider` (`AuthService`, `FirestoreService`, `SyncController`, `SpeechService`, `ReminderService`, `ThemeController`) + `AuthGate` (`!loggedIn → 01`, `!emailVerified → 03`, `!onboardingDone → 04`, else → `AppShell`)
2. **`firestore.rules`:** เขียนกฎความปลอดภัยระดับ Production สำหรับ Deploy ขึ้น Firebase Console:
   - อนุญาตเฉพาะ `request.auth != null && request.auth.uid == uid`
   - ป้องกันการลดค่า `cumulativeScore` (`request.resource.data.cumulativeScore >= resource.data.cumulativeScore`)
   - ป้องกันการแก้ไขเอกสาร `assessments/pre_test` ซ้ำหลังสร้างแล้ว
   - บล็อกการเขียนเข้า `telemetry` หาก `!pdpaConsent.accepted` (หรือ `age < 20 && !pdpaConsent.guardianVerified`)

### ลำดับที่ 15 — รัน Verification Suite ครบทั้งระบบ (Zero-Defect Gate)
รันคำสั่งต่อไปนี้ใน `D:\LexiQuest-Thesis` และแก้ไขจนผ่านทั้งหมด 100%:
1. `flutter analyze` → **0 errors, 0 warnings**
2. `flutter test` → **ผ่าน 100% ทุกไฟล์** (WCAG 6 ธีม, FSRS 5-Level & Replay, Levenshtein/LCS Alignment Diff, CSV UTF-8/Dedupe, PDPA `<20`/`≥20`, `reload()`, Soft-Delete 6s Undo, Fresh-UUID Tombstone Wins, Online-Only Atomic Shop & Dual-Currency, Pre/Post Isolation & 168h Lock, ReviewSessionCoordinator no-double-count, และ `360×800` Home layout)
3. `flutter build apk --debug` → **Exit 0** (ยืนยัน Gradle 8.11.1 + AGP 8.7.3 + Kotlin 2.1.0 + Desugaring 2.1.5 + Firebase BoM บิลด์ผ่านจริง)
4. รัน `gk_verify` (`bundle`) ด้วยคำสั่งจริง (`flutter analyze`, `flutter test`) เพื่อปิด Disk Gate

### ลำดับที่ 16 — Final Senior Audit (Ponytail + REA Release APK Check)
1. รัน **`/ponytail-audit`** ตรวจทั้ง `lib/` เพื่อตัด dead code, wrapper เกินจำเป็น, และตรวจ edge case สุดท้าย
2. *(Optional เมื่อมี REA MCP เชื่อมอยู่)* ใช้ **REA** (`open_binary` / `inspect_android_package`) ตรวจ `build/app/outputs/flutter-apk/app-debug.apk` ยืนยัน 3 ข้อ: (ก) ไม่มี `supabase` / `ngrok` string หลงเหลือใน binary (ข) Manifest ไม่มี `CAMERA`/`READ_EXTERNAL_STORAGE` (ค) `applicationId` ตรงกับ `com.example.vocab_learning_app`
3. ตรวจ `git status` ยืนยันไม่มีไฟล์ขยะชั่วคราว และสรุปผลทั้งหมดพร้อมหลักฐานคำสั่งรันจริงให้ผู้ใช้ก่อนตัดสินใจ Commit/Push ขึ้น `Petch1910/LexiQuest-Thesis`
