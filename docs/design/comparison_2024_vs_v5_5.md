# เปรียบเทียบหมัดต่อหมัด: LexiQuest ปี 2024 (โค้ดจริง) vs Version 5.5 (Lumina Craft & Delight)

> [!NOTE]
> รายงานนี้วิเคราะห์จากการอ่านซอร์สโค้ดจริงของเวอร์ชันปี 2024 ใน [`lib/`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/) และเล่มปริญญานิพนธ์ [`docs/thesis_2567.md`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/thesis_2567.md) เทียบตรงกับต้นแบบล่าสุด **[Version 5.5](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v5_5.md)** เพื่อชี้ให้เห็นทั้ง **จุดที่พัฒนาขึ้นแบบก้าวกระโดด** และ **จุดที่ควรเติมเพิ่มก่อนลงมือเขียนโค้ด Flutter จริง**

---

## 1. ตารางเปรียบเทียบแบบหมัดต่อหมัด (10 มิติสำคัญ)

| มิติการเปรียบเทียบ | เวอร์ชันปี 2024 (ตรวจสอบจากโค้ดจริงใน `lib/`) | เวอร์ชัน V5.5 (Lumina Craft & Delight) | ผลลัพธ์ความเปลี่ยนแปลง |
| :--- | :--- | :--- | :--- |
| **1. ระบบสมาชิก & กู้รหัสผ่าน** | [`LoginScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/LoginScreen.dart) ใช้คำอังกฤษปนไทย (`Login/Email/Password`), **ไม่มีปุ่มลืมรหัสผ่าน**, ไม่มีปุ่มเปิดดูรหัสผ่าน; [`OTPScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/OTPScreen.dart) ชื่อ OTP แต่ไม่มีช่องกรอกรหัส และฮาร์ดโค้ด `"defaultPassword123"` ตอนส่งอีเมลซ้ำ | หน้า `01–03` ภาษาไทยธรรมชาติ 100%, มีปุ่มตาเปิดดูรหัสผ่าน, ลิงก์ **`ลืมรหัสผ่าน?`**, สมัครง่ายหน้าเดียว (`02`), และหน้ากู้รหัส/ยืนยัน (`03`) รองรับทั้ง **กล่อง OTP 6 หลัก + ลิงก์อีเมล + นับถอยหลัง 60 วิ** | อุดช่องโหว่ UX และความปลอดภัย Auth ครบทุกเส้นทาง |
| **2. หน้าหลัก (Home & Core Loop)** | [`Home.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/Home.dart) ฮาร์ดโค้ดแถบความก้าวหน้า `value: 0.4` คงที่, การ์ดหมวดหมู่ใส่ `InkWell` แต่ **ไม่มี `onTap` (กดแล้วไม่เกิดอะไรขึ้น!)**, มีแค่ปุ่มเขียวใหญ่ `เริ่มเรียนรู้` ปุ่มเดียว | หน้า `04` มี **แถบสตรีค 5 วัน**, วงแหวนเป้าหมาย 24 ขีด, **การ์ดคำศัพท์วันนี้แบบกอง 3 มิติ** (ฟังเสียง/พลิก/คัดเกรดได้ทันทีบนหน้าหลัก), การ์ดความจำปัดสลับ, ปุ่มเข้าคลังแบบฝึก 6 โหมด และ **แคปซูลช่วงเวลาทอง (`เหลือ 18 น.`)** | เปลี่ยนจากหน้าจอว่างๆ กดไม่ติด เป็น **Zero-Friction Daily Hub** ที่เริ่มฝึกได้ใน 1 แตะ |
| **3. คลังคำศัพท์ & การเพิ่มคำ (CRUD)** | มีเพิ่มคำทีละคำ ([`add_vocab_screen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/add_vocab_screen.dart)) และเพิ่มหลายคำ ([`AddMultipleWordsScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/AddMultipleWordsScreen.dart)), ไม่มีหน้าดูรายละเอียดคำเชิงลึก, ไม่มีฟิลเตอร์คำที่ใกล้ลืม | หน้า `05–08` มี **วงแหวน % ความจำ + ปุ่มลัดเปิดฝึกบนหมวด** (`05`), **ฟิลเตอร์ 1 แตะ** (`ถึงรอบทวน/คำใหม่/จำแม่น`) (`06`), หน้ารายละเอียดคำครบ `/IPA/`, US/UK/**ช้า 0.8x**, ปักหมุดดาว `★`, ตระกูลคำ & Longdo Dict (`07`), และ **นำเข้า 4 วิธี** (พิมพ์เอง · วาง CSV/JSON พร้อม Preview · ดึง 1–50 · ชุด A1) (`08`) | ลดแรงเสียดทานการสร้างคลังคำศัพท์ส่วนตัวซึ่งเป็นวัตถุประสงค์ข้อ `1.2.1` ของเล่มวิจัย |
| **4. โหมดแบบฝึกหัด & ทดสอบ** | [`ChooseModeScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/ChooseModeScreen.dart) เลือกได้แค่แหล่งคำ (ในแอป vs เพิ่มเอง) แล้วบังคับเข้า [`quiz_screen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/quiz_screen.dart) → [`SpeakToTextScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/SpeakToTextScreen.dart) → [`WordScrambleScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/WordScrambleScreen.dart) → [`FillInTheBlanksScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/FillInTheBlanksScreen.dart) (ซึ่งพังเพราะยิงไป **`ngrok` URL ที่ตายแล้ว** ใน [`SentenceService.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/services/SentenceService.dart)) | หน้า `09–14` แยกเป็น **คลังแบบฝึก 6 โหมด** พร้อมป้ายเวลา+แต้ม (`แฟลชการ์ดปัด 3 มิติ`, `ควิซ 4 ตัวเลือก + น้อง Lexi เชียร์`, `ฟัง-สะกด Keycap`, `จับคู่ 3 หัวใจ`, `ฝึกออกเสียง`, `เรียงประโยค A1 ออฟไลน์ 100%`) + **`คลินิกซ่อมคำผิด`** + **`สอบจับเวลาแข่งสถิติเดิม`** | เปลี่ยนจากลูปบังคับที่พังเมื่อไม่มี ngrok เป็นสนามฝึกหลากหลายที่ทำงานออฟไลน์ได้จริง 100% |
| **5. หลักการจดจำระยะยาว (SRS)** | **ไม่มีอัลกอริทึมทบทวนตามเส้นโค้งการลืม** แม้บทที่ 2 ในเล่มจะอ้างอิง Ebbinghaus & Spaced Repetition — แค่สุ่ม `shuffle().take(10)` ทุกรอบ | ใช้ **FSRS (5 ระดับความจำ)** คำนวณรอบทบทวนรายคำอัตโนมัติ (10 น. / 1 วัน / 4 วัน / 10 วัน) พร้อม **Golden Time** แจ้งเตือนก่อนลืม | เชื่อมทฤษฎีบทที่ 2 ในเล่มวิจัยเข้ากับโค้ดจริงได้ 100% ตอบกรรมการสอบได้เต็มปาก |
| **6. ระบบแรงจูงใจ & ร้านค้า** | [`Shop_Page.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/Shop_Page.dart) ขายเฉพาะ **รูปวอลเปเปอร์นิ่งๆ** (เปลี่ยนได้แค่หน้า `quiz_screen` หน้าเดียว), ใช้ Supabase Storage แยกจาก Firebase, **ซื้อแล้วหัก `totalPoints` ทำให้แต้มสะสมลด**, และหน้าเปลี่ยนวอลเปเปอร์ซ่อนอยู่ใน [`SettingScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/SettingScreen.dart) | หน้า `17–19` มี **ภารกิจรายวัน + เหรียญเกียรติยศ** + ร้านค้า **ARCS × SDT 4 ระดับ**: (1) **ธีมเปลี่ยนทั้ง 20 หน้า + เอฟเฟกต์ + กรอบแชร์** (พร้อมหน้าพรีวิวสลับ 3 ธีมสด `19`), (2) **ตู้เสื้อผ้าน้อง Lexi**, (3) **ตัวช่วยฝึกจริง** (โล่สตรีค / แต้ม x2), (4) **ของปลดล็อกด้วยดาว ⭐ 10/10** + แยกแต้มใช้แลกออกจากคะแนนสะสม | แก้ปัญหา "ซื้อไปแล้วได้อะไร" อย่างขาดลอยและไม่ทำให้ตัวเลขสถิติวิจัยเพี้ยน |
| **7. สรุปผล & สถิติการเรียนรู้** | [`score_screen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/score_screen.dart) มีแค่ตัวเลข 4 บรรทัด (แต้มรวม/ครั้งที่เล่น/ถูก/ผิด) ไม่มีกราฟ แม้ใน `pubspec.yaml` จะลง `fl_chart` ไว้แต่ไม่ได้ใช้! และ **เรียก `_updateUserStats()` ใน `build()`** ทำให้แต้มเบิ้ลเมื่อหน้าจอ rebuild | หน้า `15–16` มี **การ์ดฉลองแชร์ได้ 9:16** พร้อม Confetti, เทียบ `สถิติเดิม → สถิติใหม่`, กราฟความจำ 5 ขั้น, กราฟ 7 วัน, **ปฏิทินสตรีค 28 วัน**, และ **การ์ดคำแนะนำอัจฉริยะ** (ตอบรับข้อเสนอแนะบทที่ 5.3 ของเล่มปี 2567 ตรงจุด!) | ยกระดับการวัดผลและแรงจูงใจจากการเห็นความก้าวหน้าด้วยตาเปล่า |
| **8. การตั้งค่า & การเข้าถึง** | [`SettingScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/SettingScreen.dart) ดูข้อมูลได้อย่างเดียว (**แก้ไขชื่อ/อายุไม่ได้**), เปลี่ยนไอคอนโปรไฟล์ได้แต่ **ไม่บันทึกลง Firestore** (รีแอปแล้วหาย), ไม่มีโหมดถนอมสายตา | หน้า `20` มีโปรไฟล์น้อง Lexi สวมชุดจริง, สรุป 4 ค่าสถิติ, แก้ไขข้อมูลส่วนตัว/เป้าหมายรายวัน, และสวิตช์ **โหมดอ่านสบายตา (กระดาษอุ่น) & โหมดโฟกัส (ซ่อนคะแนนตอนฝึก)** | ใส่ใจผู้ใช้จริง (Inclusive Design) และยึดผู้ใช้เป็นศูนย์กลาง |
| **9. ดีไซน์ UX/UI & Animation** | Material 3 พื้นฐานปี 2024: AppBar ไล่สีม่วง-น้ำเงินแบบเดิม, การ์ดเหลี่ยมแข็ง, ปุ่มสีแดง/เขียว/ส้มตัดกันไม่คุมโทน, ไม่มี Motion System | **Lumina Unified Signature**: เทมเพลตเดียวเป็นเอกภาพทุกหน้า (`#F6F7FB` + `#4F46E5`), ไอคอนเวกเตอร์ Duotone 100%, ขอบ Specular + ปุ่ม 3D Tactile, และ **สเปก Flutter Animation 60/120fps ครบทั้ง 20 หน้า** | ก้าวกระโดดจากแอปนักศึกษาพื้นฐาน เป็นผลิตภัณฑ์มาตรฐานสากลปี 2026 |
| **10. สถาปัตยกรรม & บั๊กข้อมูล** | **Split-Brain Bug:** `quiz_screen` บันทึกแต้มลง `users/{uid}` แต่ `score_screen` กับ `Shop_Page` อ่านจาก `state/{uid}`!; ใช้ 2 Backend ซ้อน (Firebase + Supabase anonKey ฮาร์ดโค้ดใน `main.dart`); ไฟล์ `utils/` และ `widgets/` ว่าง 0 bytes | Clean Architecture 4 ชั้น, Single Source of Truth (`ActiveThemeProvider`, `ReviewSessionCoordinator`, `AuthController`), ตัด Supabase ซ้ำซ้อนออกเหลือ **Firebase + Local Offline-First** เต็มระบบ | โค้ดสะอาด ทดสอบได้ ไม่พังกลางห้องสอบป้องกันปริญญานิพนธ์ |

---

## 2. เปรียบเทียบ Workflow การใช้งาน (2024 vs V5.5)

```mermaid
flowchart LR
    subgraph OLD2024["Workflow ปี 2024 (เส้นทางขาดตอน & พังง่าย)"]
        direction LR
        O1["Login<br/>(ไม่มีลืมรหัส)"] --> O2["Home<br/>(กดหมวดไม่ได้ · 0.4 คงที่)"]
        O2 --> O3["ChooseMode<br/>(สุ่ม 10 คำ ไม่มี SRS)"]
        O3 --> O4["Quiz → Speak → Scramble<br/>→ FillBlank (ngrok ตาย)"]
        O4 --> O5["ScoreScreen<br/>(แต้มเบิ้ล · ไม่มีกราฟ)"]
        O5 -. "แต้มลดเมื่อซื้อ" .-> O6["Shop<br/>(แค่วอลเปเปอร์หน้า Quiz)"]
    end

    subgraph NEWV55["Workflow V5.5 (Closed-Loop Motivational Flywheel)"]
        direction LR
        N1["Login + ลืมรหัส/OTP<br/>+ Onboarding 1 หน้า"] --> N2["Daily Home<br/>(สตรีค 5 วัน · การ์ด 3 มิติ · Golden Time)"]
        N2 --> N3["คลังคำ 4-Way CRUD<br/>(พิมพ์/CSV/API/A1)"]
        N2 --> N4["Exam Hub 6 โหมด<br/>+ คลินิกซ่อมคำผิด + สอบจับเวลา"]
        N3 --> N4
        N4 --> N5["FSRS Engine + Telemetry<br/>(อัปเดตวันทวน + แต้ม + ⭐)"]
        N5 --> N6["Celebration + Analytics<br/>(กราฟ 28 วัน + โค้ชชิ่ง)"]
        N6 --> N7["Shop 4 ระดับ (ARCS×SDT)<br/>(ธีมทั้งแอป · ชุด Lexi · ตัวช่วย)"]
        N7 -. "อยากกลับมาเก็บสตรีคพรุ่งนี้" .-> N2
    end
```

---

## 3. จุดสำคัญที่ "ควรเสริมเพิ่ม" ให้ V5.5 สมบูรณ์ 100% (Prioritized Gap Closure)

แม้ **V5.5** จะชนะปี 2024 ขาดลอยทุกมิติ แต่หากตรวจด้วยสายตา Senior SE + Product Manager ก่อนลงมือเขียนโค้ด Flutter จริง ยังมี **5 จุดสำคัญ (Micro-Flows & Edge States)** ที่ถ้าเติมให้ครบ ระบบจะ "ไร้รอยรั่ว 100%" ทั้งตอนใช้งานจริงและตอนสอบป้องกันเล่ม:

### 🔴 Priority 0 — ต้องมีก่อนเปิดใช้งานจริง (ปิดหลุม UX ที่คนมักลืม)

1. **First-Time Onboarding & Empty States (หน้าต้อนรับผู้ใช้ใหม่วันแรก)**
   - **ปัญหาที่เจอใน V5.5:** ภาพต้นแบบตอนนี้แสดงสถานะ "ผู้ใช้ที่เล่นมาแล้ว 5 วัน มี 48 คำ" แต่ผู้ใช้ที่เพิ่งสมัครใหม่ในวันแรก (`02 → 03 → 04`) จะมี **0 คำ, สตรีค 0 วัน, กราฟว่าง**
   - **สิ่งที่ควรเสริม:** เพิ่ม **Quick Setup Bottom Sheet 1 หน้า** ทันทีหลังยืนยันบัญชีครั้งแรก (เลือกเป้าหมายรายวัน `10 / 20 / 30 คำ` + ติ๊กโหลดชุดคำ A1 เริ่มต้น `Travel / Food / Daily` ใน 1 แตะ) พร้อมออกแบบ **Empty State ที่มีน้อง Lexi ชวนกด** สำหรับหน้า Home, คลังคำ และหน้าสถิติ
2. **Modal / Bottom Sheet ย่อยของปุ่มสำคัญที่มีอยู่แล้วใน V5.5**
   - ใน V5.5 มีปุ่มวางไว้ชัดแล้ว แต่ยังต้องล็อกดีไซน์ Sheet ย่อยอีก 3 ตัวตอนทำโค้ดจริงเพื่อไม่ให้เกิดปุ่มหลอก:
     - **Sheet สร้าง/แก้ไขหมวดหมู่** (จากปุ่ม `+ เพิ่มหมวด` หน้า `05`): ตั้งชื่อหมวด + เลือกไอคอน + เลือกสี
     - **Sheet แก้ไขโปรไฟล์ & เวลาแจ้งเตือนช่วงเวลาทอง** (จากหน้า `20`): แก้ชื่อเล่น/อายุ/เป้าคำต่อวัน + ตั้งเวลาแจ้งเตือน (เช่น `20:00 น.`)
     - **Sheet ตั้งรหัสผ่านใหม่** (ต่อจากกรอก OTP 6 หลักสำเร็จในหน้า `03`): กรอกรหัสใหม่ + ยืนยันรหัสใหม่
3. **หน้าจอโหมด "ฝึกออกเสียง (Speak STT)" แบบเต็มรูปแบบ + Fallback เมื่อไม่เปิดไมค์**
   - ใน V5.5 โหมดที่ 5 ใน `09_exam_hub` คือ **`ฝึกออกเสียง`** (และใน 2024 มี [`SpeakToTextScreen.dart`](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/lib/screens/SpeakToTextScreen.dart) แยกชัด) แต่ใน 20 หน้า V5.5 เราฝากปุ่ม `ฝึกพูดออกเสียง` ไว้ในหน้า `12_audio_dictation`
   - **สิ่งที่ควรเสริม:** ตอนเขียน Flutter ให้ทำ **Speaking Practice View** (ใช้เลย์เอาต์ Acoustic Studio Box เดียวกับหน้า `12` เปลี่ยนปุ่มกลางเป็นไมโครโฟนคลื่นเสียง + ไฮไลต์คำที่ออกเสียงชัด) พร้อม **Fallback อัตโนมัติ** กรณีผู้ใช้ปฏิเสธสิทธิ์ไมโครโฟนหรืออยู่ห้องเงียบ (สลับเป็นโหมดสะกดคำได้ใน 1 แตะ)

### 🟡 Priority 1 — เสริมพลังด้านการเรียน & งานวิจัยให้โดดเด่นเหนือมาตรฐาน ป.ตรี

4. **เก็บจุดแข็ง "4-Skill Mastery Combo" ของปี 2024 ไว้เป็นโหมดเลือกเล่น**
   - แนวคิดการฝึก 1 คำให้ครบ 4 ทักษะ (*ความหมาย → พูด → สะกด → ประโยค*) ของปี 2024 มีคุณค่าทางวิชาการสูง (Dual Coding + Active Recall) เพียงแต่ปี 2024 บังคับเล่นทุกคำจนเหนื่อย
   - **สิ่งที่ควรเสริม:** ในปุ่ม **`สุ่มแบบฝึกผสมอัตโนมัติ (~3 นาที)`** หน้า `09` ให้รองรับตัวเลือก **"โหมดฝึกครบ 4 ทักษะ (Mastery Combo)"** สำหรับคำที่อยู่ใน **คลินิกซ่อมคำผิด** เพื่อให้จำคำยากได้ขาดจริง
5. **Offline-First Resilience & Research Export Hook (ไม้ตายวันสอบป้องกันเล่ม!)**
   - **Offline Queue Banner:** หากเน็ตหลุดตอนฝึก ระบบยังคงบันทึกผล FSRS และแต้มลงเครื่อง (`Hive/SQLite`) ได้ 100% พร้อมแถบเล็กๆ แจ้ง `"บันทึกออฟไลน์แล้ว · ซิงก์อัตโนมัติเมื่อออนไลน์"`
   - **Research Telemetry Export (สำหรับผู้วิจัย):** วางโครงให้ทุกเซสชันบันทึก `WMR` (อัตราคำจำแม่น), `SCR` (อัตราเรียนจบรอบ), `D1/D7`, และผล `สอบจับเวลา (Pre/Post)` ลงคอลเลกชัน `telemetry/{uid}` แบบไม่ปนกับแต้มร้านค้า ช่วยให้ดึงข้อมูลไปทำตารางบทที่ 4 ได้แม่นยำและโปร่งใส

---

## 4. สรุปคำแนะนำขั้นตอนถัดไป (Next Step Recommendation)

- **โครงหน้าจอหลัก 20 หน้าของ [V5.5](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v5_5.md) สมบูรณ์มากพอสำหรับล็อกเป็น Design Baseline แล้วครับ** (ไม่จำเป็นต้องรื้อทำ V6 ใหม่ให้เสียเวลา)
- **ตัวเลือกที่แนะนำ:**
  1. **ทางเลือก A (เริ่มโค้ด Flutter Phase 1 ทันที):** ล็อก **V5.5** เป็นแม่แบบหลัก แล้วเก็บ **Priority 0 (Onboarding Sheet, 3 Modal ย่อย, Dedicated Speak View + Mic Fallback)** ไปสร้างเป็น Component จริงในโค้ด Flutter Phase 1–2 เลย
  2. **ทางเลือก B (ทำแผ่นเสริม 4-Screen Micro-Flow Sheet ก่อนโค้ด):** วาดแผ่นเสริมเล็ก 4 หน้าเฉพาะ **Onboarding / Empty State / Category+Profile Modal / Speak STT View** คู่กับ V5.5 ให้ครบ 100% ทุก Edge Case ก่อนเริ่มเขียนโค้ด Flutter
