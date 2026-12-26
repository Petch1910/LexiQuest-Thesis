# ต้นแบบ Frontend · Version 4: Flagship Android 2026 (9-OEM Synthesis)

> [!TIP]
> **ทำไมต้องมี Version 4 (Android-Native 2026)?**
> ในเล่มวิจัย (`docs/thesis_2567.md §1.3.1.3.1`) ระบุกลุ่มเป้าหมายหลักชัดเจนว่าเป็น **สมาร์ตโฟนระบบปฏิบัติการ Android** แทนที่จะยึดเฉพาะสไตล์ iOS (V1–V3) เราจึงสำรวจเทมเพลต Widget, ฟิสิกส์การเคลื่อนไหว และ Layout จากเรือธงฝั่ง Android ทั้ง **9 ค่ายหลักปี 2025–2026** แล้วนำมาสังเคราะห์เป็น **V4 แบบไม่ทับไฟล์ V1 / V2 / V3** เพื่อให้นำมาเทียบตัดสินใจได้ชัดเจนก่อนเริ่มเขียน Flutter จริง!

---

## 1. ตารางสังเคราะห์ 9 ค่ายเรือธง Android 2025–2026 (Multi-OEM Research Matrix)

| ค่าย / OS (2025–2026) | จุดแข็งหลักด้าน Layout & Widget | การประยุกต์ใช้จริงใน LexiQuest V4 (Zero Bloat) | หน้าจอที่เห็นชัดใน V4 |
| :--- | :--- | :--- | :--- |
| **Google Pixel** (Android 16 · Material 3 Expressive) | Tonal Surface Stepping (`#F7F5F2 → #FFFFFF → #ECE9E4`), รูปทรงเรขาคณิตออร์แกนิก (Scallop/Clover), **Floating Pill Toolbar**, Connected **SplitButton / ButtonGroup**, **Wavy Progress** | แถบนำทางแคปซูลลอย, ปุ่ม SplitButton ไร้รอยต่อ, ปุ่ม FSRS กดแล้วขยายเต็มเม็ด, แถบคลื่นเสียงฝึกฟัง-สะกด และเหรียญรูปทรง M3E | `01`, `04`, `09`, `10`, `12`, `17` |
| **Samsung** (One UI 7 / 8) | แบ่งโซน **Viewing Top 35% / Interaction Bottom 65%**, **Bottom Now Bar** แคปซูลด้านล่างนิ้วโป้ง, **Segmented Grouped Cards** (มุมนอก `24dp` / รอยต่อใน `6dp` ไร้เส้นคั่น) | ย้ายช่องค้นหา + Now Bar + ปุ่มหลักลงครึ่งล่างกดมือเดียวง่าย, การ์ดหมวดหมู่และตั้งค่าเรียงเป็นกลุ่มสะอาดตาไร้เส้นขีดรก | `04`, `05`, `06`, `18`, `20` |
| **HONOR** (MagicOS 9 / 10) | **Large Expandable Folders** (แตะย่อยจากข้างนอกได้เลย), **Magic Capsule**, **Magic Portal** (ลากจัดหมวดริมขอบ), **Circadian Warm Paper** ถนอมสายตา | เพิ่มปุ่มย่อย **Direct-Launch** (`ทวนด่วน 4`, `ฟัง-สะกด`, `↑ ปัดดูคำ`) บนการ์ดหมวดหมู่ ลดขั้นตอนกดเข้า 1–2 ชั้น + โทนอ่านสบายตา Warm Paper | `04`, `05`, `20` |
| **Vivo / Xiaomi** (OriginOS 5 / HyperOS 2) | **Atomic Interactive Cards** (กดโต้ตอบได้ทันทีบนหน้าแรกโดยไม่ต้องเปลี่ยนหน้า) | **Atomic Vocabulary Card** บนหน้า Home: กดฟังเสียง, พลิกคำ, และคัดเกรด (`ทวนใหม่ / จำได้แล้ว`) จบได้ใน 3 วินาทีแบบ Zero-Navigation | `04` |
| **OPPO / OnePlus** (ColorOS / OxygenOS 15–16) | **Fluid Cloud / Aqua Dynamics** แคปซูลสถานะเรียลไทม์ + **Luminous Rendering Engine** (Interruptible Parallel Spring) | รวมร่างกับ Now Bar / Magic Capsule เป็น **Live Study Capsule** + สเปกฟิสิกส์ Flutter `SpringSimulation` กดปัดรัวได้ไม่ค้างคิว | `04`, `10`, `13` |
| **Huawei** (HarmonyOS NEXT) | **Swipe-Up Service Widgets** (โครงสร้างตื้นสุดไม่เกิน 2 ชั้น) + **Volumetric Stacked Cards** (การ์ดซ้อนปัดสลับในช่องเดียว) | การ์ดความจำ FSRS บน Home ซ้อนเป็น **Volumetric Stack** (ปัดสลับดูสถิติย่อยโดยไม่ต้องไถยาว) + ปุ่ม `↑ ปัดดูคำ` (Micro-Peek) | `04`, `05`, `06` |
| **Nothing OS 3.0** | **24-Segment Radial Tick Ring**, ตัวเลข Telemetry Tabular ชัดคม, **Dot-Matrix Heatmap** บนพื้น OLED ดำด้าน | วงแหวนเป้าหมาย 24 ขีดบน Home & หน้าผลสอบ, เกจความแข็งแรง 20 ขีดในหน้า Word Detail, และ **28-Day Dot-Matrix Heatmap** | `04`, `07`, `15`, `16` |
| **Motorola / Sony / Fairphone** (Hello UI / Xperia / FP Gen. 6) | **Fairphone Moments** (โหมดโฟกัสตัดสิ่งรบกวนเหลือ ≤5 อย่าง), ระยะนิ้วโป้งล่าง 35% (`≥52dp`), Haptic แยกน้ำหนักชัดเจน | เพิ่มสวิตช์ **Deep Focus** ในหน้าตั้งค่า (ซ่อน XP/ป้ายกวนใจตอนสอบจริง ลด Cognitive Load) + สเปก `HapticFeedback` 3 ระดับ | `10`, `12`, `20` |

---

## 2. ฟีเจอร์ Exam หลากหลาย & CRUD นำเข้าคำ 4 วิธี (แกะและคัดกรองจาก Repo หลัก)

ปรับขอบเขตให้คุมสเกลปริญญาตรี **100% Pure Vocabulary (ไม่มี AI กล้อง / ไม่มี Pet / ไม่มี PvP)** แต่มีลูกเล่นกระตุ้นแรงจูงใจครบเครื่อง:

| กลุ่มฟีเจอร์ | ไฟล์อ้างอิงจาก Repo หลัก (Read-Only Audit) | หน้าจอที่ปรากฏใน V4 | คุณค่าต่องานวิจัย 2569 |
| :--- | :--- | :--- | :--- |
| **Exam & Practice Arcade (6 โหมด)** | `word_games_screen.dart`, `weakness_clinic_screen.dart` | `09_exam_arcade_hub` | สลับเล่น 6 โหมด + **Weakness Clinic** ซ่อมเฉพาะคำที่ผิดซ้ำ ลดอาการเบื่อแบบฝึกหัดเดิมๆ |
| **Audio Dictation + Spelling Tiles** | `dictation_quiz_screen.dart`, `spelling_tile_field.dart` | `12_audio_dictation` | ฝึกฟังแล้วสะกด + M3E Wavy Progress + เช็ก Phoneme ทีละตัว (Active Recall ระดับสูง) |
| **Matching Pairs (3 หัวใจ ♥♥♥)** | `due_matching_screen.dart` | `13_matching_pairs` | จับคู่ EN↔TH แบบจับเวลา + หัวใจ 3 ดวง + Combo x1.5 กระตุ้น ARCS Attention & Satisfaction |
| **Speed Exam (Personal Best)** | `ghost_shadow_duel_screen.dart` | `15_score_speed_exam` | แข่งกับสถิติเวลาเดิมของตัวเอง (ไม่ใช้ PvP ออนไลน์) ใช้เก็บค่า **Pre-test / Post-test** ได้แม่นยำ |
| **4-Way Word Import (CRUD)** | `custom_wordbook_importer.dart`, `add_multiple_words_screen.dart`, `learning_pack_catalog_screen.dart` | `08_4way_word_import` | เพิ่มคำเข้าหมวดได้ 4 วิธี: **พิมพ์เอง**, **วาง CSV/JSON พร้อม Preview**, **ดึง API 1–50 คำ**, และ **โหลดชุด A1 สำเร็จรูปใน 1 แตะ** |

---

## 3. พรีวิวงานเรนเดอร์จริง V4 ครบทั้ง 20 หน้าจอ (6-Slide Carousel)

````carousel
![Master Board V4 — 20 Screens Overview (1940×4780)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/definitive-thesis-20-v4.png)
<!-- slide -->
![Row 1: Android Auth & Atomic Home (OriginOS Atomic Card · Nothing 24-Tick · HarmonyOS Stack · Live Capsule · M3E SplitButton)](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v4_1_android_atomic_home.png)
<!-- slide -->
![Row 2: One UI 7 Grouped Vocab, HONOR Large Folder Direct-Launch & 4-Way CSV/JSON/API/A1 Import](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v4_2_oneui_vocab_4way_import.png)
<!-- slide -->
![Row 3: Exam Arcade Hub (6 Modes + Clinic + Speed), M3E ButtonGroup Flashcard, Monet Quiz & Wavy Audio Dictation](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v4_3_exam_arcade_dictation.png)
<!-- slide -->
![Row 4: Matching Pairs (3 Hearts), POS Sentence Builder, Speed Exam Personal Best & Nothing Dot-Matrix Analytics](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v4_4_matching_speed_nothing.png)
<!-- slide -->
![Row 5: M3E Organic Badges (Scallop/Clover), Now Bar Shop, Monet Cyber Preview & HONOR Warm Paper / Fairphone Focus Settings](/C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v4_5_m3e_badges_oneui_settings.png)
````

---

## 4. ตารางตัดสินใจเปรียบเทียบทั้ง 4 เวอร์ชัน (`V1` vs `V2` vs `V3` vs `V4`)

| มิติเปรียบเทียบ | **V1: Porcelain Lumina** | **V2: Editorial Lumina 60-30-10** | **V3: iOS 26 Spatial Liquid Glass** | **V4: Flagship Android 2026 (9-OEM)** |
| :--- | :--- | :--- | :--- | :--- |
| **แนวคิดและอัตลักษณ์ OS** | Clean Daylight + AllTCAS + iOS Cards | Editorial 60-30-10 + iOS 26 Liquid Glass | Spatial Depth + Serpentine Path + Live Pop-ups | **Native Android 16 (9-OEM: M3E · One UI · HONOR · OriginOS · Nothing · ColorOS · HarmonyOS · Fairphone)** |
| **จุดเด่นเฉพาะตัว** | เรียบง่าย อ่านง่าย คุ้นมือที่สุด | ไอคอนเวกเตอร์ Duotone 100% + เหรียญ 3D โลหะ + Dynamic Wallpaper Seed | เส้นทาง **Serpentine Learning Path**, Floating HUD Island, โชว์ Pop-up & Celebration Modal สดในหน้า | **Atomic Word Card** ท่องศัพท์ทันทีบน Home, **Live Capsule** ด้านล่างนิ้วโป้ง, **HONOR Large Folder** เปิดย่อย 1 แตะ, **Nothing Dot-Matrix**, **6 โหมด Exam + นำเข้า 4 วิธี** |
| **ความสอดคล้องกับเล่มวิจัย** | สูง (ตรง Android/iOS พื้นฐาน) | สูงมาก (พรีเมียม คุมโทน) | สูงมาก (เด่นเรื่อง Motion & Gamification Pop-up) | **สูงที่สุดสำหรับ Android Target (§1.3.1.3.1)** + ครอบคลุม Exam หลากหลาย & CRUD ครบที่สุด |
| **ประสิทธิภาพบน Android รุ่นกลาง** | ดีมาก (60/120fps) | ดีมาก | ต้องระวัง Blur (`BackdropFilter`) บนมือถือ Android รุ่นประหยัด | **ดีเยี่ยม 120fps เสถียร** (เน้น Tonal Stepping + Diffused Shadow ลดภาระ GPU Blur) |
| **ไฟล์ Showcase** | [figcraft_frontend_showcase.md](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase.md) | [figcraft_frontend_showcase_v2.md](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v2.md) | [figcraft_frontend_showcase_v3.md](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v3.md) | **ไฟล์นี้ (V4)** |

> [!IMPORTANT]
> **ตัวเลือกผสม (Hybrid Recommendation — ถ้าอยากได้จุดเด่นที่สุดของทั้ง iOS และ Android):**
> - **Option A — ล็อก V4 เพียวๆ:** เหมาะที่สุดสำหรับแอป Android วิจัยปริญญาตรี 2569 ได้ครบทั้ง 6 โหมด Exam + นำเข้า 4 วิธี + Atomic Card + Nothing Analytics + HONOR/One UI Ergonomics
> - **Option B — V4 + ผสมลูกเล่น V3 (Hybrid Ultimate):** ใช้โครงสร้าง Android 9-OEM + 6 โหมด Exam + นำเข้า 4 วิธีของ **V4** แล้วเพิ่ม **Spring Celebration Modal + Serpentine Path View (สลับมุมมองได้)** และ **Quick-Confirm Shield Pop-up** จาก **V3** ตอนเขียนโค้ด Flutter จริง

---

## 5. ไฟล์ต้นฉบับ V4 ทั้งหมด (ตรวจสอบผ่าน `pytest` 20/20 ทุกเวอร์ชันร่วมกัน)

- **Native FigCraft File (1,830 vector nodes):** [LexiQuest-Thesis-20-v4.figcraft](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v4.figcraft)
- **Interactive Clickable HTML Prototype:** [LexiQuest-Thesis-20-v4-Prototype.html](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v4-Prototype.html)
- **Master PNG (1940×4780):** [definitive-thesis-20-v4.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v4.png)
- **Master Vector SVG:** [definitive-thesis-20-v4.svg](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v4.svg)
- **Generator Script:** [build_definitive_thesis_20_v4.py](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/build_definitive_thesis_20_v4.py)
- **Automated Verification Tests:** [test_thesis_20_v4_figcraft.py](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/test_thesis_20_v4_figcraft.py)
