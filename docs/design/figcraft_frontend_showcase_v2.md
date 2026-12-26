# ต้นแบบ Frontend · **Version 2** (“Editorial Lumina · iOS 26 Liquid Glass”)

สร้างแยกออกจาก **Version 1** แบบ **100% ไม่ทับไฟล์เดิม** เพื่อให้เปิดเทียบกันชัด ๆ ก่อนตัดสินใจเลือก **V1**, **V2**, หรือผสมเป็น **V3** — คงโครงสร้าง **20 หน้าจอ (5 แถว × 4 คอลัมน์)** ตามเอกสาร SA (`UC-01`–`UC-14`, 5 โมดูลแกนหลัก, 4-Tab Liquid Glass Dock)

- **ไฟล์ต้นฉบับ V2:**
  - บอร์ดรวม SVG V2: [definitive-thesis-20-v2.svg](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v2.svg)
  - บอร์ดรวม PNG V2 (`1940 × 4780`): [definitive-thesis-20-v2.png](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/definitive-thesis-20-v2.png)
  - ไฟล์ Native FigCraft V2 (`1,982 nodes`): [LexiQuest-Thesis-20-v2.figcraft](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v2.figcraft)
  - Prototype คลิกทดสอบ V2 (20 หน้า + 4 แท็บ): [LexiQuest-Thesis-20-v2-Prototype.html](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/LexiQuest-Thesis-20-v2-Prototype.html)
  - ภาพแยก 20 หน้าจอ V2: [docs/design/frames_20_v2](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/design/frames_20_v2)
- **เทียบกับ Version 1 (ไม่ถูกแก้ไข):** [figcraft_frontend_showcase.md](file:///C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/figcraft_frontend_showcase.md)

---

## 1. ตารางเปรียบเทียบ V1 vs. V2 (เลือกแนวทางที่ชอบได้ทันที)

| มิติการออกแบบ | Version 1 (Vibrant Aurora) | **Version 2 (Editorial Lumina)** |
| :--- | :--- | :--- |
| **สัดส่วนสี (Hierarchy)** | สีสันสดเต็มกล่องหลายใบพร้อมกัน (ส้ม + น้ำเงิน + ม่วง + เขียว) | **กฎสี 60-30-10:** Ceramic `#F5F6FB` + Obsidian-Indigo + **Golden Time เด่นใบเดียว** + การ์ดรองแบบ Tinted Glass |
| **ผิวการ์ด & เส้นขอบ** | เส้นขอบเทา `1px` ล้อมทุกกล่อง | **Borderless Specular Top-Rim** (ไร้เส้นขอบหนา ใช้เงาหลายชั้น + ขอบแสงสีขาวด้านบน) |
| **ชุดไอคอน** | ใช้ OS Emoji (`✈️ 🍜 🐾 💻 🔥 ⭐`) | **Custom Vector Duotone 100%** คมชัดเหมือนกันทุกเครื่อง (ไม่มี Emoji เพี้ยน) |
| **เหรียญตรา (Screen 17)** | วงกลมแบน + Emoji | **3D Metallic / Glass Medallions** (ทอง · มรกต · เงิน + แถบแสงเฉียงพาดผ่าน) |
| **Typography EN/ตัวเลข** | ฟอนต์เดียวทั้ง EN และ TH | แยก **Display EN/Numbers** (`SF Pro Display / Plus Jakarta Sans`) คู่กับ **`Noto Sans Thai`** |
| **Dynamic Seed Color** | ปุ่มหน้า Quiz ใช้สีเดียวทุกธีม | **Screen 11** (`Sunset`) ดูดสี **Coral-Amber** · **Screen 19** (`Cyber Midnight`) ดูดสี **Cyan-Teal** |
| **บุคลิกภาพรวม** | สดใส สนุก ติดเกม (Gamified playful) | **พรีเมียม สุขุม สะอาดตา (Editorial Apple Fitness+ / Elevate)** |

---

## 2. ภาพเรนเดอร์จริง Version 2 (Carousel 6 สไลด์: บอร์ดรวม + ซูมแยกทั้ง 5 แถว)

````carousel
![ภาพรวม V2: Editorial Lumina 20 Screens (1940 × 4780)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/definitive-thesis-20-v2.png)
<!-- slide -->
![V2 ROW 1: Auth & 60-30-10 Editorial Bento Home (Screen 01–04)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v2_1_auth_widget_home.png)
<!-- slide -->
![V2 ROW 2: Vocab Studio & Word Detail — Borderless Specular + Vector Icons (Screen 05–08)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v2_2_vocab_word_detail.png)
<!-- slide -->
![V2 ROW 3: Flashcard Swipe & Dynamic Seed Warm Quiz (Screen 09–12)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v2_3_flashcard_quiz_speak.png)
<!-- slide -->
![V2 ROW 4: Letter-Diff, POS Sentence, Obsidian Share Card & Editorial Analytics (Screen 13–16)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v2_4_diff_sentence_analytics.png)
<!-- slide -->
![V2 ROW 5: 3D Metallic Medallions, Vector Shield Shop, Cyan Seed Preview & Comfort Mode (Screen 17–20)](C:/Users/Phet/.gemini/antigravity/brain/08c22dad-4281-4475-8a2c-edef2b2c039b/board20_v2_5_motivation_settings.png)
````
