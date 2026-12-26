# ต้นแบบ Frontend · LexiQuest-Thesis 2569 (20-Screen Porcelain Lumina + iOS 18 Bento)

ยกเครื่องดีไซน์จากภาพขาว-เขียวแบบเรียบ ๆ ให้เป็น **Porcelain Lumina + iOS 18 Widget Bento + Aurora Layered Depth** (ไล่สี Aurora Sapphire-Violet, Golden Time Sunset, Nebula Acoustic Dark, Frosted Glassmorphism และมาสคอตเรขาคณิต **Lexi** 4 อารมณ์) — ออกแบบตรงตามเอกสาร [sa_system_architecture_2569.md](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/sa_system_architecture_2569.md) **ครบทั้ง 5 โมดูลแกนหลัก / 14 Use Cases (`UC-01`–`UC-14`) / 20 หน้าจอ (5 แถว × 4 คอลัมน์)** พร้อม **Floating Translucent 4-Tab Pill Dock** (`หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า`)

- **ไฟล์ต้นฉบับที่เปิด/ทดสอบได้ทันที:**
  - บอร์ดรวม SVG: [definitive-thesis-20-screens.svg](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-screens.svg)
  - บอร์ดรวม PNG (`1940 × 4780`): [definitive-thesis-20-screens.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-screens.png)
  - ไฟล์ Native FigCraft (`1,664 nodes`): [LexiQuest-Thesis-20.figcraft](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20.figcraft)
  - Prototype คลิกทดสอบบนเบราว์เซอร์ (20 หน้า + 4 แท็บ): [LexiQuest-Thesis-20-Prototype.html](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-Prototype.html)
  - ภาพแยกทั้ง 20 หน้าจอ: [docs/design/frames_20](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/frames_20)
  - เอกสารสถาปัตยกรรม SA: [sa_system_architecture_2569.md](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/sa_system_architecture_2569.md)

---

## 1. ภาพเรนเดอร์จริง (Carousel 6 สไลด์: บอร์ดรวม + ซูมแยกทั้ง 5 แถว)

````carousel
![ภาพรวมทั้งหมด: 20-Screen Modern iOS 18 Widget-First Blueprint (1940 × 4780)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/definitive-thesis-20-screens.png)
<!-- slide -->
![ROW 1: Auth, Lexi Mascot & iOS 18 Widget Bento Home (Screen 01–04)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_1_auth_widget_home.png)
<!-- slide -->
![ROW 2: Personalized Vocab Studio & Word Detail (Screen 05–08)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_2_vocab_word_detail.png)
<!-- slide -->
![ROW 3: Flashcard Swipe & Practice Entry (Screen 09–12)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_3_flashcard_quiz_speak.png)
<!-- slide -->
![ROW 4: Bokseub Letter-Diff, POS Sentence, Share Card & Analytics (Screen 13–16)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_4_diff_sentence_analytics.png)
<!-- slide -->
![ROW 5: Quests/Badges, Streak Freeze Shop, Cyber Midnight Preview & Comfort Mode (Screen 17–20)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_5_motivation_settings.png)
````

---

## 2. แผนผังเชื่อมโยงทั้ง 20 หน้าจอ (4-Tab Floating Pill Dock)

```mermaid
flowchart LR
    S01["01 Login"] --> S02["02 Register"] --> S03["03 Verify"] --> S04["04 Widget Home"]
    S01 --> S04

    S04 --> S05["05 Categories"]
    S05 --> S06["06 Vocab List"]
    S06 --> S07["07 Word Detail"]
    S06 --> S08["08 Add / Import"]

    S04 --> S09["09 Setup Sheet"]
    S09 --> S10["10 Flashcard Swipe"]
    S09 --> S11["11 Quiz Wallpaper"]
    S10 --> S11 --> S12["12 Nebula Speak"] --> S13["13 Diff Scramble"] --> S14["14 POS Sentence"] --> S15["15 Score & Share"] --> S16["16 Analytics Charts"]

    S04 --> S17["17 Quests & Badges"]
    S04 --> S18["18 Shop + Shield"] --> S19["19 Cyber Preview"] --> S11
    S04 --> S20["20 Profile & Comfort"]
    S20 --> S17
    S20 --> S16
    S20 --> S01
```

---

## 3. ตารางจับคู่ทั้ง 20 หน้าจอกับ Reference & SA Use Case

| # | ID | Use Case | ไฮไลต์ดีไซน์ & Reference ที่ดึงมาใช้ |
| :---: | :--- | :--- | :--- |
| **01** | `01_login` | `UC-01` | Aurora top wash + **Lexi Mascot (`happy`)** + การ์ดเข้าสู่ระบบกระจกฝ้าจัดกึ่งกลาง |
| **02** | `02_register` | `UC-02` | ฟอร์ม 2 ขั้นตอน + Progress Bar ม่วงไวโอเลต + การ์ดแนะนำ Lexi |
| **03** | `03_verify_email` | `UC-03` | **Lexi (`cheering`)** + ป้ายนับถอยหลังส่งลิงก์ใหม่ + ปุ่ม 3D Teal |
| **04** | `04_ios_widget_home` | `UC-09/12/13` | **iOS 18 Bento Grid:** `4×2` **Golden Time Sunset Widget**, `2×2` **5-Level FSRS Bars (MochiVocab)**, `2×2` **Daily Quests & Shield**, ปุ่ม Flashcard/4 ทักษะ |
| **05** | `05_categories` | `UC-05/06` | การ์ดหมวดหมู่ไอคอนสี + **5-Segment Mini Mastery Bars** + ชิปกรอง |
| **06** | `06_vocab_list` | `UC-07-04` | ค้นหา EN/TH + **Lingopie POS Color-Coding** + **5-Dot FSRS Lv.1–5** + `/IPA/` + TTS |
| **07** | `07_word_detail` | `UC-07` | Hero **`air · port`** (`Hanzi Chunking`), เสียง US/UK, **FSRS Stability Gauge**, **Yomitan Lemma chips**, ตัวอย่าง A1, ปุ่มเปิด **Longdo Dict** |
| **08** | `08_add_edit_import` | `UC-07-01/02` | สลับโหมด `เพิ่ม/แก้คำเอง` | `ดึง API (1–50)` + ชิป POS สี + Checklist Datamuse |
| **09** | `09_practice_setup` | `UC-08/11` | Modal Sheet + คิว Golden Time + **2 การ์ดโหมดสีสด** (`Flashcard ~1 นาที` / `4 ทักษะ ~3 นาที`) |
| **10** | `10_flashcard_swipe` | `UC-11` | **3D Stacked Swipe Cards** (`Quizlet` + `flutter_card_swiper`) เอียงพร้อมขอบเขียวมรกต + `x1.5 COMBO` + 4 ปุ่ม FSRS |
| **11** | `11_quiz_wallpaper` | `UC-08` | **Sunset Aurora Wallpaper** + การ์ดกระจกฝ้า + Feedback Sheet พร้อมตัวอย่าง 1 บรรทัด (`Brilliant`) |
| **12** | `12_speak_practice` | `UC-08` | **Dark Nebula Acoustic Stage** + คลื่นเสียง 3 สี + **ELSA Phoneme Chips (`M ✓ a ✓ p ✓ · 96%`)** |
| **13** | `13_word_scramble_diff` | `UC-08` | **Bokseub Letter-Diff 3D Keycaps** (`M ✓`, `p ⇄`, `a ⇄`) + แถบอธิบายตัวที่สลับกัน |
| **14** | `14_sentence_builder` | `UC-08` | **Offline A1 Sentence Engine** + ชิปคำสีตาม POS (`Lingopie`) + ตำนานสีไวยากรณ์ |
| **15** | `15_score_share_card` | `UC-14` | **การ์ดแชร์ผล 9:16** (`Aurora` + **Lexi `proud`** + `8/10` + `+120 XP` + สตรีค + `จำได้แล้ว +3 คำ`) |
| **16** | `16_retention_analytics` | `UC-12` | 3 KPI Bento (`WMR 68%`, `SCR 92%`, `84%`) + **กราฟ 5 ระดับ FSRS** + **กราฟ 7 วัน (`YPT/Forest`)** |
| **17** | `17_quests_badges` | `UC-13` | แบนเนอร์ `Lv.4 Word Explorer` + **3 Daily Quests** + **4 เหรียญตรา (2×2)** |
| **18** | `18_motivational_shop` | `UC-10` | กระเป๋าแต้ม/ดาว/โล่ + **การ์ด Streak Freeze Shield (25 แต้ม)** + **2×2 Wallpaper Grid** (`Sunset`, `Cyber`, `Sakura`, `Starlight`) |
| **19** | `19_wallpaper_preview` | `UC-10` | พรีวิวเต็มจอ **Cyber Midnight Aurora** + การ์ด Quiz กระจกฝ้าผ่านคอนทราสต์ WCAG AA |
| **20** | `20_profile_comfort_settings` | `UC-04/14` | โปรไฟล์ + Bento 2×2 สถิติ + เมนูภารกิจ/สถิติ + สวิตช์ **Promova Comfort Mode (ครีมอุ่น + ตัวใหญ่)** |
