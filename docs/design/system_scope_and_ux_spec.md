# ขอบเขตระบบและเอกสารออกแบบ UX/UI รายหน้า (System Scope & 16-Screen UX/UI Specification)

**โปรเจกต์:** `LexiQuest-Thesis` — *การพัฒนาแอปพลิเคชันเพื่อการเรียนรู้และจดจำคำศัพท์ภาษาอังกฤษด้วยระบบแรงจูงใจ* (ระดับปริญญาตรี มจพ. / KMUTNB)  
**เอกสารอ้างอิง:** [thesis_2567.md](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/thesis_2567.md) · [se_gap_analysis_report.md](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/se_gap_analysis_report.md) · [definitive-thesis-16-screens.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-16-screens.png)  
**สถาปัตยกรรมหน้าจอ:** 16 หน้าจอ (4 แถว × 4 คอลัมน์, viewport มาตรฐาน `393 × 852`) · 4 แท็บหลักตรงตามบทที่ 4 (`หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า`)

---

## ส่วนที่ 1: ขอบเขตระบบงานวิจัย ป.ตรี (System Scope & Architectural Boundaries)

### 1.1 แกนหลักงานวิจัย 3 ด้าน (Strict 3-Pillar Thesis Scope)

เพื่อให้การประเมินผลและการสอบป้องกันเล่มชัดเจน ไม่บานปลายกลับไปเป็นสเกล ป.โท (44 โมดูล) ระบบจึงถูกล็อกให้อยู่ใน **3 แกนหลัก** ที่ระบุไว้จริงใน `thesis_2567.md` เท่านั้น:

| แกนหลัก | รหัสอ้างอิงในเล่ม | Use Cases & ภาพบทที่ 4 | สิ่งที่ระบบทำได้ | ตัวชี้วัดวิจัยที่ใช้ประเมินผล |
| :--- | :--- | :--- | :--- | :--- |
| **แกนที่ 1: คลังคำศัพท์ส่วนบุคคลและการจัดหมวดหมู่** | `1.2.1`, `1.3.1.2` | `UC-05`–`UC-07` · ภาพ `4-6` ถึง `4-10` | สร้าง/แก้ไขชื่อ/ลบหมวดหมู่, กรองหมวดที่เรียนแล้ว, เพิ่มคำเอง, **แก้ไขคำแปล/ชนิดคำ (`UC-07-02`)**, ลบคำ, ค้นหา EN/TH, ดึงคำ A1 จาก Datamuse (1–50 คำ) | ความสะดวกในการจัดการคลังคำศัพท์, อัตราการเพิ่มคำศัพท์เอง |
| **แกนที่ 2: ลูปฝึกจดจำคำศัพท์ 4 ทักษะ & ทบทวน** | `2.1.3`, `3.2.2.1.1` | `UC-08` · ภาพ `4-11` ถึง `4-18` | อุ่นเครื่อง Flashcard เร็ว + ลูปฝึกครบ 4 ทักษะ (**ทายความหมาย → ฝึกพูด STT/TTS → เรียงตัวอักษร → เรียงประโยคบริบท Offline A1**) + สรุปผลและ **ประวัติการฝึกย้อนหลัง (`UC-08-03`)** | ความแม่นยำ (Score %), จำนวนคำที่เลื่อนขั้นเป็น `"จำได้แล้ว"` (Retention) |
| **แกนที่ 3: ระบบแรงจูงใจวงจรปิด** | `1.3.1.4` | `UC-09`–`UC-10` · ภาพ `4-19` ถึง `4-21` | แยกเก็บ `points` (แต้มใช้แลก/หัก `-1/วัน` เมื่อขาดฝึก) ออกจาก `totalPoints` (คะแนนสะสมรวมเพื่อวัดผลวิจัย) + `stars` (รางวัลตอบเต็ม 10/10) + ร้านค้าแลก/ติดตั้ง Wallpaper บนหน้า Quiz จริง | สตรีคความต่อเนื่อง (`streakDays`), ความพึงพอใจด้านแรงจูงใจและรางวัล |

> [!IMPORTANT]
> **งานพื้นฐานที่รวมอยู่ในขอบเขต (`UC-01`–`UC-04`, ภาพ `4-1`–`4-4`):** สมัครสมาชิก, ยืนยันอีเมล, เข้าสู่ระบบ, และจัดการโปรไฟล์ (ชื่อ-นามสกุล, อายุ, ออกจากระบบ)

---

### 1.2 ตารางคัดกรอง Reference Apps ทั้ง 2 ชุด (In-Scope vs. Out-of-Scope)

คัดเฉพาะ **Micro-UX ที่เสริมแกนวิจัยทั้ง 3 ด้านภายใน 16 หน้าเดิม** และย้ายฟีเจอร์ที่ทำให้สเกลบานไปเก็บไว้เป็น **ข้อเสนอแนะ / Future Work (บทที่ 5)**:

#### ก. กลุ่มที่นำมาใช้ในเวอร์ชัน ป.ตรี (Adopted inside 16 Screens)

| Reference App | กลไกที่คัดมาใช้ | หน้าที่นำไปลง | เหตุผลเชิงวิจัยและ SE |
| :--- | :--- | :--- | :--- |
| **MochiVocab** | แถบระดับความจำ 3 ขั้น (`คำใหม่ · กำลังจำ · จำได้แล้ว`) | Screen 04, 05, 06, 14 | แสดงผลการจดจำ (Retention) ชัดกว่าตัวเลขดิบ |
| **LingQ** | Color-coding สถานะการจำของคำแต่ละคำ | Screen 06 | กวาดตาแยกคำที่ยังต้องทบทวนได้ทันที |
| **Brainscape** | ป้ายเวลาโดยประมาณ (`~2–3 นาที`) + ปุ่ม `Smart Practice` ปุ่มเดียว | Screen 04, 09 | ลดแรงต้านทางจิตวิทยา (Activation Friction) |
| **Quizlet** | โหมดอุ่นเครื่อง **Quick Flashcard** (Tap-to-Flip + ปัดซ้าย/ขวา) | Screen 09 (ตัวเลือกโหมด) | ลดแรงเสียดทานก่อนเริ่มรอบฝึก 4 ทักษะ |
| **Duolingo** | Feedback Bottom Sheet หลังตอบ (สี/เสียง/Haptic) | Screen 10, 12, 13 | ยืนยันความถูกผิดทันทีและเสริมแรงบวก |
| **Brilliant** | ช่อง **"ตัวอย่างประโยค / ทำไม?"** สั้น 1 บรรทัดใต้เฉลย | Screen 10, 13 | ช่วยจำการใช้งานจริง ไม่ใช่แค่ท่องคู่ความหมาย |
| **ELSA Speak** | ไฮไลต์ระดับพยางค์/ตัวอักษรที่ออกเสียงถูก (`M ✓ · a ✓ · p ✓`) + `% ชัดเจน` | Screen 11 | ให้ Feedback เฉพาะจุดมากกว่าคำว่า "ถูก/ผิด" |
| **WordUp** | `WordDetailSheet` (คำอ่าน, ความหมาย, TTS, ประโยค A1) | Screen 06 (Bottom Sheet) | จบในหน้าเดิมโดยไม่ต้องสร้างหน้าใหม่ |
| **Longdo Dict** | โครงสร้างคำศัพท์แบบไทย (`word + /IPA/ + POS + แปลกระชับ`) + ลิงก์เปิดดูภายนอก | Screen 06, 07 | คุ้นเคยกับผู้เรียนไทย ไม่ต้องทำพจนานุกรมเอง |
| **Lingopie (เฉพาะ POS)** | Color-coding ตามชนิดคำ (`noun` Indigo · `verb` Teal · `adj` Amber) | Screen 06, 13 | มองโครงสร้างประโยค A1 ออกได้ด้วยตาเปล่า |
| **Elevate** | บุคลิกภาพกราฟิกสุขุม/พรีเมียม เรขาคณิตคม ไม่การ์ตูนเด็ก | ทั้งระบบ (Tokens) | เหมาะกับกลุ่มตัวอย่างนักศึกษา ป.ตรี / วัยเรียน |
| **Airlearn / Knowt** | หน้าหลักคลีน กดดันน้อย ใช้อีโมจิ/ไอคอนสื่ออารมณ์เฉพาะจุดสำคัญ | Screen 03, 14, Empty States | สร้างความอบอุ่นโดยไม่รกสายตา |
| **Promova** | สวิตช์ **"โหมดอ่านสบายตา (ครีมอุ่น + ตัวใหญ่)"** 1 ปุ่ม | Screen 16 (+ `ThemeData`) | จุดเด่นด้าน Accessibility / Usability ใช้โค้ดน้อยมาก |
| **StartDee / TuaTueng** | ระยะบรรทัดและการจับคู่ EN–TH ให้อ่านง่ายไม่เบียด | ทั้งระบบ (`Noto Sans Thai`) | แก้ปัญหาสระ/วรรณยุกต์ไทยชนขอบ |
| **DuoCards** | ยืนยันโครง 4 แท็บคลีน + Swipe ลบ/แก้ไขการ์ดในคลังคำ | Nav Bar + Screen 06 | ลดความซับซ้อนการนำทางทั้งแอป |

#### ข. กลุ่มที่ตัดออก / เก็บเป็น Future Work (บทที่ 5)

| Reference App / ฟีเจอร์ | เหตุผลที่ไม่นำเข้าเวอร์ชัน ป.ตรี |
| :--- | :--- |
| **Praktika / Falou** (AI Avatar / สนทนาสด) | อยู่ในสเกลใหญ่ปี 2026 ที่อาจารย์ที่ปรึกษาให้ตัดออก มีค่า API และขอบเขตวัดผลกว้างเกินไป |
| **Finch / Lingo Legend / Fluyo** (เลี้ยงมาสคอต, เกม RPG ค่า Stat) | ซ้อนทับและแย่งความเด่นจากระบบรางวัลวอลเปเปอร์เดิม (`UC-10`) |
| **Kahoot! / Quizizz / YPT** (PvP แข่งเรียลไทม์, Study Group) | ต้องสร้างระบบห้องเรียลไทม์และโซเชียล เกินขอบเขตบทที่ 1–3 |
| **Memrise / Cake / Lingopie (Video) / Todaii / Beelinguapp** | ติดลิขสิทธิ์สื่อวิดีโอ/ข่าว และหลุดจากแกนคลังคำศัพท์ A1 ของผู้เรียน |
| **HelloTalk / OpenDurian / WordBit Lock Screen** | ต้องทำระบบ Diff Chat, เขียนทับ PDF, หรือ Overlay หน้าจอล็อกซึ่งเสี่ยงติดสิทธิ์ OS |
| **Anki Full SM-2 / FSRS (4 ปุ่มประเมิน + ช่วงนาที/วัน)** | ซับซ้อนเกินความจำเป็นสำหรับเล่ม ป.ตรี ใช้ระบบ 3 ระดับความจำ (`คำใหม่ / กำลังจำ / จำได้แล้ว`) วัดผลง่ายและแม่นยำกว่า |

---

### 1.3 กติกาคุมสถาปัตยกรรมและข้อมูล (Architecture & Data Guardrails)

1. **Unified Firestore Schema (แก้ Split-Brain `users` vs `state`):**
   - ใช้ `users/{uid}` เป็น **Single Source of Truth** เดียวสำหรับข้อมูลโปรไฟล์และสถิติ (`email`, `fullName`, `age`, `points`, `totalPoints`, `stars`, `streakDays`, `lastActiveDate`, `equippedWallpaper`, `ownedWallpapers`, `comfortMode`).
   - คอลเล็กชันย่อย:
     - `users/{uid}/categories/{categoryId}`: `{ name, description, isCustom, wordCount, learnedCount, updatedAt }`
     - `users/{uid}/categories/{categoryId}/words/{wordId}`: `{ word, phonetic, meaningTh, pos, source, exampleEn, exampleTh, masteryLevel, correctCount, wrongCount, nextReviewAt }`
     - `users/{uid}/history/{sessionId}`: `{ categoryId, categoryName, mode, totalQuestions, correctCount, pointsEarned, starsEarned, masteredDelta, completedAt }`
2. **การแยกตัวชี้วัดแรงจูงใจ:**
   - `points`: แต้มใช้ซื้อ Wallpaper และถูกหักวันละ `-1` เมื่อขาดการเข้าฝึก (`min = 0`)
   - `totalPoints`: คะแนนสะสมรวม **ไม่ถูกหักเมื่อซื้อของหรือขาดวัน** (ใช้เป็นตัวแปรวัดผลวิจัยได้แม่นยำ)
   - `stars`: ได้ `+1 ดาว` เมื่อจบรอบฝึกได้คะแนนเต็ม `10/10` ใช้แลก Wallpaper ลิมิเต็ด
3. **Offline-First Sentence Engine:**
   - ยกเลิก `ngrok` URL ใน `SentenceService.dart` และแทนที่ด้วยคลังประโยค A1 ภายในแอป + Template Builder ตาม POS (`noun`, `verb`, `adjective`, `adverb`) เพื่อรับประกันการทำงาน 100% แม้ไม่มีอินเทอร์เน็ต
4. **โครงสร้างนำทาง 4 แท็บคงเดิมตามบทที่ 4:**
   - `หมวดหมู่` (`05_categories`) | `เรียนรู้` (`04_home_hub`, Default Tab) | `ร้านค้า` (`15_motivational_shop`) | `ตั้งค่า` (`16_profile_settings`)

---

## ส่วนที่ 2: ระบบ Design System (Porcelain Light M3 + iOS 18 + Promova Comfort Mode)

### 2.1 Color Tokens

| Token | Default (Porcelain Light) | Comfort Mode (Promova Warm Cream) | การใช้งาน |
| :--- | :---: | :---: | :--- |
| `canvas` | `#FBFBFE` | `#FAF6EE` | พื้นหลังแอปหลัก (ลดแสงจ้าใน Comfort Mode) |
| `surface` | `#FFFFFF` | `#FFFDF8` | การ์ด เนื้อหา Bottom Sheet |
| `container` | `#F0F2F9` | `#F2ECE0` | ช่องกรอกข้อมูล ปุ่มรอง พื้นหลังชิป |
| `ink` | `#1F2441` | `#2B2620` | ข้อความหัวข้อและเนื้อหาหลัก |
| `muted` | `#525B73` | `#665E53` | ข้อความรอง คำอธิบาย |
| `border` | `#DADEEB` | `#E3DACB` | เส้นขอบการ์ด `1px` |
| `primary` | `#3942AD` (`→ #252B7A`) | `#31388E` | ปุ่มหลัก, แท็บที่เลือก, หัวข้อแถว |
| `teal` | `#0E8176` (`→ #095750`) | `#0D6E65` | คำตอบถูก, สถานะ `"จำได้แล้ว"`, Smart Practice CTA |
| `amber` | `#D98213` | `#B86B0D` | สตรีค, ดาวพิเศษ, คำใบ้ไวยากรณ์ |
| `crimson` | `#B3261E` | `#9F221B` | ลบคำ, ออกจากระบบ, คำตอบผิด |

### 2.2 POS Color-Coding & 3-Tier Memory Mastery Tokens

| กลุ่ม | รายการ | สีพื้นหลัง | สีตัวอักษร/เส้นขอบ |
| :--- | :--- | :---: | :---: |
| **Part of Speech (Lingopie)** | `noun` | `#EEF2FF` | `#3942AD` |
| | `verb` | `#ECFDF5` | `#0E8176` |
| | `adjective` / `adverb` | `#FEF3C7` | `#D98213` |
| | function words (`I`, `a`, `to`) | `#F1F5F9` | `#475569` |
| **Memory Mastery (MochiVocab / LingQ)** | `จำได้แล้ว` (ถูกติดต่อกัน ≥ 3 ครั้ง) | `#ECFDF5` | `#0E8176` |
| | `กำลังจำ` (ฝึกแล้ว 1–2 ครั้ง) | `#EEF2FF` | `#3942AD` |
| | `คำใหม่` (ยังไม่เคยฝึก) | `#F1F5F9` | `#64748B` |

### 2.3 Typography Scale (`Noto Sans Thai` Variable)
- **กติกา EN–TH (StartDee / TuaTueng):** จำกัดขนาดตัวอักษรไม่เกิน 3 ระดับหลักต่อการ์ด, กำหนด `height: 1.4` สำหรับภาษาไทยไม่ให้สระบน-ล่างชนกรอบ, Comfort Mode ขยาย `textScaler` เป็น `1.12x` และเพิ่ม `letterSpacing: +0.3px`
- **Display / Hero Word:** `28–34px`, weight `900`
- **Section / Screen Title:** `18–20px`, weight `800–900`
- **Body / Button Label:** `13–14.5px`, weight `600–800`
- **Meta / Pill Caption:** `10–11.5px`, weight `500–700`

### 2.4 Core Reusable Flutter Components (6 ชิ้น)

1. **`VocabStatusTile`** — การ์ดคำศัพท์แสดง `word`, `/IPA/`, ชิป POS สีตามชนิดคำ, ความหมายไทย, ป้ายสถานะความจำ 3 ขั้น, ปุ่ม `🔊` TTS, และปุ่มแก้ไข/ลบ (รองรับ Swipe Left/Right แบบ DuoCards)
2. **`WordDetailSheet`** — Bottom Sheet รายละเอียดคำศัพท์สไตล์ WordUp + Longdo Dict (คำอ่าน, คำแปล, ประโยคตัวอย่าง A1, ลิงก์เปิด `dict.longdo.com` ภายนอก)
3. **`QuickFlashcard`** — การ์ด Tap-to-Flip + Swipe ซ้าย (ทวนใหม่) / ขวา (จำได้แล้ว) พร้อมเปลี่ยนสีขอบการ์ดตามแรงปัด (Quizlet)
4. **`QuizFeedbackSheet`** — Bottom Sheet เฉลยถูก/ผิด + เสียง/Haptic + เทียบคำตอบกับรางวัล + **แถบตัวอย่างประโยค 1 บรรทัด (Brilliant)**
5. **`TactileWordChip`** — ชิปคำศัพท์มีมิติ 3D (Lip Shadow ล่าง `2–3px`) รองรับ POS Color-Coding ใช้ร่วมกันทั้ง `WordScrambleScreen` และ `FillInTheBlanksScreen`
6. **`MemoryProgressBar`** — แถบแท่งแนวนอน 3 สี (`จำได้แล้ว` / `กำลังจำ` / `คำใหม่`) แบบ MochiVocab ใช้ร่วมกันทั้ง `Home` และ `CategoriesPage`

---

## ส่วนที่ 3: รายละเอียดการออกแบบ UX/UI ทีละหน้า (Screen-by-Screen Spec: 01 → 16)

### Row 1: Authentication & Ergonomic Home Hub

#### Screen 01 — `01_login` · เข้าสู่ระบบ (`UC-01` · ภาพ `4-1`)
- **Reference Applied:** iOS 18 Centered Auth + Elevate Minimal Trust Banner
- **Layout Hierarchy:** Top trust pill (`ไร้โฆษณา 100%`) → Centered `LQ` Emblem + Title (`LexiQuest`) + Subtitle → Surface Card (Email, Password, Primary 3D Indigo CTA `เข้าสู่ระบบ →`) → Divider `ยังไม่มีบัญชี?` → Secondary CTA `สมัครสมาชิกใหม่` → Text link `ตรวจสอบสถานะยืนยันอีเมล` → Security assurance footer card
- **States & Micro-interactions:** Loading spinner บนปุ่มระหว่าง Auth; Inline validation ใต้ช่องกรอก; Snackbar แจ้งรหัสผ่านผิดภาษาไทยชัดเจน; Auto-skip ไป `04_home_hub` เมื่อ `FirebaseAuth.currentUser` ยืนยันอีเมลแล้ว
- **Data Contract:** Read `FirebaseAuth`, `users/{uid}` (อัปเดต `lastActiveDate` และตรวจ penalty `-1 แต้ม/วัน` หากขาดฝึก)
- **Navigation:** Entry จาก App Start / Logout → Exit ไป `04_home_hub`, `02_register`, `03_verify_email`

#### Screen 02 — `02_register` · สมัครสมาชิก (`UC-02` · ภาพ `4-2`)
- **Reference Applied:** Airlearn Low-friction 2-Step Onboarding
- **Layout Hierarchy:** Sub-header (`‹` ย้อนกลับ + `ขั้นที่ 1/2`) → Progress Bar `50%` → Title + Form Card (`อีเมล`, `รหัสผ่าน`, `ยืนยันรหัสผ่าน`) + Green inline info box → Primary 3D CTA `ส่งลิงก์ยืนยันทางอีเมล →` → Secondary button `กลับไปเข้าสู่ระบบ`
- **States & Micro-interactions:** Password mismatch inline error; ตรวจความยาวรหัสผ่าน ≥ 6 ตัวอักษรแบบ real-time; Disable ปุ่มระหว่างส่งคำขอ
- **Data Contract:** Create `FirebaseAuth` user + send email verification + init `users/{uid}` (`points: 0, totalPoints: 0, stars: 0, streakDays: 0, ownedWallpapers: ['default']`)
- **Navigation:** Entry จาก `01_login` → Exit ไป `03_verify_email` หรือย้อนกลับ `01_login`

#### Screen 03 — `03_verify_email` · ยืนยันอีเมล (`UC-03` · ภาพ `4-3`)
- **Reference Applied:** Airlearn / Knowt Friendly Confirmation State
- **Layout Hierarchy:** Sub-header (`ขั้นที่ 2/2`) → Progress Bar `100%` (Teal) → Centered Verification Card (วงกลมไอคอน ✓ สีเขียวมรกต, อีเมลเป้าหมาย, ป้ายสถานะ `รอการกดลิงก์ยืนยัน`) → Primary 3D Teal CTA `ฉันยืนยันอีเมลแล้ว — ไปต่อ` → Secondary CTA `ส่งอีเมลยืนยันใหม่อีกครั้ง` (Cooldown 60 วินาที) → Text link `กลับหน้าเข้าสู่ระบบ`
- **States & Micro-interactions:** กดปุ่มหลักจะเรียก `user.reload()`; หากยังไม่ยืนยันให้สั่นการ์ดเบาๆ พร้อม Toast เตือน; มี Countdown บนปุ่มส่งอีเมลซ้ำ
- **Data Contract:** Read/Reload `FirebaseAuth.currentUser.emailVerified`
- **Navigation:** Entry จาก `01_login` / `02_register` → Exit ไป `04_home_hub` หรือ `01_login`

#### Screen 04 — `04_home_hub` · หน้าหลักเรียนรู้ (Home · ภาพ `4-5` · Default Tab `เรียนรู้`)
- **Reference Applied:** **MochiVocab / LingQ** (3-tier Memory Bar) + **Brainscape** (Estimated Time `~2–3 นาที` + Smart Practice) + **Elevate** (Sapphire Hero Card & Donut Ring)
- **Layout Hierarchy:**
  1. **Sapphire Hero Card** (`#3942AD → #252B7A`): คำทักทาย + 3 Status Pills (`🔥 สตรีค`, `⭐ แต้ม`, `🌟 ดาว`) + Mini preview วอลเปเปอร์ปัจจุบัน (แตะเปิด `15_motivational_shop`)
  2. **Progress & Memory Card:** ด้านซ้าย Donut Ring 2 ชั้น (`60% · 3/5 หมวด`) · ด้านขวา 4 ตัวชี้วัดหลัก (คำศัพท์ทั้งหมด, หมวดที่ฝึกแล้ว, คะแนนรวม, รอบฝึก) + **MochiVocab 3-tier Memory Bar** (`จำได้แล้ว 22 · กำลังจำ 16 · คำใหม่ 10`)
  3. **Primary 3D Teal CTA (`Smart Practice`):** `"⚡ เริ่มฝึกคำศัพท์ระดับ A1"` · `"Smart Practice · ~2–3 นาที · 10 คำ (4 ทักษะ)"`
  4. **Quick Cards 2×1:** `คลังคำศัพท์ของฉัน` (`05_categories`) & `ประวัติการฝึก` (`14_score_history`)
  5. **4-Tab Bottom Navigation Bar** (`เรียนรู้` Active)
- **States & Micro-interactions:** Skeleton shimmer ระหว่างโหลด `users/{uid}`; แสดงข้อความต้อนรับผู้ใช้ใหม่เมื่อ `totalSessions == 0`; Pull-to-refresh ซิงค์ยอดแต้ม/สตรีค
- **Data Contract:** Read `users/{uid}` (real-time stream) + aggregate counts จาก `categories` & `words`
- **Navigation:** Defaultหลัง Login → Exit ไป `09_practice_setup`, `05_categories`, `14_score_history`, `15_motivational_shop`, `16_profile_settings`

---

### Row 2: Personalized Vocabulary Studio (`UC-05` .. `UC-07`)

#### Screen 05 — `05_categories` · คลังหมวดหมู่ (`UC-05`, `UC-06` · ภาพ `4-6`, `4-7` · Tab `หมวดหมู่`)
- **Reference Applied:** **MochiVocab** (Mini Mastery Bar per deck) + **TCASter** (Clean Filter Chips)
- **Layout Hierarchy:** Search bar + `+ เพิ่มหมวด` button → Filter chips (`ทั้งหมด`, `เรียนแล้ว`, `สร้างเอง` — `UC-05-02`) → Vertical deck cards (ชื่อ, คำอธิบาย, ป้ายจำนวนคำ `12 / 50 คำ`, ป้ายสถานะ, **Mini Mastery Bar + `"จำได้แล้ว 9/12 คำ"`**, ปุ่ม `แก้ไข` และ `เปิดคำ →`) → 4-Tab Nav Bar
- **States & Micro-interactions:** Empty state เมื่อค้นหาไม่พบหรือยังไม่มีหมวดสร้างเอง; Bottom Sheet เพิ่ม/แก้ชื่อหมวด (`UC-06-03`); Dialog ยืนยันก่อนลบหมวดหมู่
- **Data Contract:** CRUD `users/{uid}/categories/{categoryId}`
- **Navigation:** Entry จาก Tab 1 / `04_home_hub` → Exit ไป `06_vocab_list`

#### Screen 06 — `06_vocab_list` · รายการคำศัพท์ (`UC-07-04` · ภาพ `4-8`)
- **Reference Applied:** **Lingopie** (POS Color-Coding) + **Longdo Dict** (`/IPA/`) + **LingQ** (Memory Status Pill) + **WordUp** (Tap card → `WordDetailSheet`) + **DuoCards** (Swipe Edit/Delete)
- **Layout Hierarchy:** Sub-header (`ชื่อหมวด (จำนวนคำ)` + `เริ่มฝึก →`) → Search bar (ค้นหา **EN และ TH** ได้ทั้งคู่) → Dual buttons (`+ เพิ่มคำศัพท์ด้วยตนเอง` | `✨ ดึงชุดคำ A1 (API)`) → List of `VocabStatusTile`: `word` + `/IPA/` + **POS Pill สีตามชนิดคำ** + `ความหมายไทย` + **Memory Pill (`จำได้แล้ว / กำลังจำ / คำใหม่`)** + ปุ่ม `🔊` TTS, `แก้ไขคำ`, `ลบคำ`
- **States & Micro-interactions:** แตะการ์ดเปิด `WordDetailSheet` (ประโยค A1 + ปุ่มเปิด `dict.longdo.com` ภายนอก); ปัดซ้ายลบ/ปัดขวาแก้ไข; Empty state แนะนำปุ่มเพิ่มเองหรือดึง API
- **Data Contract:** Read/Delete `users/{uid}/categories/{categoryId}/words`
- **Navigation:** Entry จาก `05_categories` → Exit ไป `07_add_edit_word`, `08_datamuse_batch`, `10_quiz_meaning_wallpaper`

#### Screen 07 — `07_add_edit_word` · เพิ่ม / แก้ไขคำศัพท์ (`UC-07-01`, `UC-07-02` · ภาพ `4-9`)
- **Reference Applied:** **Longdo Dict** (External reference helper card) + Clean Validation
- **Layout Hierarchy:** Sub-header (`เพิ่ม / แก้ไขคำศัพท์` + ป้ายหมวด) → Form Card (`คำศัพท์ EN`, `ความหมาย TH`, POS Chips 4 ชนิด, กล่องตรวจคำซ้ำ & แปลอัตโนมัติ) → Primary 3D CTA `บันทึกคำศัพท์ลงหมวดหมู่ ✓` → Destructive button `ลบคำศัพท์นี้ออกจากหมวด` (แสดงเฉพาะโหมดแก้ไข) → **Longdo Dict Reference Card** (เปิดดูคำอ่าน/ความหมายเพิ่มเติมภายนอก)
- **States & Micro-interactions:** Auto-translate พร้อม timeout 5 วินาที และ fallback graceful ให้ผู้ใช้พิมพ์เอง; เตือนเมื่อมีคำซ้ำในหมวดเดียวกัน; Auto-trim ช่องว่าง
- **Data Contract:** Create/Update/Delete `users/{uid}/categories/{categoryId}/words/{wordId}` + อัปเดต `wordCount` ของหมวด
- **Navigation:** Entry จาก `06_vocab_list` → Exit กลับ `06_vocab_list`

#### Screen 08 — `08_datamuse_batch` · ดึงชุดคำศัพท์ A1 (`Datamuse API` · ภาพ `4-10`)
- **Reference Applied:** DuoCards Rapid Vocab Mining (Checklist Batch Import)
- **Layout Hierarchy:** Sub-header (`ดึงชุดคำศัพท์ (API)` + `สูงสุด 50 คำ`) → Batch size selector (`5 / 10 / 20 / 50 คำ`) → Checklist cards (checkbox, EN word, TH meaning · POS) → Sticky Primary 3D Teal CTA `บันทึก N คำที่เลือกลงหมวดหมู่ →`
- **States & Micro-interactions:** Shimmer loading ระหว่างดึง API; Error banner พร้อมปุ่ม `ลองใหม่` เมื่อไม่มีเน็ต (ไม่ขึ้นข้อความ `"คำที่ถูกสุ่ม"` แบบโค้ดเดิม); ป้องกันการเพิ่มคำซ้ำกับที่มีอยู่ในหมวด
- **Data Contract:** Read Datamuse + Translate (with timeout) → Batch write `users/{uid}/categories/{categoryId}/words`
- **Navigation:** Entry จาก `06_vocab_list` → Exit กลับ `06_vocab_list`

---

### Row 3: 4-Skill Vocabulary Retention Loop (`UC-08` · ภาพ `4-11`–`4-16`, `4-21`)

#### Screen 09 — `09_practice_setup` · ตั้งค่าก่อนเริ่มฝึก (`ChooseMode` · ภาพ `4-11`, `4-12`)
- **Reference Applied:** **Brainscape** (Estimated Time) + **Quizlet** (Mode Switch: `ฝึกครบ 4 ทักษะ` vs `Flashcard ปัดการ์ด`)
- **Layout Hierarchy:** Dimmed scrim backdrop (`clip_s09`) → Modal Bottom Sheet (`radius 28px`, drag handle) → 1) เลือกแหล่งคำศัพท์ (`A1 มาตรฐาน` / `คำที่เพิ่มเอง`) → 2) เลือกหมวดฝึก (แสดงจำนวนคำและป้าย `เลือกอยู่`) → **2-Segment Mode Switcher** (`ฝึกครบ 4 ทักษะ (~3 นาที)` | `Flashcard ปัดการ์ด (~1 นาที)`) → Primary 3D CTA `เริ่มรอบการฝึก (10 ข้อ · ~3 นาที) →`
- **States & Micro-interactions:** Disable หมวดที่มี `< 5 คำ` พร้อมแจ้งเหตุผล; แตะฉากหลังหรือลาก Handle ลงเพื่อปิดชีต; หากเลือก `Flashcard ปัดการ์ด` จะเปิดโหมด `QuickFlashcard` overlay สำหรับทบทวนก่อนเข้าควิซ
- **Data Contract:** Read `categories` (filter `wordCount >= 5` สำหรับโหมดสร้างเอง)
- **Navigation:** Entry จาก `04_home_hub` → Exit ไป `10_quiz_meaning_wallpaper` (หรือ Quick Flashcard) / ปิดกลับ `04_home_hub`

#### Screen 10 — `10_quiz_meaning_wallpaper` · Quiz ทายความหมาย + วอลเปเปอร์ (`UC-08` · ภาพ `4-13`, `4-14`, `4-21`)
- **Reference Applied:** **Duolingo** (Feedback Bottom Sheet) + **Brilliant** (1-line Example/Why? bar) + Frosted Glass WCAG AA Scrim
- **Layout Hierarchy:** Full-bleed equipped wallpaper (`clip_s10`) → Floating frosted top bar (`‹ ออก`, `คำศัพท์ 1/10`, `+1 แต้ม`) → Progress bar → Frosted Word Card (`noun` pill, `Map`, `🔊 ฟังเสียง`) → 4 Frosted Choice Cards → **Feedback Bottom Sheet** (สถานะถูก/ผิด, เฉลยสั้น, 2 กล่องสรุป `คำตอบที่เลือก` | `รางวัลที่ได้`, **แถบตัวอย่างประโยค 1 บรรทัด `"💡 Ex: I use a map to travel."`**, CTA `ไปฝึกพูดออกเสียงคำนี้ →`)
- **States & Micro-interactions:** Audio + Haptic light/medium ตามถูก/ผิด; เปลี่ยนสีกรอบ/พื้นตามผล; รองรับ `Comfort Mode` เพิ่มความทึบแผ่นรองหลังการ์ดเป็น `97%` เพื่อให้อ่านสบายตาสูงสุด
- **Data Contract:** Read `equippedWallpaper` + session words → Buffer round score & word stats (`correctCount` / `wrongCount`)
- **Navigation:** Entry จาก `09_practice_setup`, `06_vocab_list` → Exit ไป `11_speak_practice` หรือ `09_practice_setup`

#### Screen 11 — `11_speak_practice` · ฝึกออกเสียงคำศัพท์ (`STT/TTS` · ภาพ `4-15`)
- **Reference Applied:** **ELSA Speak** (Phoneme/Letter Accuracy Chips + Score %)
- **Layout Hierarchy:** Sub-header (`ขั้น 2/4`) → Dark Acoustic Card (`#171C36`, คำศัพท์, `/mæp/ · แผนที่ (noun)`, waveform bars) → STT Result Card (Checkmark circle, คำที่ได้ยิน, **แถบชิปคะแนนรายตัวอักษร/พยางค์ `M ✓ · a ✓ · p ✓ · 96% ชัดเจน`**) → Secondary button `🔊 ฟังเสียงต้นฉบับอีกครั้ง (TTS)` → Primary 3D CTA `ฝึกพูดซ้ำ / ไปต่อเกมเรียงคำ →` → Ghost button `ข้ามขั้นตอนนี้ชั่วคราว (ไม่สะดวกใช้ไมค์)`
- **States & Micro-interactions:** Idle / Listening (waveform pulse) / Matched (Teal) / Retry (Amber); อนุญาตข้ามได้โดยไม่หักคะแนน
- **Data Contract:** Runtime STT/TTS only; บันทึก flag `spokenPassed` ใน session state
- **Navigation:** Entry จาก `10_quiz_meaning_wallpaper` → Exit ไป `12_word_scramble`

#### Screen 12 — `12_word_scramble` · เกมเรียงตัวอักษร (`Scramble` · ภาพ `4-16`)
- **Reference Applied:** Duolingo Tactile Keycaps + Micro-hint
- **Layout Hierarchy:** Sub-header (`ขั้น 3/4`) → Progress Bar `75%` → Clue Card (`"แผนที่"`, `noun · 3 ตัวอักษร`) → Target Slots (3D Indigo Keycaps `M a p`) → Scrambled Pool Tiles → Amber Tip Banner → Primary 3D CTA `ตรวจสอบคำตอบและไปต่อ →` → Secondary button `เริ่มเรียงตัวอักษรใหม่`
- **States & Micro-interactions:** แตะตัวอักษรสลับระหว่างคลังกับช่องคำตอบพร้อม Haptic; แสดงสีเขียว/แดงทันทีเมื่อกดตรวจ
- **Data Contract:** Update session word correctness buffer
- **Navigation:** Entry จาก `11_speak_practice` → Exit ไป `13_sentence_builder`

---

### Row 4: Contextual Sentence, Results & Motivational System (`UC-08`–`UC-10`)

#### Screen 13 — `13_sentence_builder` · เรียงประโยคบริบท (`Context` · ภาพ `4-17`)
- **Reference Applied:** **Lingopie** (POS Color-Coding chips) + **Brilliant** (Grammar Tip bar) + **Offline A1 Engine** (แก้บั๊ก `ngrok` ตาย)
- **Layout Hierarchy:** Sub-header (`ขั้น 4/4`) → Progress Bar `100%` (Teal) → Target Sentence Meaning Card (ป้าย `"✓ ทำงานแบบออฟไลน์ในแอป 100%"`) → Answer Tray (**`TactileWordChip` แยกสีตาม POS**: `noun` น้ำเงิน · `verb` เขียว · function เทา) → Remaining Word Bank → Amber A1 Grammar Tip (`"Subject + Verb + Object · สีน้ำเงิน = คำนาม · สีเขียว = คำกริยา"`) → Primary 3D CTA `ตรวจสอบความถูกต้องของประโยค →` → Secondary button `ล้างประโยคเพื่อเรียงใหม่`
- **States & Micro-interactions:** Fallback template ทำงานอัตโนมัติ 100% สำหรับคำศัพท์ที่ผู้ใช้เพิ่มเอง; แตะชิปเพื่อใส่/นำออกได้ทันที; Feedback Bottom Sheet เมื่อตอบครบ
- **Data Contract:** Read Local Curated A1 Sentence Bank + Template Builder → Finalize session score buffer
- **Navigation:** Entry จาก `12_word_scramble` → Exit ไป `14_score_history`

#### Screen 14 — `14_score_history` · ผลลัพธ์และประวัติการฝึก (`UC-08-03` · ภาพ `4-18`)
- **Reference Applied:** **MochiVocab** (Retention promotion highlight) + **Airlearn / Knowt** (Positive Celebration)
- **Layout Hierarchy:** Sub-header (`ผลลัพธ์และประวัติการฝึก` + `รอบที่ N`) → Teal Hero Result Card (วงแหวน `8/10 · 80%`, ป้ายถูก/ผิด, แต้มที่ได้, คะแนนรวม, **ไฮไลต์ `"🎉 เลื่อนขั้น 'จำได้แล้ว' +3 คำ"`**) → รายการประวัติการฝึกย้อนหลัง (หมวด, วัน-เวลา, คะแนน, รางวัลแต้ม/ดาว) → Primary 3D CTA `ฝึกหมวดนี้อีกครั้ง ↻` → Secondary button `กลับสู่หน้าหลักเรียนรู้`
- **States & Micro-interactions:** Atomic Firestore transaction เขียน `history`, อัปเดต `points`, `totalPoints`, `stars` (`+1` เมื่อ `10/10`), `streakDays` และ `masteryLevel` ต่อคำ; เมื่อเปิดจาก Home จะแสดงเฉพาะประวัติรวม
- **Data Contract:** Write/Read `users/{uid}` + `users/{uid}/history` + update `words.masteryLevel`
- **Navigation:** Entry จาก `13_sentence_builder`, `04_home_hub`, `16_profile_settings` → Exit ไป `10_quiz_meaning_wallpaper` หรือ `04_home_hub`

#### Screen 15 — `15_motivational_shop` · ร้านค้ารางวัลวอลเปเปอร์ (`UC-10` · ภาพ `4-19` · Tab `ร้านค้า`)
- **Reference Applied:** Clean Rewards Storefront (แก้ปัญหาโค้ดเดิมไม่แสดง Owned/Equipped)
- **Layout Hierarchy:** Title + Wallet Hero Card (`⭐ แต้มใช้แลก: 53 แต้ม` — ระบุชัด `"ไม่หักจากคะแนนสะสมรวม"` | `🌟 ดาวพิเศษ: 3 ดาว`) → Segmented Filter (`ทั้งหมด (4 ธีม)` | `เป็นเจ้าของแล้ว (2)`) → Grid 2×2 Preview Wallpaper (`Sunset Horizon` = กำลังใช้งาน ✓, `Midnight Aurora` = แลกแล้ว · กดใช้, `Mint Breeze` = 50 แต้ม, `Starlight Gold` = 3 ดาว) → Amber Banner แนะนำวิธีรับดาว → 4-Tab Nav Bar
- **States & Micro-interactions:** Dialog ยืนยันก่อนแลกด้วยแต้ม/ดาว; ใช้ Transaction ป้องกันแต้มติดลบ; กดการ์ดที่แลกแล้วเพื่อ Preview หรือสลับใช้งานทันทีโดยไม่หักแต้มซ้ำ
- **Data Contract:** Read/Transaction update `users/{uid}` (`points`, `stars`, `ownedWallpapers`, `equippedWallpaper`)
- **Navigation:** Entry จาก Tab 3 / `04_home_hub` / `16_profile_settings` → Exit ทดลองดูใน `10_quiz_meaning_wallpaper` หรือสลับแท็บ

#### Screen 16 — `16_profile_settings` · โปรไฟล์และการตั้งค่า (`UC-04`, `UC-09` · ภาพ `4-4`, `4-20` · Tab `ตั้งค่า`)
- **Reference Applied:** **Promova** (1-Tap Comfort Reading Mode Toggle) + Bento Stats Grid
- **Layout Hierarchy:** Centered Profile Card (Avatar, ชื่อ-นามสกุล, อายุ, อีเมลยืนยันแล้ว, สรุปคะแนน/แต้ม/สตรีค) → Bento Stats 2×2 (`แต้มใช้แลก`, `ดาวพิเศษ`, `คะแนนรวม`, `จำนวนรอบ`) → Settings List 4 แถว:
  1. `แก้ไขชื่อ-นามสกุล และอายุ` (`UC-04`)
  2. `เปลี่ยนวอลเปเปอร์หน้าฝึกคำศัพท์` (`15_motivational_shop`)
  3. `ดูประวัติการฝึกและคะแนนย้อนหลัง` (`14_score_history`)
  4. **👁️ `โหมดอ่านสบายตา (ครีมอุ่น + ตัวใหญ่)`** — iOS Toggle Switch (`Promova Comfort Mode`)
  → Destructive CTA `ออกจากระบบ` → 4-Tab Nav Bar
- **States & Micro-interactions:** สลับ Comfort Mode แล้วอัปเดต `ThemeData` ทั้งแอปทันทีพร้อมบันทึกลง `SharedPreferences` + Firestore; Bottom Sheet แก้ไขชื่อ/อายุ; Dialog ยืนยันก่อนออกจากระบบ
- **Data Contract:** Read/Update `users/{uid}` (`fullName`, `age`, `comfortMode`, `equippedWallpaper`)
- **Navigation:** Entry จาก Tab 4 → Exit ไป `15_motivational_shop`, `14_score_history`, `01_login`
