# ต้นแบบ Frontend · Version 5: Lumina Unified Signature (6-Agent SE Edition)

> [!IMPORTANT]
> **สรุปการแก้ปัญหาหลักจากฟีดแบ็กทั้งหมดใน Version 5 (แยกไฟล์ใหม่ไม่ทับ V1–V4):**
> 1. **เทมเพลตเดียวเป็นเอกภาพ 100% (`01–18, 20`):** ทุกหน้าจอฐานใช้ภาษาออกแบบเดียวกัน (**Lumina Daylight**: พื้น `#F6F7FB`, การ์ดขาว `#FFFFFF` เส้นขอบละเอียด `#E2E7F2`, สีหลัก Lumina Indigo `#4F46E5`) — ไม่มีหน้าควิซพื้นส้มหรือหน้าฟังเสียงจอดำโดดแยกจากแอป ส่วนหน้า `19` ระบุกรอบชัดเจนว่า **`ตัวอย่างธีมจากร้านค้า`** เพื่อแสดงผลเมื่อผู้ใช้ซื้อธีมใหม่มาเปลี่ยนทั้งแอป
> 2. **แก้หน้าล็อกอินให้ธรรมชาติเหมือนแอปจริง (`01–03`):** ตัดคำว่า `(2 ขั้นตอน)` และลบกล่อง Footer สเปก Android ด้านล่างออกทั้งหมด, เพิ่มลิงก์ **`ลืมรหัสผ่าน?`** ใต้ช่องรหัสผ่านพร้อมหน้า **`ยืนยันตัวตนและกู้รหัสผ่าน`** (`03`) ที่มีตัวนับถอยหลังส่งซ้ำ 60 วินาที
> 3. **ร้านค้าแรงจูงใจที่ "อยากสะสมแต้มมาซื้อจริง" (`18–19`):** ออกแบบโดยทีม BA ตามทฤษฎี **Keller's ARCS × Self-Determination Theory (SDT)** แบ่งเป็น 4 ระดับคุณค่า (ไม่ใช่แค่ขายรูปพื้นหลังนิ่งๆ) โดยแยก **แต้มใช้แลก** ออกจาก **คะแนนสะสมงานวิจัย (ไม่ลดเมื่อซื้อ)**
> 4. **Zero Dev-Jargon QA Gate:** ตัดคำศัพท์เทคนิค/ชื่อ OS/รหัสเอกสารออกจากภายในหน้าจอมือถือทั้งหมด (`100% ภาษาไทยธรรมชาติสำหรับผู้เรียน`) และตรวจล็อกอัตโนมัติด้วย Regex SVG DOM Audit ใน `pytest`
> 5. **กำกับ Movement Animation ครบทั้ง 20 หน้าจอ:** ระบุ Entry, Idle Life, Tap/Gesture Physics และ Flutter Widget ใต้กรอบมือถือทุกหน้าจอ พร้อมแถบ Motion Bar แบบโต้ตอบได้ในไฟล์ HTML Prototype

---

## 1. ผลงานสังเคราะห์จากทีม 6 SE Specialist Sub-Agents

| บทบาท Sub-Agent | การตัดสินใจหลักที่นำมาลงใน Version 5 |
| :--- | :--- |
| **BA (Motivation Analyst)** | ออกแบบเศรษฐกิจร้านค้า **4 ระดับคุณค่า (ARCS × SDT)**: (1) **Full-App Theme Pack** เปลี่ยนสีทั้ง 20 หน้า + เอฟเฟกต์พลิกการ์ด + กรอบการ์ดแชร์ (2) **ชุดน้อง Lexi** (แว่นตา/หมวกบัณฑิต) แสดงบน Home & การ์ดแชร์ (3) **ตัวช่วยฝึกจริง** (โล่รักษาสตรีค / แต้ม x2 15 นาที) (4) **ของเกียรติยศปลดล็อกด้วยดาว ⭐ 10/10** พร้อมแยก Telemetry ไม่ให้ตัวช่วยทำให้ค่า `WMR / SCR / D1-D7` เพี้ยน |
| **PM (Product Strategist)** | ปรับเส้นทาง Auth `01–03` ให้ธรรมชาติ (`เข้าสู่ระบบ`, `ลืมรหัสผ่าน?`, `สร้างบัญชีใหม่`, `กู้รหัสผ่าน/ยืนยันอีเมล`), ล็อกโครง 20 หน้าจอครบ Pure Vocab 6 โหมด + นำเข้า 4 วิธี, และกำหนดพจนานุกรมภาษาไทยที่เป็นมิตรแทนศัพท์เทคนิค |
| **SA (System Architect)** | ออกแบบ `ActiveThemeProvider` (`ThemeExtension<LexiThemeTokens>`) ส่งค่าธีมพร้อม WCAG AA ครอบทั้ง 20 หน้า + เลเยอร์เสริม `Warm Paper` และ `Deep Focus`, ออกแบบ FSM ของ `AuthController` (รองรับ `sendPasswordResetEmail` + คูลดาวน์ 60 วิ) และ `ReviewOutcomeEvent` ชุดเดียวสำหรับทั้ง 6 โหมด |
| **Lead UX/UI Designer** | สร้างระบบสีและสัดส่วน **Lumina Daylight** เดียวกันทุกหน้า (`24px` การ์ด / `18–22px` ปุ่มหลัก / `14–16px` ช่องกรอก), แคปซูลนำทาง 4 แท็บตำแหน่งคงที่ (`หน้าหลัก · คลังคำ · ร้านค้า · โปรไฟล์`) พร้อมไอคอนเวกเตอร์ Duotone 100% และน้อง Lexi แสดงอารมณ์ + สวมไอเทมจริง |
| **Lead Flutter Motion Dev** | กำหนดฟิสิกส์ Impeller 60/120fps 4 ชุด (`springSnappy`, `springBouncy`, `springGentle`, `decelerateMorph`), `HapticFeedback` 3 ระดับ, โหมดลดการเคลื่อนไหว (`Deep Focus / disableAnimations`) และตาราง Animation ครบทั้ง 20 หน้าจอ |
| **QA & UX Auditor** | สร้าง **Zero-Defect Quality Gate** ตรวจสอบอัตโนมัติใน `test_thesis_20_v5_figcraft.py` (Zero Dev Jargon ภายในจอ, มี `ลืมรหัสผ่าน?` หน้า `01`, มีกรอบ `ตัวอย่างธีมจากร้านค้า` หน้า `19`, ฟอนต์ไม่ต่ำกว่า `10px`, ปุ่มหลัก `>=44px`, ไม่ทับไฟล์ V1–V4) |

---

## 2. พรีวิวงานเรนเดอร์จริง V5 ครบทั้ง 20 หน้าจอ (6-Slide Carousel)

````carousel
![Master Board V5 — 20 Unified Screens + Motion Choreography (1940×4940)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/definitive-thesis-20-v5.png)
<!-- slide -->
![Row 1: Clean Login (+ Forgot Password), 1-Page Register, Unified Password Recovery & Living Daily Home](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_1_auth_recovery_home.png)
<!-- slide -->
![Row 2: Direct-Launch Categories, Vocab List, Word Detail & 4-Way Word Import (Manual / CSV-JSON / Fetch 1-50 / A1 Pack)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_2_vocab_4way_import.png)
<!-- slide -->
![Row 3: 6-Mode Exam Hub, 3D Swipe Flashcard, Unified Daylight Quiz & Daylight Audio Dictation](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_3_exam_quiz_dictation.png)
<!-- slide -->
![Row 4: Matching Pairs (3 Hearts), Sentence Builder, Celebration Share Card & Unified Retention Analytics](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_4_matching_celebration_stats.png)
<!-- slide -->
![Row 5: Daily Quests & Mastery Badges, 4-Tier Motivation Shop, Full-App Theme Preview & Comfort/Focus Settings](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_5_quests_shop_theme_profile.png)
````

---

## 3. สเปก Movement & Animation ครบทั้ง 20 หน้าจอ (Flutter Impeller 60/120fps)

### Shared Motion Tokens (`lib/core/motion/motion_tokens.dart`)
- **`springSnappy`** (`stiffness: 520, damping: 32`): ปุ่ม pill, แตะตัวเลือก, สลับแท็บ, สวิตช์
- **`springBouncy`** (`stiffness: 360, damping: 18`): เหรียญรางวัลเด้ง, น้อง Lexi กระโดดดีใจ, ป๊อปอัปทำลายสถิติ
- **`springGentle`** (`stiffness: 180, damping: 24`): Bottom Sheet, การ์ดแฟลชการ์ดคืนตำแหน่ง, การลอยหายใจ
- **`decelerateMorph`** (`Cubic(0.05, 0.7, 0.1, 1.0)`, `320ms`): ขยายการ์ด, เปิดหน้าใหม่, ตัวเลขวิ่งนับขึ้น
- **Haptics & Performance:** แยก 3 น้ำหนัก (`selectionClick`, `lightImpact`, `mediumImpact`), ห้ามวาง `BackdropFilter` ใน `ListView.builder`, หุ้ม loop ด้วย `RepaintBoundary` และปิด Idle Loop อัตโนมัติเมื่อเปิด **โหมดโฟกัส** หรือ `MediaQuery.disableAnimations`

| หน้าจอ | Entry Transition | Ambient / Idle Life | Tap / Gesture Choreography | Flutter Widget / API |
| :--- | :--- | :--- | :--- | :--- |
| **01 เข้าสู่ระบบ** | ฟอร์ม Fade + Slide-Up (`280ms`) | น้อง Lexi ลอยหายใจ (±4dp, 2.8s) | แตะปุ่มยุบ `0.96` (`springSnappy` + `lightImpact`), รหัสผิดสั่นซ้าย-ขวา (`mediumImpact`) | `SlideTransition`, `Transform.scale` |
| **02 สร้างบัญชีใหม่** | `SharedAxisTransition` แนวนอน (X) | แถบ Lexi ด้านล่างกระดิกทัก | โฟกัสช่องกรอกขยายเส้นขอบ Indigo นุ่มๆ, ป้ายยืนยันอีเมล Pop-in | `SharedAxisTransition`, `AnimatedContainer` |
| **03 กู้รหัส/ยืนยัน** | `ScaleIn` วงกลม Lexi | Lexi โบกมือดีใจ + นับถอยหลัง `00:45` ชีพจรเบาๆ | กดยืนยันแล้วไอคอนแปลงเป็นเครื่องหมายถูก (`springBouncy` + `mediumImpact`) | `AnimatedSwitcher`, `TweenAnimationBuilder` |
| **04 หน้าหลักวันนี้** | การ์ดไล่โผล่ (Stagger `40ms`) + วงแหวน 24 ขีดกวาด | แถบเสียงขยับนุ่มๆ + ช่วงเวลาทองเรืองขอบจาง | ปัด/พลิกการ์ดคำศัพท์ 3 มิติ (`rotateY`) บนหน้าหลัก, ปัดสลับการ์ดสถิติซ้อน | `Matrix4.rotateY`, `PageView`, `CustomPainter` |
| **05 คลังหมวดหมู่** | `FadeThroughTransition` | แถบจำแม่น 5 ขีดวิ่งเติมทีละขั้น | แตะปุ่มลัด `ทวนด่วน/ฟัง-สะกด` เด้งรับนิ้ว, แตะหมวดขยาย Morph เข้าหน้าคำศัพท์ | `OpenContainer`, `AnimatedScale` |
| **06 รายการคำศัพท์** | ขยาย `OpenContainer` ต่อเนื่องจากหน้า 05 | จุดแดง `ถึงรอบทบทวนวันนี้` กะพริบนุ่ม (1.8s) | กดปุ่มลำโพงเกิดคลื่น Ripple + ลากซ้ายเพื่อแก้ไข/ลบ | `Hero`, `GestureDetector`, `AnimatedOpacity` |
| **07 รายละเอียดคำ** | `Hero` คำศัพท์ขยายเข้ากล่องหัว Indigo | แถบความแม่นยำ 20 ช่องวิ่งไล่สีทีละขีด | ปุ่มเสียง US/UK เด้งพร้อมคลื่น, ชิปตระกูลคำศัพท์ยุบรับนิ้ว | `Hero`, `TweenAnimationBuilder`, `CustomPainter` |
| **08 เพิ่มคำ 4 วิธี** | เลื่อนขึ้นจากล่าง (`springGentle`) | ป้ายสถานะพบ 3 คำกะพริบพร้อมใช้งาน | สลับ 4 แท็บโค้งมุม Morph ลื่น, รายการตัวอย่างคำไหลเรียงลง (Cascade) | `AnimatedContainer`, `AnimatedList` |
| **09 คลังแบบฝึก** | `SharedAxisTransition` (Z) + การ์ด 2×3 เด้งเข้า | เปลวไฟคลินิกซ่อมคำผิดไหวเบาๆ + เข็มนาฬิกากระดิก | กดการ์ดโหมดเอียงรับแรงกด (`springSnappy` + `lightImpact`) | `SharedAxisTransition`, `Transform` |
| **10 แฟลชการ์ด** | แจกการ์ดเข้ากอง (`springGentle`) | การ์ดใบหลังเอียงแง้ม `-3.5°` แบบ Parallax | ลากการ์ดเอียงตามนิ้ว + ปล่อยเด้งด้วย `SpringSimulation`, แตะพลิก 3 มิติ, ปุ่มประเมินขยายเต็มเม็ด | `GestureDetector`, `Matrix4.rotateY`, `SpringSimulation` |
| **11 ควิซ 4 ตัวเลือก** | Fade + Scale การ์ดคำถาม | หลอดความคืบหน้าไหลนุ่ม | ตอบถูกพื้นเปลี่ยนเขียวมินต์ + ประกายคอมโบ + แผ่นเฉลยเด้งจากด้านล่าง | `AnimatedSlide`, `AnimatedContainer` |
| **12 ฟังและสะกดคำ** | Fade-In + เส้นคลื่น Sine วาดตัวเอง | คลื่น Sine เคลื่อนเฟสต่อเนื่อง + วงลำโพงเต้นตามเสียง | แตะฟังเสียงเกิดคลื่น Ripple, ตัวอักษรดีดลงช่อง (`springBouncy`), ชิปเช็กเสียงโผล่เรียง | `CustomPainter` (Sine Wave), `AnimatedSwitcher` |
| **13 จับคู่คำศัพท์** | คอลัมน์ EN (ซ้าย) / TH (ขวา) สไลด์เข้าหากัน | หัวใจเต้นตึกตักเมื่อเหลือ ≤2 ดวง + นาฬิกาเดิน | จับคู่ถูกการ์ดเด้งล็อกสีเขียว (`springBouncy`), ผิดสั่นแดง + หัวใจร้าว (`mediumImpact`) | `AnimatedContainer`, `Transform.translate` |
| **14 เรียงประโยค** | `SharedAxisTransition` (X) | กรอบคำใบ้เรืองแสงบางๆ | ชิปคำบินเป็นเส้นโค้งจากคลังด้านล่างขึ้นลงช่องประโยค (`springSnappy` + `selectionClick`) | `OverlayEntry`, `TweenAnimationBuilder` |
| **15 สรุปผลสอบ** | การ์ดพลิกตั้ง + วงแหวนคะแนน 24 ขีดกวาด | Confetti โปรยรอบการ์ด + น้อง Lexi สวมหมวกบัณฑิตโยกตัว | ตัวเลขแต้ม/เวลาวิ่งนับขึ้นแบบ Odometer (`decelerateMorph` + `mediumImpact`) | `ConfettiWidget`, `CustomPainter`, `TweenAnimationBuilder` |
| **16 สถิติการเรียน** | KPI 3 ช่องวิ่งนับ + กราฟแท่ง 5 ขั้นพุ่งขึ้น | ปฏิทิน 28 วันวิ่งคลื่น Ripple แนวทแยงเบาๆ | แตะจุดวันหรือแท่งกราฟเปิด Tooltip สรุปคำศัพท์วันนั้นแบบ Spring | `CustomPainter`, `OverlayEntry` |
| **17 ภารกิจ/เหรียญ** | `SharedAxisTransition` (Y) + แถบ XP เติม | แสงสะท้อนพาดผ่านเหรียญรางวัล (Sheen) | กด `รับ +15` ปุ่มแปลงเป็น `รับแล้ว ✓` พร้อมเหรียญลอยขึ้นกระเป๋า (`springBouncy`) | `CustomPainter` (Sheen), `AnimatedSwitcher` |
| **18 ร้านค้ารางวัล** | `FadeThroughTransition` | ดาว `⭐` และโล่ `🛡` วิบวับเบาๆ ทุก 4 วินาที | แตะการ์ดธีมขยาย `Hero` ไปหน้าพรีวิว, กดแลกตัวช่วยมีคลื่นยืนยัน + ยอดแต้มลดนุ่มๆ | `Hero`, `TweenAnimationBuilder`, `AnimatedScale` |
| **19 ตัวอย่างธีม** | `Hero` ขยายเต็มจอ + Crossfade สีธีม | อนุภาคแสงดาวลอยเอื่อยใน `RepaintBoundary` | ลองแตะตัวเลือกทดสอบสีจริงได้ทันที, กดติดตั้งแล้วทั้งแอปเปลี่ยนผ่าน `AnimatedTheme` | `Hero`, `AnimatedTheme`, `CustomPainter` |
| **20 โปรไฟล์/ตั้งค่า** | `FadeThroughTransition` | น้อง Lexi หายใจสงบ | สลับสวิตช์ **โหมดอ่านสบายตา & โหมดโฟกัส** เปลี่ยนโทนกระดาษอุ่นทั้งแอปใน `350ms` | `AnimatedTheme`, `Switch.adaptive` |

---

## 4. ตารางเปรียบเทียบครบทั้ง 5 เวอร์ชัน (`V1` – `V5`)

| เวอร์ชัน | จุดเด่นหลัก | ความเป็นเอกภาพของเทมเพลต | แรงจูงใจร้านค้า & ลืมรหัสผ่าน | ไฟล์ Showcase |
| :--- | :--- | :--- | :--- | :--- |
| **V1** | Porcelain Lumina + AllTCAS พื้นฐาน | ดี | วอลเปเปอร์พื้นฐาน | [Showcase V1](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase.md) |
| **V2** | Editorial 60-30-10 + iOS 26 Liquid Glass | ดีมาก | Dynamic Seed Wallpaper | [Showcase V2](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v2.md) |
| **V3** | Spatial Liquid Glass + Serpentine Path + Live Pop-ups | ดีมาก (สไตล์ iOS) | Shield Quick Pop-up + Wallpaper | [Showcase V3](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v3.md) |
| **V4** | 9-OEM Flagship Android + 6 โหมด Exam + 4-Way Import | ผสมหลายโทนในบางหน้า (Quiz/Dictation) | เน้นโชว์ความหลากหลาย Android | [Showcase V4](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v4.md) |
| **V5 (แนะนำสูงสุด)** | **Lumina Unified Signature (6-Agent SE) + 6 โหมด Exam + 4-Way Import + 20-Screen Motion Spec** | **เอกภาพ 100% ทุกหน้าฐาน (`01–18, 20`) + `19` พรีวิวธีมร้านค้าชัดเจน** | **ครบ 4 ระดับ (Full-App Theme · ชุด Lexi · ตัวช่วยฝึก · ดาว ⭐) + มี `ลืมรหัสผ่าน?` + Zero Dev Jargon** | **ไฟล์นี้ (V5)** |

---

## 5. ไฟล์ต้นฉบับ V5 ทั้งหมด (ตรวจสอบผ่าน `pytest` 25/25 ทุกรุ่นร่วมกัน + `verify_bundle PASS`)

- **Interactive Clickable Prototype V5 (พร้อมแถบแสดง Motion Animation ทุกหน้า):** [LexiQuest-Thesis-20-v5-Prototype.html](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v5-Prototype.html)
- **Native FigCraft File V5 (1,963 vector nodes):** [LexiQuest-Thesis-20-v5.figcraft](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v5.figcraft)
- **Master PNG V5 (1940×4940):** [definitive-thesis-20-v5.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v5.png)
- **Master Vector SVG V5:** [definitive-thesis-20-v5.svg](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v5.svg)
- **Generator Script V5:** [build_definitive_thesis_20_v5.py](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/build_definitive_thesis_20_v5.py)
- **Automated Zero-Defect QA Test Suite V5:** [test_thesis_20_v5_figcraft.py](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/test_thesis_20_v5_figcraft.py)
