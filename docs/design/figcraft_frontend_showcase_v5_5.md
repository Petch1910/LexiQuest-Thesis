# ต้นแบบ Frontend · Version 5.5: Lumina Unified Signature (Craft & Delight Edition)

> [!TIP]
> **V5.5 ยกระดับจาก V5 ตรงไหนบ้าง? (ไม่ทับไฟล์ V1–V5 และคงความเป็นเอกภาพ Lumina Daylight 100%)**
> V5 วางรากฐานความเป็นเอกภาพ, หน้าล็อกอินธรรมชาติ และร้านค้า 4 ระดับไว้ดีมากแล้ว — ใน **V5.5** จึงลงรายละเอียดงานคราฟต์ระดับ Flagship (Craft & Micro-Delight) เพิ่มขึ้นอีก **10 จุด** เพื่อให้แอป "มีชีวิต น่ากด และกระตุ้นให้อยากกลับมาฝึกทุกวันจริง" โดยไม่เพิ่มสเกลนอกขอบเขตวิจัยแม้แต่น้อย!

---

## 1. สรุป 10 จุดอัปเกรดงานออกแบบ UX/UI ใน V5.5 (เทียบ V5 → V5.5)

| # | หน้าจอที่อัปเกรด | สิ่งที่เพิ่ม/ขัดเกลาใน V5.5 | ผลลัพธ์ด้าน UX & แรงจูงใจ |
| :--- | :--- | :--- | :--- |
| **1** | **ทุกหน้า (`01–20`)** | **Porcelain Specular Rim + ปุ่ม Tactile 3D Lip (`3px`)** บนปุ่มหลักและช่องสะกดคำ | ให้สัมผัสน่ากดเหมือนปุ่มจริง (แบบ Duolingo/Elevate แต่คุมโทนสุขุมพรีเมียม) |
| **2** | **`03` กู้รหัส & ยืนยัน** | เพิ่ม **กล่องกรอกรหัส OTP 6 หลัก** พร้อมเคอร์เซอร์สถานะ + ป้ายนับถอยหลัง 60 วินาที | ใช้งานจริงได้ทั้งกดลิงก์ในอีเมลหรือกรอกรหัส 6 หลัก สอดคล้องความคุ้นเคยผู้ใช้ไทย |
| **3** | **`04` หน้าหลักวันนี้** | เพิ่ม **แถบสตรีค 5 วัน (`จ อ พ พฤ ศ`)** + **กองการ์ด 3 มิติซ้อน 3 ชั้น** ใต้การ์ดคำศัพท์วันนี้ + ตัวเลข **`เหลือ 18 น.`** บนแคปซูลช่วงเวลาทอง | เห็นความต่อเนื่องทันทีใน 0.5 วินาที และรู้ทันทีว่าการ์ดคำศัพท์ปัดโต้ตอบได้จริง |
| **4** | **`05` คลังหมวดหมู่** | เพิ่ม **วงแหวนเปอร์เซ็นต์ความจำ (`75% / 60% / 40% / 33%`)** มุมขวาบนของทุกหมวด | เปรียบเทียบความคืบหน้าแต่ละหมวดได้ด้วยสายตาในเสี้ยววินาที |
| **5** | **`06` รายการคำศัพท์** | เพิ่ม **แถบฟิลเตอร์ 1 แตะ** (`ทั้งหมด 12 · ถึงรอบทวน 3 · คำใหม่ 2 · จำแม่น 5`) | กรองเฉพาะคำที่ถึงรอบทบทวนหรือคำที่ยังไม่แม่นได้ทันทีไม่ต้องเลื่อนหา |
| **6** | **`07` รายละเอียดคำ** | เพิ่มปุ่ม **ดาวปักหมุดคำสำคัญ (`★`)** มุมขวาบน + ปุ่มฟังเสียง **`ช้า 0.8x`** คู่เสียง US / UK | ปักหมุดคำยากไว้เน้นซ้ำ และฟังสำเนียงช้าชัดๆ สำหรับผู้เรียนระดับพื้นฐาน |
| **7** | **`09` คลังแบบฝึก** | เพิ่มป้าย **เวลาและแต้มที่คาดว่าจะได้** (`~1 น. · +10`, `~2 น. · +25`) บนทุกโหมด | ลดความลังเลก่อนกดเริ่มฝึก (หลักจิตวิทยา Brainscape: รู้เวลาชัด = กล้ากดเริ่มมากขึ้น) |
| **8** | **`10` แฟลชการ์ด & `11` ควิซ** | การ์ดซ้อน 3 ชั้น + ประกายคอมโบลอยข้างการ์ด (`10`) + **น้อง Lexi โผล่หน้ายิ้มเชียร์** บนแผ่นเฉลยคำตอบ (`11`) | สร้าง Emotional Warmth ตอนตอบถูก ให้ความรู้สึกร่วมและไม่แห้งแข็ง |
| **9** | **`12` ฟัง-สะกด · `15` ผลสอบ · `16` สถิติ** | แป้นอักษร **3D Keycap** + ปุ่ม `ช้า 0.8x` (`12`), แถบเทียบ **`สถิติเดิม 00:45 → ใหม่ 00:41`** (`15`), และ **การ์ดคำแนะนำอัจฉริยะ** ใต้ปฏิทิน 28 วัน (`16`) | แปลงกราฟสถิตินิ่งๆ ให้กลายเป็นคำแนะนำที่บอกชัดว่า "ทำอีก 3 คำจะทะลุ 75%" |
| **10** | **`18` ร้านค้า & `19` พรีวิวธีม** | **ตู้เสื้อผ้าน้อง Lexi แบบ 2 การ์ดคู่** (`แว่นอัจฉริยะ · ใส่อยู่ ✓` vs `หมวกบัณฑิต · ★ 2 ดาว`) + **สวิตช์สลับลอง 3 ธีมสด (`Aurora / Sakura / Matcha`)** ในหน้า `19` | สร้างแรงจูงใจสะสมของจริง และให้ทดลองเทียบทุกธีมก่อนตัดสินใจแลกแต้ม |

---

## 2. พรีวิวงานเรนเดอร์จริง V5.5 ครบทั้ง 20 หน้าจอ (6-Slide Carousel)

````carousel
![Master Board V5.5 — 20 Screens Craft & Delight Edition (1940×4940)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/definitive-thesis-20-v5-5.png)
<!-- slide -->
![Row 1: Studio Auth (01–02), 6-Digit OTP Recovery (03) & 5-Day Streak + 3D Deck Daily Home (04)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_5_1_auth_otp_home.png)
<!-- slide -->
![Row 2: Mastery-Ring Categories (05), 1-Tap Filter Vocab List (06), Pin/0.8x Detail (07) & 4-Way Import (08)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_5_2_vocab_rings_import.png)
<!-- slide -->
![Row 3: Time+Reward Exam Hub (09), 3-Layer Kinetic Flashcard (10), Lexi-Reaction Quiz (11) & Keycap Dictation (12)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_5_3_exam_lexiquiz_keycaps.png)
<!-- slide -->
![Row 4: Matching Pairs (13), Tactile Sentence Builder (14), Before→After PB Celebration (15) & Coaching Analytics (16)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_5_4_matching_pb_coaching.png)
<!-- slide -->
![Row 5: Quests & Badges (17), Dual Lexi Wardrobe Shop (18), 3-Theme Swatch Preview (19) & Comfort Settings (20)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v5_5_5_wardrobe_3theme_profile.png)
````

---

## 3. ไฟล์ต้นฉบับ V5.5 ทั้งหมด (ตรวจสอบผ่าน `pytest` 30/30 ทุกรุ่นร่วมกัน + `verify_bundle PASS`)

- **Interactive Clickable Prototype V5.5 (พร้อมแถบ Motion Spec):** [LexiQuest-Thesis-20-v5-5-Prototype.html](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v5-5-Prototype.html)
- **Native FigCraft File V5.5 (2,272 vector nodes):** [LexiQuest-Thesis-20-v5-5.figcraft](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v5-5.figcraft)
- **Master PNG V5.5 (1940×4940):** [definitive-thesis-20-v5-5.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v5-5.png)
- **Master Vector SVG V5.5:** [definitive-thesis-20-v5-5.svg](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v5-5.svg)
- **Generator Script V5.5:** [build_definitive_thesis_20_v5_5.py](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/build_definitive_thesis_20_v5_5.py)
- **Automated Zero-Defect QA Test Suite V5.5:** [test_thesis_20_v5_5_figcraft.py](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/test_thesis_20_v5_5_figcraft.py)
- **เทียบกับรุ่นก่อนหน้า:** [Showcase V5](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v5.md) · [Showcase V4](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v4.md) · [Showcase V3](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v3.md) · [Showcase V2](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v2.md) · [Showcase V1](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase.md)
