# สเปกและต้นแบบฉบับสมบูรณ์ · Version 6.4 (Final Pre-Phase-1 Lock · 24 หน้าจอ)

> **สรุปการปิดครบทุกจุดตรวจสอบ (Visual Parity ครบ 6 แถว · WCAG 2.1 ครบ 6 ธีม · Thai PDPA มาตรา 20 · Sync & Research Integrity · 100% Relative Paths):**
> 1. **WCAG 2.1 Verified ครบทั้ง 6 ธีม (`36/36 Passed`):** แยกชัดเจนระหว่าง **3 โหมดบรรยากาศฟรีในหน้าตั้งค่า `23`** (`Lumina Daylight`, `Deep Focus`, และ `Warm Paper` ใน Phase 4) กับ **3 ธีมร้านค้าใน `21`/`22`** (`Midnight Aurora`, `Sakura Study`, `Matcha Zen`) ทุกคู่สีผ่านการคำนวณทางคณิตศาสตร์ (`Ink ≥ 7.0:1`, `Muted/CTA/Status ≥ 4.5:1`, `Memory Bars L1–L5 ≥ 3.0:1`)
> 2. **Firebase Email Action Links (`03`) + `user.reload()`:** ใช้ `sendEmailVerification` / `sendPasswordResetEmail` คู่ Email/Password + คูลดาวน์ `60 วินาที (01:00)` + เรียก `user.reload()` เมื่อกดตรวจสถานะ
> 3. **Thai PDPA มาตรา 20 (`02`, `23`, `24`):** เกณฑ์บรรลุนิติภาวะไทย **`≥20 ปีบริบูรณ์`** — ในโค้ด Flutter Phase 1 (`02_register`) สำหรับผู้เยาว์ **ทุกคนที่อายุ `<20` ปี** ระบบจะเปิดส่วน **ยืนยันตัวตน/ความยินยอมผู้ปกครองแยกต่างหาก** (ไม่ให้ผู้เยาว์ติ๊กยินยอมเก็บ `telemetry/{uid}` ลำพัง) พร้อมปุ่ม **ลบบัญชีและถอนความยินยอมถาวร** ใน `23`/`24`
> 4. **Visual & UX Parity Lock ครบ 24 หน้าจอ (V6.4):** `05` 1 Hero CTA เหนือพับจอ 360×800 · `08` ช่องค้นหาอยู่ด้านบนไม่ชน Bulk Bar/คีย์บอร์ด · `11` มีการ์ด `Pre/Post-test (Post-test ล็อก 168 ชม.)` · `13` Single-Step FSRS · `14` ปุ่ม `ข้อถัดไป (2/10) →` · `15` Auto-Scale 7–15 ตัวอักษร · `16` Instant Match · `18` `เร็วขึ้น 4 วินาที! (00:45 → 00:41)` · `21` ครบ 5 ฟิลเตอร์รวม **`เกียรติยศ`** · `22` แยกชัดว่า `Warm Paper` ใช้ฟรีในตั้งค่า · `23` ตัวเลือก **3 สถานะ (`Daylight | Warm Paper | Deep Focus`)**
> 5. **Honest Offline Scope, Research Integrity & Fresh-UUID Sync:** 5 โหมดออฟไลน์ 100% + `12` Word-Level STT Fallback · Pre/Post-test อิง Server Timestamp & แยกขาดจาก FSRS/คลินิก · Shop Online-Only Atomic Transaction · Soft-Delete 6 วินาที Undo + Tombstone Wins (`deletedAt != null` ชนะเสมอสำหรับ `docId` เดิม และสร้าง **UUID `docId` ใหม่เสมอ** เมื่อเพิ่มคำซ้ำ)
> 6. **100% Portable Relative Paths & 1-to-1 PDF Parity:** รูปแกลเลอรีทั้ง 6 แถวและรายการไฟล์ทั้งหมด 10 รายการใช้ Relative Path `./` ล้วน (ไม่มี Absolute Path ของเครื่อง) และมีครบทั้ง 6 หัวข้อตรงกับไฟล์ A4 PDF

---

## 1. ตารางดัชนีหน้าจอครบทั้ง 24 หน้า (Complete 24-Screen Index)

| # | Screen ID | ชื่อหน้าจอ (TH) | โมดูล | การกระทำหลัก & เงื่อนไขเชื่อมโยง (Flow / Branch) | Edge States ที่รองรับ |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | `01_login` | เข้าสู่ระบบ | Auth | เข้าสู่ระบบ (`email/password`) → `05` (หรือ `04`) · `ลืมรหัสผ่าน?` → `03` (แท็บรีเซ็ต) · อีเมลยังไม่ยืนยัน → **ลัดไป `03` (แท็บยืนยันอีเมล)** | อีเมลผิด, รหัสผิด, ปุ่มลัดไปยืนยันอีเมล |
| **02** | `02_register` | สร้างบัญชีใหม่ | Auth | สมัครหน้าเดียว + **อายุ (ปี)** + **PDPA ไทย มาตรา 20 (`≥20 ปี`; หาก `<20` แสดงส่วนยืนยันผู้ปกครองแยกต่างหาก)** → `03` | อีเมลซ้ำ, รหัส <6 ตัว, อายุ `<20` ต้องกรอกส่วนผู้ปกครอง, ไม่ติ๊กยินยอม |
| **03** | `03_auth_recovery` | ยืนยันอีเมล & กู้รหัส | Auth | **Firebase Email Action Links** (`sendEmailVerification` / `sendPasswordResetEmail`) + คูลดาวน์ **60 วิ (`01:00`)** + กดตรวจสถานะเรียก **`user.reload()`** → `04` | ลิงก์หมดอายุ, เปิดข้ามเครื่อง, ไม่มีแอปเมล (เปิดเว็บได้) |
| **04** | `04_onboarding_setup` | ตั้งค่าวันแรก (1 หน้า) | Onboarding | เลือกเป้า (`10/20/30`), ติ๊กชุดคำ A1, เวลาเตือน · **Branch:** ติ๊ก A1 `≥1` ชุด → **`05`** · กดข้าม/ไม่ติ๊ก → **`06`** | กดข้ามโดยไม่โหลดคำศัพท์ |
| **05** | `05_unified_home` | หน้าหลักวันนี้ | Core Loop | **1 Hero CTA เด่นสุดเหนือพับจอ** (รวมช่วงเวลาทอง + `เริ่มทบทวนด่วน ~3 นาที · 7 คำ`), การ์ดคำแนะนำวันนี้ (ไม่แย่ง CTA), สตรีค 5 วัน, 2×2 Bento | **Sync Pill 4 สถานะ**, จอแคบ 360×800 เห็น Hero CTA ชัดไม่หลุดพับ |
| **06** | `06_home_empty_state` | หน้าหลักวันแรก (0 คำ) | Core Loop | โหลดชุด A1 30 คำใน 1 แตะ → `05` หรือ `+ เพิ่มคำเอง` → `10` | Day-1 0 คำ หรือหลังลบคำหมด |
| **07** | `07_categories_and_modal` | คลังหมวดหมู่ + Modal | Vocab | วงแหวน % ความจำ, ปุ่มลัดทวนด่วน + **Bottom Sheet สร้าง/แก้ไขหมวด** (ชื่อ/ไอคอน/สี) | ชื่อหมวดซ้ำ/ว่าง, ยืนยันก่อนลบหมวด |
| **08** | `08_vocab_list` | รายการคำ (เลือกกลุ่ม) | Vocab | **ช่องค้นหาด้านบน (ไม่ชน Bulk Bar/คีย์บอร์ด)**, ฟิลเตอร์ 1 แตะ, แถบเลือกหลายคำด้านล่างเฉพาะตอนเลือก | **Search Empty State** + **Confirm & Soft-Delete 6 วินาที Undo** |
| **09** | `09_word_detail` | รายละเอียดคำศัพท์ | Vocab | IPA, เสียง US/UK/0.8x (`flutter_tts` fallback `en`), ปักหมุด `★`, **เกจ 20 ช่อง (`1 ระดับ FSRS = 4 ช่อง`)**, Longdo | **Offline:** ปิดปุ่ม Longdo พร้อมแจ้งเตือน |
| **10** | `10_4way_import` | เพิ่มคำศัพท์ (4 วิธี) | Vocab | พิมพ์เอง · CSV/JSON (Preview + กันซ้ำ) · ดึง API 1–50 · ชุด A1 | **Offline:** ปิดแท็บ API · **CSV Error:** แจ้ง UTF-8/แถวเสีย |
| **11** | `11_exam_hub` | คลังแบบฝึกและทดสอบ | Practice | 6 โหมด, คลินิกซ่อมคำผิด, **Pre-test (Confirm) / Post-test (ปลดล็อก Day 7 อิง Server Timestamp · แยกขาดไม่ปน FSRS/คลินิก)**, โหมด 4 ทักษะ | คำในคลัง `<4 คำ` แจ้งก่อนเริ่มปรนัย/จับคู่ |
| **12** | `12_speak_practice` | ฝึกพูดและออกเสียง | Practice | `speech_to_text` **Word-Level Match** (`ตรงคำ / ใกล้เคียง / ลองใหม่`) + ฟังเทียบ 0.8x/1.0x | **ออฟไลน์ไม่มี Speech Pack** / **Mic Denied ถาวร** → Settings หรือสลับสะกดคำ |
| **13** | `13_flashcard` | แฟลชการ์ด 3 มิติ | Practice | **ทางไปต่อจังหวะเดียว:** `ปัดซ้าย = ลืม` / `ปัดขวา = พอได้` หรือแตะ 1 ใน 4 ปุ่ม FSRS แล้วไปคำถัดไปทันที (ตัดปุ่มซ้ำซ้อนออก) | ลดแอนิเมชันเมื่อเปิด Deep Focus |
| **14** | `14_meaning_quiz` | แบบทดสอบความหมาย | Practice | 4 ตัวเลือก + เฉลยบริบท + น้อง Lexi เชียร์ + คอมโบ x1.5 + ปุ่ม **`ข้อถัดไป (2/10) →`** | กันแต้มเบิ้ลผ่าน `ReviewSessionCoordinator` |
| **15** | `15_audio_dictation` | ฝึกฟังและสะกดคำ | Practice | คลื่นเสียง + 0.8x + **แป้น Keycap ปรับขนาด/ตัดบรรทัดอัตโนมัติ (รองรับคำ 12–15 ตัวบนจอ 360px)** + LCS/Levenshtein Alignment Diff | โหมดพิมพ์/ข้ามเสียง · ปุ่มตรวจลอยเหนือคีย์บอร์ด (`viewInsets.bottom`) |
| **16** | `16_matching_pairs` | จับคู่คำศัพท์ 3 หัวใจ | Practice | **จับคู่ทันทีเมื่อแตะใบที่ 2 (Instant Match · ตัดปุ่มยืนยันออก)** จับเวลา + หัวใจ 3 ดวง (ขั้นต่ำ 4 คำในหมวด) | หัวใจหมดสรุปผลและส่งคำผิดเข้าคลินิก |
| **17** | `17_sentence_builder` | เรียงประโยคใช้งานจริง | Practice | แตะชิปคำสี POS จากคลัง A1 ออฟไลน์ 100% (ไม่มี ngrok) | ล้างประโยคเพื่อเรียงใหม่ได้ตลอด |
| **18** | `18_celebration_score` | สรุปผล & ซ่อมคำผิด | Feedback | การ์ด PB (`00:45→00:41 · เร็วขึ้น 4 วินาที!`), แชร์ 9:16 + ปุ่ม 1 แตะ **`ซ่อม 2 คำที่ตอบผิดทันที`** | เต็ม 10/10 เปลี่ยนเป็นป้าย `⭐ +1` |
| **19** | `19_analytics` | สถิติ 28 วัน + โค้ช | Analytics | KPI 3 ค่า, **กราฟ 5 ขั้น (`×4 = เกจ 20 ช่องหน้า 09`)**, กราฟ 7 วัน, ปฏิทิน 28 วัน, โค้ชชิ่ง | วันแรกแสดง Empty Chart ชวนฝึก |
| **20** | `20_quests_badges` | ภารกิจและเหรียญรางวัล | Motivation | แถบ Lv/XP, 3 ภารกิจรายวัน, 4 เหรียญเกียรติยศ | Idempotent Claim กันกดรับซ้ำ |
| **21** | `21_reward_shop` | ร้านค้ารางวัล 4 ระดับ | Motivation | **5 ฟิลเตอร์ครบ (`ทั้งหมด · ธีม · ชุด Lexi · ตัวช่วย · เกียรติยศ ⭐`)** · **Online-Only Atomic Firestore Transaction กัน Double-Spend** | ออฟไลน์บล็อกการแลก (แจ้งต่อเน็ต), แต้มไม่พอ Disable, กันซื้อซ้ำ |
| **22** | `22_theme_preview` | ตัวอย่างธีมจากร้านค้า | Motivation | สวิตช์สลับลองสด **3 ธีมร้านค้า (`Aurora / Sakura / Matcha`)** พร้อมระบุชัดว่า `Daylight / Warm Paper / Focus` ใช้ฟรีในหน้า `23` | ปุ่มกลับ `Lumina Daylight` ตลอดเวลา |
| **23** | `23_profile_settings` | โปรไฟล์และการตั้งค่า | Settings | โปรไฟล์ Lexi, สถิติ 4 ค่า, **ตัวเลือก 3 สถานะฟรี (`Daylight \| Warm Paper \| Deep Focus`)**, **ส่งออกสรุปส่วนตัว (CSV)**, **ลบบัญชี / ถอนสิทธิ์ PDPA** | เตือนก่อน Logout หากมีคิวรอซิงก์ |
| **24** | `24_profile_reminder_modal` | แก้โปรไฟล์ & แจ้งเตือน | Settings | แก้ชื่อ/อายุ/เสียงอ่าน/เป้ารายวัน + เตือน `20:00` + งดกวน `22:00–07:00` + **ลบบัญชีถาวร (PDPA)** | ขอสิทธิ์ Notification Android 13+ |

---

## 2. อัลกอริทึม, กติกาการซิงก์, ระเบียบวิธีวิจัย & ขอบเขตออฟไลน์ที่ล็อกไว้จริง

| หัวข้อเชิงวิศวกรรม | ข้อกำหนดที่ล็อกไว้สำหรับโค้ดจริง (Zero Ambiguity) |
| :--- | :--- |
| **Firebase Auth & Reload (`03`)** | ใช้ **Firebase Email Action Links** (`sendEmailVerification` / `sendPasswordResetEmail`) คู่กับ Email/Password — เมื่อผู้ใช้แตะ `"ตรวจสอบสถานะ"` แอปเรียก `await FirebaseAuth.instance.currentUser?.reload()` แล้วตรวจ `emailVerified` ทันที คูลดาวน์ส่งซ้ำ **60 วินาที (`01:00`)** |
| **Word-Level STT Match (`12`)** | ใช้ `speech_to_text` ตรวจเทียบกับคำเป้าหมาย (lowercase/trimmed): `distance == 0` ⇒ **`ตรงคำเป้าหมาย`** · `Levenshtein ≤ 1` (คำ ≤5 ตัว) หรือ `≤ 2` (คำ ≥6 ตัว) หรือพบใน `alternates` ⇒ **`ใกล้เคียง`** · อื่นๆ ⇒ **`ลองพูดอีกครั้ง`** · รองรับ Android auto-stop ด้วย `pauseFor: Duration(seconds: 3)` และปุ่มกดพูดใหม่ |
| **Alignment Character Diff (`15`)** | ใช้ **LCS / Levenshtein Alignment Diff** (ไม่ใช่เทียบ index ต่อ index) เพื่อไม่ให้พิมพ์ตก/เกิน 1 ตัว (เช่น `aiport` / `airprot`) แล้วแดงลามทุกตัวด้านหลัง |
| **Honest Offline Scope (`12`, `09`)** | **5 โหมดฝึกเล่นออฟไลน์ได้ 100%** (`Flashcard`, `Quiz`, `Dictation`, `Matching`, `Sentence`) ส่วน **`12_speak_practice`** ต้องการอินเทอร์เน็ตหากเครื่องยังไม่ได้โหลด Offline English Speech Pack (ตรวจอัตโนมัติแล้วเสนอสลับไป `15_audio_dictation` ใน 1 แตะ) และ `flutter_tts` fallback ไปเสียง `en` มาตรฐานหากขาด US/UK locale |
| **Soft-Delete 6 วินาที Undo (`08`)** | การลบหลายคำใช้ **Confirmation Dialog + Soft-Delete (`deletedAt`) + Delayed Commit 6 วินาที** ก่อนส่งเข้า Firestore Sync Queue หากกด Undo ภายใน 6 วินาทีจะกู้ประวัติ FSRS คืนได้ครบ 100% |
| **Multi-Device Sync & Fresh-UUID Guard** | **ประวัติทบทวน (`review_logs`):** เก็บแบบ **Append-Only** แล้วคำนวณ FSRS ซ้ำแบบ Deterministic · **Tie-Breaker ลบชนทบทวน:** ยึดกติกา **Tombstone Wins** (`deletedAt != null` ชนะเสมอสำหรับ `docId` เดิม) · **กรณีลบแล้วเพิ่มคำเดิมใหม่:** ระบบสร้าง **UUID `docId` ใหม่เสมอ** เอกสารเก่าจึงไม่ถูกนำกลับมาใช้ซ้ำและไม่ต้องแบกฟิลด์ `revision` เพิ่ม · **โปรไฟล์/ตั้งค่า:** Last-Write-Wins ตาม `updatedAt` |
| **Shop Double-Spend Guard (`21`)** | การแลกรางวัลในร้านค้าเป็น **Online-Only Atomic Firestore Transaction** (`runTransaction` ตรวจ Server Ledger + `inventory/{itemId}`) — หากออฟไลน์ ปุ่มแลกจะถูกปิดพร้อมแจ้ง `"ต้องเชื่อมต่ออินเทอร์เน็ตเพื่อแลกรางวัล"` ป้องกันการแลกซ้ำข้ามเครื่อง 100% |
| **Pre-test / Post-test Protocol (`11`)** | (1) **Pre-test:** มี Confirmation Dialog ยืนยันก่อนเริ่ม (ทำได้ 1 ครั้ง) · (2) **Server Timestamp Lock:** ปลดล็อก Post-test เมื่อครบ **Day 7 (168 ชม.) อิง `FieldValue.serverTimestamp()`** เท่านั้น (ไม่ใช่นาฬิกาเครื่อง กันเลื่อนเวลาโกง) · (3) **Strict Assessment Isolation:** คะแนน/คำตอบจาก Pre/Post-test **ไม่เอาไปอัปเดต FSRS, ไม่แสดงเฉลย, และไม่ส่งคำผิดเข้าคลินิกซ่อมคำผิด** เพื่อไม่ให้ปนเปื้อนผล Post-test |
| **Thai PDPA Law (มาตรา 20 · `02`, `23`, `24`)** | เกณฑ์บรรลุนิติภาวะตาม พ.ร.บ. PDPA และ ป.พ.พ. ไทยคือ **20 ปีบริบูรณ์** — เนื่องจากงานวิจัยเก็บ `telemetry/{uid}` เพิ่มเติมจากฟังก์ชันหลัก ในโค้ด Flutter Phase 1 (`02_register`) สำหรับผู้เยาว์ **ทุกคนที่อายุ `<20` ปี** ระบบจะแสดงส่วน **ยืนยันตัวตน/ความยินยอมผู้ปกครองแยกต่างหาก** (ไม่ให้ติ๊ก Checkbox เองลำพัง) และมีปุ่ม **ลบบัญชี/ถอนความยินยอม** ใน `23`/`24` |

---

## 3. ตาราง Color Token Matrix ครบทั้ง 6 ธีม (WCAG 2.1 Verified ทางคณิตศาสตร์ 100%)

> **หมายเหตุ WCAG 2.1 (`test_v6_wcag_21_color_token_matrix_all_6_themes`):** Ink `≥ 7.0:1 (AAA)`, Muted Ink `≥ 4.5:1 (AA)`, CTA/Status `≥ 4.5:1 (AA)`, และ Memory Bars L1–L5 `≥ 3.0:1 (UI)` บนทั้ง Canvas และ Surface ครบทุกธีม (Phase 1 ทำเฉพาะ Lumina Daylight + Deep Focus; Phase 4 เพิ่ม Warm Paper ฟรีในตั้งค่า `23` + 3 ธีมร้านค้าใน `21`/`22`)

| Token | **P1 (ฟรี): Lumina Daylight** | **P1 (ฟรี): Deep Focus** | **P4 (ฟรี): Warm Paper** | **P4 (ร้านค้า): Midnight Aurora** | **P4 (ร้านค้า): Sakura Study** | **P4 (ร้านค้า): Matcha Zen** | เกณฑ์ผ่าน |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Canvas / Surface** | `#F6F7FB` / `#FFFFFF` | `#F4F5F7` / `#FFFFFF` | `#FAF6EE` / `#FFFDF8` | `#0F172A` / `#1E293B` | `#FDF2F8` / `#FFFFFF` | `#F0FDF4` / `#FFFFFF` | Base |
| **Ink (AAA) / Muted (AA)** | `#111827` / `#475569` | `#111827` / `#374151` | `#292524` / `#57534E` | `#F8FAFC` / `#CBD5E1` | `#1F2937` / `#4B5563` | `#14532D` / `#374151` | ≥7.0 / ≥4.5 |
| **Primary CTA (Bg / Text)** | `#4F46E5` / `#FFFFFF` | `#1F2937` / `#FFFFFF` | `#4338CA` / `#FFFFFF` | `#818CF8` / `#0F172A` | `#BE185D` / `#FFFFFF` | `#047857` / `#FFFFFF` | ≥ 4.5:1 AA |
| **Correct (Fg / Bg)** | `#047857` / `#ECFDF5` | `#047857` / `#ECFDF5` | `#065F46` / `#ECFDF5` | `#6EE7B7` / `#064E3B` | `#047857` / `#ECFDF5` | `#065F46` / `#DCFCE7` | ≥ 4.5:1 AA |
| **Error (Fg / Bg)** | `#BE123C` / `#FFF1F2` | `#BE123C` / `#FFF1F2` | `#9F1239` / `#FFF1F2` | `#FDA4AF` / `#4C0519` | `#BE123C` / `#FFF1F2` | `#BE123C` / `#FFF1F2` | ≥ 4.5:1 AA |
| **Warning (Fg / Bg)** | `#92400E` / `#FEF3C7` | `#92400E` / `#FEF3C7` | `#92400E` / `#FEF3C7` | `#FDE68A` / `#451A03` | `#92400E` / `#FEF3C7` | `#92400E` / `#FEF3C7` | ≥ 4.5:1 AA |
| **Memory Bar L1–L2** | `#64748B` · `#E11D48` | `#6B7280` · `#4B5563` | `#78716C` · `#BE123C` | `#94A3B8` · `#FB7185` | `#64748B` · `#BE123C` | `#64748B` · `#BE123C` | ≥ 3.0:1 UI |
| **Memory Bar L3–L5** | `#B45309`·`#4F46E5`·`#059669` | `#4338CA`·`#3730A3`·`#047857` | `#B45309`·`#4338CA`·`#047857` | `#FBBF24`·`#818CF8`·`#34D399` | `#B45309`·`#9D174D`·`#047857` | `#B45309`·`#15803D`·`#047857` | ≥ 3.0:1 UI |

---

## 4. แผนพัฒนา Flutter 4 เฟส (Scoped Verification Gates)

| เฟสการพัฒนา | ขอบเขตหน้าจอและระบบที่สร้าง | Verification Gate |
| :--- | :--- | :--- |
| **Phase 1: Core & Auth (`01–04`, `06`)** | Clean Architecture 4 ชั้น, Lumina Daylight + Deep Focus, ตัด Supabase, แก้ Split-Brain, Login / Register + Age + PDPA (`<20` แยกส่วนผู้ปกครอง) / Email Action Links 60s (`user.reload`) / Onboarding Branch | `flutter analyze` 0 error · Unit test Auth / PDPA / Branch / WCAG 2.1 ผ่าน |
| **Phase 2: Vocab, FSRS & Home (`05`, `07–10`)** | Pure Dart FSRS 5-Level (`20-bar = 5×4`), 4-State Sync Pill, Dynamic Time CTA, Category Modal, Soft-Delete 6s Undo, Offline Longdo, 4-Way Import (UTF-8), Append-Only + Fresh-UUID Sync | Unit test FSRS + Deduplication + Soft-Delete Undo + Fresh-UUID Re-Add ผ่าน 100% |
| **Phase 3: Exam Arcade & STT (`11–18`)** | `ReviewSessionCoordinator`, 5 โหมดออฟไลน์ 100% + Word-Level Speak STT (Levenshtein/alternates + Offline Pack Fallback), LCS Diff Dictation, Pre-test Confirm / Day-7 Server-Time Post-test (Isolated), ซ่อมคำผิดทันที | Widget tests ครบทุกโหมด · ไม่มี ngrok · แต้มไม่เบิ้ล · Pre/Post แยกขาด |
| **Phase 4: Analytics, Shop & PDPA (`19–24`)** | `fl_chart` 28 วัน + โค้ชชิ่ง, Quests/Badges, 5-Filter Shop (Online-Only Atomic) + Lexi Wardrobe + 3 ธีมร้านค้า + Warm Paper ฟรี (3-State Settings), Quiet Hours 22:00–07:00, Personal CSV, ลบบัญชี/ถอนสิทธิ์ PDPA | E2E + Dual-Currency + Double-Spend Guard + PDPA Delete + WCAG 6 ธีมผ่าน |

---

## 5. แกลเลอรีงานเรนเดอร์จริง V6.4 ครบทั้ง 6 แถว (100% Relative Paths `./assets/`)

### แถวที่ 1: Auth + PDPA `<20` (`02`), Firebase Email Action Links 60s (`03`) & Onboarding (`04`)
![Row 1: Screens 01–04](./assets/board24_v6_1_auth_actionlink_onboarding.png)

### แถวที่ 2: 1-Hero-CTA Home (`05`), Day-1 Empty State (`06`), Category Modal (`07`) & Top-Search Bulk Vocab List (`08`)
![Row 2: Screens 05–08](./assets/board24_v6_2_home_empty_catmodal_bulk.png)

### แถวที่ 3: Word Detail (`09`), 4-Way Import (`10`), 6-Mode Hub + Pre/Post-test (`11`) & Word-Level Speak STT (`12`)
![Row 3: Screens 09–12](./assets/board24_v6_3_detail_import_hub_speak.png)

### แถวที่ 4: Single-Step Flashcard (`13`), Lexi Quiz (`14`), Auto-Scale Alignment-Diff Dictation (`15`) & Instant-Match Pairs (`16`)
![Row 4: Screens 13–16](./assets/board24_v6_4_flashcard_quiz_dict_match.png)

### แถวที่ 5: Offline Sentence Builder (`17`), Celebration 4 วิ + Wrong-Word Fix (`18`), Analytics (`19`) & Quests (`20`)
![Row 5: Screens 17–20](./assets/board24_v6_5_sentence_pb_analytics_quests.png)

### แถวที่ 6: 5-Filter Shop รวมเกียรติยศ (`21`), 3-Shop-Theme Preview (`22`), Profile 3-Mode + PDPA (`23`) & Quiet-Hours Sheet (`24`)
![Row 6: Screens 21–24](./assets/board24_v6_6_shop_3theme_profile_reminder.png)

---

## 6. รายการไฟล์ต้นฉบับ V6.4 ทั้งหมด (10 รายการตรงกับ A4 PDF · 100% Relative Paths)

- **Printable Complete A4 PDF (V6.4 Final Pre-Phase-1 Lock):** [LexiQuest-Thesis-V6-Complete-Spec.pdf](./LexiQuest-Thesis-V6-Complete-Spec.pdf)
- **Portable Markdown Spec V6.4 (100% Relative Paths):** [figcraft_frontend_showcase_v6.md](./figcraft_frontend_showcase_v6.md)
- **Portable Gallery Assets Directory V6.4 (6 Rows):** [assets/](./assets/) (`board24_v6_1_auth_actionlink_onboarding.png` – `board24_v6_6_shop_3theme_profile_reminder.png`)
- **Interactive Clickable HTML Prototype V6.4 (24 Screens):** [LexiQuest-Thesis-24-v6-Prototype.html](./LexiQuest-Thesis-24-v6-Prototype.html)
- **Native FigCraft Blueprint V6.4 (2,540 vector nodes):** [LexiQuest-Thesis-24-v6.figcraft](./LexiQuest-Thesis-24-v6.figcraft)
- **Master High-Res PNG V6.4 (1940×5900):** [definitive-thesis-24-v6.png](./definitive-thesis-24-v6.png)
- **Master Vector SVG V6.4:** [definitive-thesis-24-v6.svg](./definitive-thesis-24-v6.svg)
- **V6.4 Blueprint Generator Script:** [build_definitive_thesis_24_v6.py](./build_definitive_thesis_24_v6.py)
- **Automated Zero-Defect + WCAG 2.1 QA Tests V6.4 (36/36 Passed):** [test_thesis_24_v6_figcraft.py](./test_thesis_24_v6_figcraft.py)
- **PDF Exporter Script V6.4:** [export_v6_pdf.py](./export_v6_pdf.py)
