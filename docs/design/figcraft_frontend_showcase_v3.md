# ต้นแบบ Frontend · **Version 3** (“iOS 26 Spatial Liquid Glass · Serpentine Path · Live Pop-ups”)

สร้างแยกออกจาก **V1** และ **V2** แบบ **100% ไม่ทับไฟล์เดิม** ตามผลวิเคราะห์เทรนด์แอปฝึกภาษาปี **2026–2027** และสเปก **Flutter Impeller 60/120fps Motion & Pop-up Engineering** — คงโครงสร้าง **20 หน้าจอ (5 แถว × 4 คอลัมน์)** และ **Floating Liquid Glass 4-Tab Capsule Dock** (`หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า`)

- **ไฟล์ต้นฉบับ V3:**
  - บอร์ดรวม SVG V3: [definitive-thesis-20-v3.svg](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v3.svg)
  - บอร์ดรวม PNG V3 (`1940 × 4780`): [definitive-thesis-20-v3.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v3.png)
  - ไฟล์ Native FigCraft V3 (`1,988 nodes`): [LexiQuest-Thesis-20-v3.figcraft](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v3.figcraft)
  - Prototype คลิกทดสอบ V3: [LexiQuest-Thesis-20-v3-Prototype.html](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v3-Prototype.html)
  - ภาพแยก 20 หน้าจอ V3: [docs/design/frames_20_v3](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/frames_20_v3)
- **เปรียบเทียบเวอร์ชันก่อนหน้า (ไม่ถูกแก้ไข):** [V1 Showcase](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase.md) · [V2 Showcase](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v2.md)

---

## 1. คำตอบเชิง UX/SA: Dashboard ควรแยกแท็บที่ 5 หรือใช้ Bento Widget กดขยาย?

**ข้อสรุปสำหรับแอปฝึกภาษา 4 แท็บปี 2026–2027:** เลือก **(B) Compact Expandable Bento Widget บนหน้า Home (`04`) → `OpenContainer` ขยายเป็น Full Analytics Dashboard (`16`)** ชนะการแยกแท็บที่ 5 ทุกมิติ

- **Fitts's Law & Thumb Reach:** แถบลอย 4 แท็บ (`หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า`) ให้พื้นที่กดกว้าง สระไทยไม่ชนขอบ และกดมือเดียวถึงง่ายกว่า 5 แท็บ
- **Hick's Law & Cognitive Load:** ไม่เพิ่มแท็บที่ 5 สำหรับข้อมูลแบบอ่านเฉย ๆ (Passive View) แต่ใช้ **Progressive Disclosure 3 ชั้น**:
  1. *Glance:* แถบ Bento 2 กล่องบนหน้า Home (`Golden Time` + `WMR 68%` & Spark Bars)
  2. *Quick Peek:* Popover ขยายรายละเอียดย่อยทันทีเมื่อแตะ Node บน Learning Path
  3. *Deep Dive:* กดปุ่ม `⤢` เพื่อ **Hero-Expand** สู่หน้า `16_expanded_dashboard` เต็มจอ (กราฟ 5 ระดับ FSRS + 7 วัน + **28-Day Streak Heatmap**)

---

## 2. สเปกแอนิเมชัน & Pop-up ฝั่ง Flutter Dev (Impeller 60/120fps)

| ลูกเล่น / Pop-up | API / Package ฝั่ง Flutter | Physics / Curve & Duration | Haptic & Impeller Guardrail |
| :--- | :--- | :--- | :--- |
| **Widget → Full Dashboard** (Screen 04 → 16) | `animations` (`OpenContainer`) | `350–450ms`, `ContainerTransitionType.fadeThrough` | โหลด Skeleton ระหว่างบิน แล้วค่อย hydrate กราฟ `fl_chart` หลังจบ transition |
| **Dynamic Island Combo Toast** (Screen 10) | `OverlayPortal` + `AnimatedContainer` (`w: 120→320`) | Enter `280–320ms` (`Curves.easeOutBack`), Hold `2s`, Exit `200ms` | `lightImpact()` + ใช้พื้นทึบสีเข้ม (หลีกเลี่ยง `BackdropFilter` บน toast ชั่วคราว) |
| **Celebration Modal Pop-up** (Screen 15) | `showGeneralDialog` + `rive`/`lottie` + `confetti` | Scale `0.85 → 1.0`, Spring (`mass:1, stiffness:380, ratio:0.72`) | `heavyImpact()` · จำกัด `confetti` `15–25` ชิ้น, duration `1s` |
| **Elastic Feedback Sheet** (Screen 11) | `AnimationController.unbounded` + `SpringSimulation` | Spring (`mass:1, stiffness:400, damping:25`) + Wrong `.shakeX()` | ถูก `mediumImpact()`, ผิด `vibrate()` · ใช้ `Transform.translate` |
| **Morphing Word Detail Sheet** (Screen 07) | `wolt_modal_sheet` (Sticky Action Bar) | Height/cross-fade `250–300ms` (`easeInOutCubicEmphasized`) | `selectionClick()` · ห้ามซ้อน `DraggableScrollableSheet` ข้างใน |
| **Flashcard Swipe Physics** (Screen 10) | `flutter_card_swiper` | Tilt `25–30°`, snap-back `250–300ms`, next card `0.92→1.0` | ห่อตัวการ์ดด้วย `RepaintBoundary` เพื่อให้เฟรม 120Hz ไม่วาดเงา/ฟอนต์ซ้ำ |

---

## 3. ตารางเปรียบเทียบ V1 vs. V2 vs. V3

| มิติ | [V1 Vibrant Aurora](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase.md) | [V2 Editorial Lumina](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase_v2.md) | **V3 Spatial Liquid Glass (ใหม่)** |
| :--- | :--- | :--- | :--- |
| **โทนสี & บุคลิก** | สดใส สนุก ติดเกม (Aurora) | สุขุม พรีเมียม 60-30-10 (Obsidian + Gold) | **Cool Alabaster `#F4F6FA` + Electric Cobalt + Single-Layer Liquid Glass** |
| **หน้า Home (`04`)** | การ์ด Bento สีเต็มหลายใบ | Golden Time เด่นใบเดียว + การ์ด Tinted Glass | **Glass HUD Island + 2-Tile Expandable Bento (`⤢`) + Serpentine Path + Live Popover** |
| **Pop-up & Overlays** | หน้าเต็มปกติ | หน้าเต็มปกติ + Dynamic Seed | **ครบทั้ง `wolt_modal_sheet` (07), Dynamic Island Toast (10), Spring Celebration (15), Quick-Confirm Shield (18)** |
| **Analytics (`16`)** | 5-Lv + 7-Day Charts | 5-Lv + 7-Day Charts (Tabular) | **`OpenContainer` Full Dashboard + 28-Day Streak Heatmap** |
| **ไอคอน / เหรียญ** | OS Emoji + วงกลมแบน | Custom Vector 100% + 3D Medallions | **Custom Vector 100% + 3D Medallions** |

---

## 4. ภาพเรนเดอร์จริง Version 3 (Carousel 6 สไลด์: บอร์ดรวม + ซูมแยกทั้ง 5 แถว)

````carousel
![ภาพรวม V3: iOS 26 Spatial Liquid Glass 20 Screens (1940 × 4780)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/definitive-thesis-20-v3.png)
<!-- slide -->
![V3 ROW 1: Spatial Home — Glass HUD Island, Expandable Bento & Serpentine Path + Live Popover (Screen 01–04)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v3_1_spatial_home.png)
<!-- slide -->
![V3 ROW 2: Vocab Studio & wolt_modal_sheet Morphing Word Detail (Screen 05–08)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v3_2_vocab_morph_sheet.png)
<!-- slide -->
![V3 ROW 3: Dynamic Island Combo Toast, 3D Swipe Deck, Elastic Feedback & Nebula Speak (Screen 09–12)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v3_3_island_toast_practice.png)
<!-- slide -->
![V3 ROW 4: Letter-Diff, POS Sentence, Spring Celebration Modal & 28-Day Heatmap Dashboard (Screen 13–16)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v3_4_celebration_dashboard.png)
<!-- slide -->
![V3 ROW 5: 3D Medallions, Floating Shield Confirm Pop-up, Cyber Seed & Comfort Mode (Screen 17–20)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v3_5_popups_settings.png)
````
