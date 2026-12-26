# เอกสารวิเคราะห์และออกแบบสถาปัตยกรรมระบบ (System Analysis & Architecture · 2569)

**โปรเจกต์:** `LexiQuest-Thesis` — *การพัฒนาแอปพลิเคชันเพื่อการเรียนรู้และจดจำคำศัพท์ภาษาอังกฤษด้วยระบบแรงจูงใจ*  
**หลักการ:** **“ไม่กว้าง แต่ลึกและคม”** — ขยายความลึกเชิงวิศวกรรมและวิจัยจาก [thesis_2567.md](file:///C:/Users/Phet/.gemini/antigravity/scratch/LexiQuest-Thesis/docs/thesis_2567.md) ให้ทัดเทียมมาตรฐานปี 2569 โดยอ้างอิงทฤษฎีในบทที่ 2 ได้ทุกโมดูล และวัดผลเชิงปริมาณในบทที่ 4 ได้จริง (ยังไม่แตะโค้ด Flutter หรือแก้ไขภาพ FigCraft จนกว่า SA Blueprint นี้จะได้รับอนุมัติ)

> [!IMPORTANT]
> **ขอบเขตที่ล็อกไว้สำหรับ SA ฉบับนี้:** คงโครงสร้าง **4 แท็บหลัก** (`หมวดหมู่ · เรียนรู้ · ร้านค้า · ตั้งค่า`), รักษา `UC-01` ถึง `UC-10` เดิมครบถ้วน และขยายเพิ่มอีก **4 Use Case เชิงลึก (`UC-11`–`UC-14`)** พร้อม **5 โมดูลแกนหลัก** โดยไม่นำฟีเจอร์นอกหัวข้อวิจัยจาก Repo หลักปี 2026 (OCR Camera, AI Avatar, PvP Multiplayer) เข้ามา

---

## 1. ภาพรวมสถาปัตยกรรมระบบ (High-Level Clean Architecture)

ระบบแบ่งออกเป็น **4 ชั้น (Layered Offline-First Clean Architecture)** เพื่อแยกส่วน UI, ตรรกะแอปพลิเคชัน, เครื่องยนต์โดเมนที่ทดสอบ Unit Test ได้ 100%, และชั้นข้อมูล/บริการภายนอกออกจากกัน (แก้ปัญหาเดิมที่หน้าจอเรียก `FirebaseFirestore.instance` โดยตรงและผูกติด `ngrok` URL)

```mermaid
flowchart TD
    subgraph L1["Layer 1: Presentation (4-Tab iOS 18 Widget Bento UI)"]
        UI_AUTH["Auth & Onboarding (01-03)"]
        UI_HUB["Tab 2: เรียนรู้ / Widget Home (04)"]
        UI_VOCAB["Tab 1: หมวดหมู่ / Word Detail (05-08)"]
        UI_PRAC["Practice Studio: Flashcard & 4 Skills (09-14)"]
        UI_STAT["Score, Share Card & Analytics (15-16)"]
        UI_SHOP["Tab 3: ร้านค้า / Quests / Badges (17-19)"]
        UI_SET["Tab 4: โปรไฟล์ & Comfort Mode (20)"]
    end

    subgraph L2["Layer 2: Application (State & Orchestration · Provider)"]
        P_AUTH["AuthProvider"]
        P_VOCAB["VocabProvider"]
        P_PRAC["PracticeSessionProvider"]
        P_GAME["GamificationProvider"]
        P_STAT["AnalyticsProvider"]
    end

    subgraph L3["Layer 3: Domain & Offline Engines (Pure Dart)"]
        E_FSRS["FSRSScheduler (dart-fsrs · DSR 5-Level)"]
        E_STRAT["ExerciseStrategyEngine (Adaptive 4-Skill + Diff)"]
        E_SENT["OfflineA1SentenceEngine (Curated Bank + POS Template)"]
        E_GAME["GamificationRuleEngine (Event-Driven · Timezone-Safe)"]
        E_MASCOT["MascotStateMachine (4 Emotional States)"]
    end

    subgraph L4["Layer 4: Data & External Services"]
        D_LOCAL["Local Cache & Append-Only review_logs"]
        D_FS["Cloud Firestore (Unified users/{uid} Schema)"]
        D_AUTH["Firebase Auth (Email Verification)"]
        D_EXT["External: Datamuse API · TTS/STT · Longdo Dict Link"]
    end

    UI_AUTH --> P_AUTH
    UI_HUB --> P_GAME
    UI_HUB --> P_STAT
    UI_VOCAB --> P_VOCAB
    UI_PRAC --> P_PRAC
    UI_STAT --> P_STAT
    UI_SHOP --> P_GAME
    UI_SET --> P_AUTH

    P_AUTH --> D_AUTH
    P_AUTH --> D_FS
    P_VOCAB --> D_FS
    P_VOCAB --> D_EXT
    P_PRAC --> E_FSRS
    P_PRAC --> E_STRAT
    P_PRAC --> E_SENT
    P_PRAC --> E_GAME
    P_GAME --> E_MASCOT
    P_STAT --> D_LOCAL

    E_FSRS --> D_LOCAL
    E_GAME --> D_LOCAL
    D_LOCAL <--> D_FS
```

### กติกาเหล็กด้านสถาปัตยกรรม (Architectural Invariants)
1. **Single Source of Truth:** รวมศูนย์ข้อมูลโปรไฟล์และคะแนนไว้ที่ `users/{uid}` (เลิกใช้ `state/{uid}` ที่ทำให้เกิด Split-Brain ในโค้ดปี 2024)
2. **Offline-First Core:** ลูปฝึกคำศัพท์ทั้ง **Flashcard Swipe, Meaning Quiz, Scramble, Sentence Builder, FSRS** และ **Gamification** ต้องทำงานได้ 100% แม้ไม่มีอินเทอร์เน็ต แล้วค่อยซิงค์ขึ้น Firestore
3. **Strict Metric Separation:** แยก `points` (แต้มใช้จ่ายและหัก `-1/วัน`), `totalXp` / `totalPoints` (คะแนนสะสมวิจัยที่ **ไม่ถูกหัก**), และ `stars` (รางวัลตอบเต็ม 10/10) ออกจากกันอย่างเด็ดขาด
4. **Pure Domain Testability:** `FSRSScheduler`, `ExerciseStrategyEngine`, `OfflineA1SentenceEngine`, และ `GamificationRuleEngine` ต้องเป็น Pure Dart ที่รัน `flutter test` ได้โดยไม่ต้องพึ่ง Firebase Emulator

---

## 2. ตารางวิเคราะห์และถ่ายทอดจาก Reference สู่ระบบจริง (Reference-to-System Engineering Matrix)

เชื่อมโยงทุก Reference (ทั้งแอปพาณิชย์และ GitHub OSS ทั่วโลก) เข้ากับโมดูลระบบ ทฤษฎีบทที่ 2 และตัวชี้วัดวิจัยบทที่ 4 โดยตรง

| Reference (App / GitHub Repo) | กลไกต้นแบบที่คัดมา | โมดูล / คลาสใน `LexiQuest-Thesis` | ทฤษฎีอ้างอิงใน `thesis_2567.md` | Metric วัดผลในบทที่ 4 |
| :--- | :--- | :--- | :--- | :--- |
| [open-spaced-repetition/dart-fsrs](https://github.com/open-spaced-repetition/dart-fsrs) | อัลกอริทึม DSR (`Difficulty`, `Stability`, `Retrievability`) | `FSRSScheduler` (Pure Dart) | `2.1.2.2` ทฤษฎีการลืม Ebbinghaus · `2.1.3.1` SRS | `Words Mastered Rate (WMR)`, Review Interval Growth |
| **MochiVocab** | กราฟแท่ง 5 ระดับความจำ + แจ้งเตือน **Golden Time** | `MemoryTierMapper` + Widget Home | `2.1.3.1` Spaced Repetition | % ผู้ใช้กลับมาทบทวนช่วง Golden Time |
| **Brainscape** | ป้าย **Estimated Time Left** (`~2 นาที`) + ปุ่ม `Smart Practice` | `SessionEstimator` + Setup Sheet | `2.2.2.1.3` ARCS: Confidence | `Session Completion Rate (SCR)` |
| **Quizlet** + [flutter_card_swiper](https://pub.dev/packages/flutter_card_swiper) | **Tap-to-Flip + Swipe Flashcard** (สีขอบเปลี่ยนตามแรงปัด) | `FlashcardSwipeScreen` (`UC-11`) | `2.1.3.5` Flashcards & Active Recall | จำนวนการ์ดทบทวนต่อรอบ / เวลาเฉลี่ยต่อการ์ด |
| [blastrock/kakugo](https://github.com/blastrock/kakugo) · [syt0r/Kanji-Dojo](https://github.com/syt0r/Kanji-Dojo) | **Multi-Faceted Testing** (ไต่ระดับรูปแบบโจทย์ตามค่า Stability) | `ExerciseStrategyEngine` | `2.1.3.6` Review in Multiple Ways | Pre/Post-Test Score Gain |
| [mayday-sama/bokseub](https://github.com/mayday-sama/bokseub) (KR/TOPIK) | **Granular Letter-by-Letter Diff Feedback** | `LetterDiffEvaluator` (ใน Scramble) | `2.1.1.1.1` Word Recognition & Feedback | อัตราการสะกดถูกซ้ำในรอบถัดไป |
| [chanind/hanzi-writer](https://github.com/chanind/hanzi-writer) (CN) · [yomidevs/yomitan](https://github.com/yomidevs/yomitan) (JP) | **Component/Syllable Chunking** & **Lemma/Inflection Awareness** | `WordDetailSheet` (`go / goes / went`, `to-mor-row`) | `2.1.2.4` Schema · `2.1.3.3` Chunking | ความเข้าใจโครงสร้างคำใน RIMMS (Relevance) |
| **WordUp** · **Longdo Dict** · **Lingopie** | Word Detail (`/IPA/`, POS Color-Coding, ประโยค A1, ลิงก์ Longdo) | `WordDetailSheet` + `PosBadgeTheme` | `2.1.2.3` Dual Coding · `2.1.3.4` Context | เวลาที่ใช้ดูรายละเอียดคำ / ความพึงพอใจ UI |
| [baturyilmaz/wordpecker-app](https://github.com/baturyilmaz/wordpecker-app) · [kantord/LibreLingo](https://github.com/kantord/LibreLingo) | รวมคลังคำศัพท์ส่วนตัวเข้ากับลูปฝึก + แยกเนื้อหา A1 เป็น JSON/YAML | `VocabRepository` + `assets/data/a1_bank.json` | `1.2.1` เพิ่มคำศัพท์เอง · `2.3` SE Maintainability | อัตราการสร้างหมวด/เพิ่มคำศัพท์ด้วยตนเอง |
| **Duolingo** · **Brilliant** · **ELSA Speak** | Bottom Sheet เฉลย + ช่อง *Why?* 1 บรรทัด + ไฮไลต์เสียงรายพยางค์ | `QuizFeedbackSheet` + `SpeakEvaluator` | `2.2.3` GBL Immediate Feedback | Accuracy % ต่อทักษะ (ความหมาย/พูด/สะกด/ประโยค) |
| [iSoron/uhabits](https://github.com/iSoron/uhabits) · [ActiDoo/gamification-engine](https://github.com/ActiDoo/gamification-engine) | Event-Driven Rules + Timezone-Safe Streak + **Streak Freeze** | `GamificationRuleEngine` (`UC-13`) | `2.2.1` Gamification 5 Pillars | `D1 / D7 Return Rate`, `7-Day Streak Survival` |
| [Unlucky-Life/ankimon](https://github.com/Unlucky-Life/ankimon) · **Knowt** · [abdnh/anki-fanfare](https://github.com/abdnh/anki-fanfare) | ผูกความก้าวหน้า SRS เข้ากับ **Mascot States** + Micro-Celebrations | `MascotStateMachine` + Haptic/Confetti | `2.2.2.1.1 & .4` ARCS: Attention & Satisfaction | คะแนน RIMMS ด้าน A และ S |
| **YPT / Forest** · **Elevate** · **Promova** | กราฟ 7 วัน + Share Card (`5.3`) + iOS Widget Bento + Comfort Mode | `AnalyticsProvider` + `ShareCardExporter` (`UC-14`) | `5.3` ข้อเสนอแนะท้ายเล่ม (กราฟ/แชร์/UI) | `Quest Completion Rate`, คะแนน Usability |

---

## 3. End-to-End System Workflow Diagram

แผนภาพแสดงลำดับการทำงานทั้งระบบตั้งแต่ผู้ใช้เปิดแอปจนถึงการเก็บ Telemetry เพื่อการวิจัย

```mermaid
flowchart LR
    START(["เปิดแอป LexiQuest"]) --> AUTH{"ยืนยันอีเมลแล้ว?"}
    AUTH -- "ยัง" --> LOGIN["01-03: Login / Register / Verify Email"]
    LOGIN --> SYNC["ซิงค์ Firestore + ตรวจ Streak / Penalty"]
    AUTH -- "ใช่" --> SYNC

    SYNC --> HUB["04: iOS Widget Home Hub (Golden Time · 5-Level SRS · Quests · Mascot)"]

    HUB -- "แท็บ 1: หมวดหมู่" --> CAT["05: Categories & Mastery Bars"]
    CAT --> VLIST["06: Vocab List (POS + SRS Lv.1-5)"]
    VLIST --> WDET["07: Word Detail (IPA · Lemma · Longdo)"]
    VLIST --> ADD["08: Add/Edit Word & Datamuse Import"]
    ADD --> VLIST

    HUB -- "Golden Time / Smart Practice" --> SETUP["09: Practice Setup Sheet (~2 นาที)"]
    SETUP -- "โหมดเร็ว" --> FLASH["10: Flashcard Swipe Studio (Quizlet + FSRS)"]
    SETUP -- "โหมด 4 ทักษะ" --> LOOP["11-14: Quiz → Speak → Diff Scramble → POS Sentence"]
    FLASH --> COMMIT["Commit Session: Update FSRS + append review_logs"]
    LOOP --> COMMIT

    COMMIT --> GAME["Gamification Engine: XP/Combo · Points · Stars · Quests · Badges"]
    GAME --> SCORE["15: Score Summary & Shareable Card (9:16)"]
    SCORE --> STATS["16: Retention Analytics (5-Level & 7-Day Charts)"]

    HUB -- "แท็บ 3: ร้านค้า" --> SHOP["17-19: Quests, Badges, Shop (Wallpapers + Streak Freeze)"]
    HUB -- "แท็บ 4: ตั้งค่า" --> SET["20: Profile, Equipped Wallpaper & Comfort Mode"]
```

---

## 4. Flowcharts & Behavioral Models ของ 4 เครื่องยนต์หลัก

### 4.1 FSRS 5-Level & Golden Time Scheduler (`FSRSScheduler`)

แก้จุดอ่อนของโค้ดเดิมที่สุ่มคำศัพท์แบบไร้ระบบ โดยใช้ `dart-fsrs` แปลงค่า `Stability (S)` และ `Retrievability (R)` ให้เป็น **ระดับความจำ 5 ระดับ** ที่ผู้ใช้เข้าใจได้ทันทีเหมือน MochiVocab

```mermaid
flowchart TD
    IN(["ดึงการ์ดคำศัพท์ในคลังผู้ใช้"]) --> CHECK{"มีค่า due <= วันนี้เวลาปัจจุบัน?"}
    CHECK -- "ใช่" --> DUE["จัดเข้าคิว Golden Time (เรียงตาม Retrievability ต่ำสุดก่อน)"]
    CHECK -- "ไม่" --> NEW_CHECK{"เป็นคำใหม่ (reps == 0)?"}
    NEW_CHECK -- "ใช่" --> NEW_Q["จัดเข้าคิว New Words (จำกัดไม่เกิน 5 คำ/รอบ)"]
    NEW_CHECK -- "ไม่" --> LATER["ยังไม่ถึงรอบทบทวน (คงอยู่ในกราฟ 5 ระดับ)"]

    DUE --> EST["คำนวณเวลาโดยประมาณ = ceil(count * 12s / 60) นาที"]
    NEW_Q --> EST
    EST --> SESSION["ส่งชุดคำให้ผู้ใช้ทบทวน"]
    SESSION --> RATE["ประเมินผล FSRS Rating (Again / Hard / Good / Easy)"]

    RATE --> CALC["dart-fsrs คำนวณค่าใหม่: Stability (S), Difficulty (D), due"]
    CALC --> TIER{"จับคู่ Stability (S) สู่ 5 ระดับความจำ"}
    TIER -- "reps == 0" --> L1["Level 1: คำใหม่ (New)"]
    TIER -- "0 < S < 1 วัน" --> L2["Level 2: เพิ่งเริ่มจำ (Learning)"]
    TIER -- "1 <= S < 4 วัน" --> L3["Level 3: กำลังจำ (Familiar)"]
    TIER -- "4 <= S < 14 วัน" --> L4["Level 4: จำได้ดี (Strong)"]
    TIER -- "S >= 14 วัน" --> L5["Level 5: จำแม่นถาวร (Mastered)"]

    L1 --> SAVE["บันทึก Card State + Append review_logs (timestamp, rating, latency_ms)"]
    L2 --> SAVE
    L3 --> SAVE
    L4 --> SAVE
    L5 --> SAVE
```

> **เกณฑ์การแมปคะแนนจากโหมด 4 ทักษะสู่ FSRS Rating (อัตโนมัติ ไม่บังคับผู้ใช้กด 4 ปุ่มยากๆ):**
> - ตอบผิด / ต้องกดใบ้เกิน 1 ครั้ง → `Again`
> - ตอบถูกหลังพยายามซ้ำ หรือใช้เวลานาน (> 8 วินาที) → `Hard`
> - ตอบถูกครั้งแรกในเวลาปกติ → `Good`
> - ตอบถูกครั้งแรกเร็วมาก (< 3 วินาที) และไม่ใช้คำใบ้ → `Easy`

---

### 4.2 Adaptive Multi-Faceted Exercise & 4-Skill Loop (`ExerciseStrategyEngine`)

ดึงแนวคิดจาก **Kakugo** (JP), **Bokseub** (KR), **ELSA Speak**, **Brilliant**, และ **Offline A1 Engine** มารวมเป็นลูปฝึกที่ปรับระดับตามความแม่นยำจริงของคำแต่ละคำ

```mermaid
flowchart TD
    START(["เริ่มรอบฝึก (จาก Setup Sheet 09)"]) --> MODE{"เลือกโหมดการฝึก"}

    MODE -- "Flashcard ปัดการ์ด (~1 นาที)" --> FC["แสดงการ์ด Tap-to-Flip"]
    FC --> SWIPE{"ทิศทางการปัดการ์ด"}
    SWIPE -- "ปัดซ้าย (ทวนใหม่)" --> R_AG["FSRS: Again · วนกลับมาท้ายรอบ"]
    SWIPE -- "ปัดขวา (จำได้แล้ว)" --> R_GD["FSRS: Good · +Combo"]
    R_AG --> NEXT_Q
    R_GD --> NEXT_Q

    MODE -- "ฝึกครบ 4 ทักษะ (~3 นาที)" --> FACET{"ตรวจค่า Stability ของคำ"}
    FACET -- "คำระดับ 1-2 (เริ่มจำ)" --> Q1["ขั้น 1: Meaning Quiz (Wallpaper กระจกฝ้า + TTS)"]
    FACET -- "คำระดับ 3-5 (จำได้ดี)" --> Q1_HARD["ขั้น 1+: Audio-First Quiz (ฟังเสียงก่อนเลือก)"]

    Q1 --> FB1["QuizFeedbackSheet: สี/Haptic + ตัวอย่างประโยค A1 (1 บรรทัด)"]
    Q1_HARD --> FB1
    FB1 --> Q2{"สะดวกใช้ไมโครโฟน?"}
    Q2 -- "ใช้ได้" --> SPK["ขั้น 2: Speak STT/TTS + ไฮไลต์เสียงรายพยางค์ (ELSA)"]
    Q2 -- "ข้ามชั่วคราว" --> Q3["ขั้น 3: Word Scramble (3D Keycaps)"]
    SPK --> Q3

    Q3 --> DIFF{"สะกดคำถูกทั้งหมด?"}
    DIFF -- "ผิดบางตัว" --> HI["Bokseub Letter-Diff Highlight (ชี้ตัวอักษรสลับ/ขาด)"]
    HI --> Q3
    DIFF -- "ถูกต้อง" --> Q4["ขั้น 4: Offline A1 Sentence Builder (POS Color-Coding)"]

    Q4 --> S_SRC{"มีประโยคใน A1 Bank?"}
    S_SRC -- "มี" --> S_USE["ใช้ประโยคจริงจาก a1_bank.json"]
    S_SRC -- "ไม่มี (คำที่เพิ่มเอง)" --> S_TPL["สร้างประโยคจาก POS Template (noun/verb/adj/adv)"]
    S_USE --> NEXT_Q
    S_TPL --> NEXT_Q

    NEXT_Q{"ครบทุกคำในรอบฝึก?"}
    NEXT_Q -- "ยังไม่ครบ" --> MODE
    NEXT_Q -- "ครบแล้ว" --> END_EV["Emit Event: SessionCompleted → Gamification Engine"]
```

---

### 4.3 Event-Driven Gamification, Streak Freeze & Mascot State Machine

ออกแบบให้ **กระตุ้นแรงจูงใจได้จริงโดยไม่ต้องพึ่งเซิร์ฟเวอร์ PvP** และแก้บั๊ก Timezone ข้ามเที่ยงคืน (ตามแนวทาง `ActiDoo/gamification-engine` และ `iSoron/uhabits`)

```mermaid
flowchart TD
    EV(["Event: AppOpened / CardReviewed / SessionCompleted"]) --> TZ["คำนวณ localDate (YYYY-MM-DD ตามเวลาไทย)"]
    TZ --> TYPE{"ชนิดของ Event?"}

    TYPE -- "AppOpened" --> GAP{"gapDays = localDate - lastActiveDate"}
    GAP -- "gapDays <= 1" --> OK_DAY["คงค่า Streak ปัจจุบัน"]
    GAP -- "gapDays == 2 และมี Streak Freeze" --> USE_FRZ["ใช้ Streak Freeze 1 ชิ้น · รักษา Streak ไว้ (ไม่หักแต้ม)"]
    GAP -- "gapDays >= 2 และไม่มี Freeze" --> PEN["หัก points = max(0, points - min(gapDays - 1, points)) · รีเซ็ต Streak = 0 (ไม่แตะ totalPoints)"]

    TYPE -- "CardReviewed" --> COMBO{"ตอบถูกต่อเนื่อง?"}
    COMBO -- "ใช่" --> MULT["เพิ่ม Combo · คูณ XP (x1.0 → x1.25 → x1.5 → x2.0)"]
    COMBO -- "ไม่" --> RST_C["รีเซ็ต Combo = x1.0"]

    TYPE -- "SessionCompleted" --> UPD["อัปเดต points (+ถูก) · totalPoints (+ถูก) · totalXp (+คูณ Combo) · Level"]
    UPD --> PERF{"ได้คะแนนเต็ม 10/10?"}
    PERF -- "ใช่" --> STAR["รับ +1 ดาวพิเศษ (stars += 1)"]
    PERF -- "ไม่" --> QUEST
    STAR --> QUEST["ตรวจ Daily Quests 3 ข้อ & Unlock Badges"]
    QUEST --> MASCOT["อัปเดตสถานะ Mascot + Micro-Celebration (Haptic/Confetti)"]
```

#### Mascot Companion State Machine (`Knowt` / `Ankimon` Pattern)

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Cheering : "ตอบถูก / Combo >= 3"
    Cheering --> Idle : "เริ่มข้อถัดไป"
    Idle --> Encouraging : "ตอบผิด / Streak ใกล้ขาด"
    Encouraging --> Cheering : "ตอบแก้ตัวถูก"
    Encouraging --> Idle : "ปิด Feedback Sheet"
    Idle --> Proud : "จบ Golden Time / เลเวลอัป / เต็ม 10/10"
    Cheering --> Proud : "จบรอบฝึกสำเร็จ"
    Proud --> Idle : "กลับหน้า Home"
```

---

### 4.4 Vocab Curation & Datamuse Batch Import (`sequenceDiagram`)

แก้ปัญหาเดิมที่ `SuggestionService` ไม่มี timeout และขึ้นข้อความ `"คำที่ถูกสุ่ม"` เมื่อดึง API พลาด

```mermaid
sequenceDiagram
    actor U as "ผู้เรียน"
    participant UI as "Vocab / Import Screen (06-08)"
    participant P as "VocabProvider"
    participant API as "Datamuse & Translate (Timeout 5s)"
    participant DB as "Firestore (users/{uid}/categories)"

    U->>UI: "กดเพิ่มคำเอง หรือ ดึงชุดคำ A1 (5-50 คำ)"
    alt เพิ่ม/แก้ไขคำด้วยตนเอง (UC-07-01 / 07-02)
        UI->>P: "submitWord(word, meaningTh, pos)"
        P->>DB: "ตรวจคำซ้ำในหมวด (case-insensitive)"
        alt พบคำซ้ำ
            DB-->>UI: "แจ้งเตือนคำซ้ำในหมวดหมู่"
        else ไม่ซ้ำ
            P->>DB: "Write WORD_CARD + init FSRS (Level 1) + wordCount"
            DB-->>UI: "บันทึกสำเร็จ + แสดงในรายการทันที"
        end
    else ดึงชุดคำ A1 จาก Datamuse API
        UI->>P: "fetchBatch(topic, limit 1..50)"
        P->>API: "GET words + auto-translate (timeout 5s)"
        alt สำเร็จ
            API-->>P: "ส่งรายการคำที่กรองคำซ้ำแล้ว"
            P-->>UI: "แสดง Checklist ให้ผู้ใช้ติ๊กเลือก"
            U->>UI: "กดบันทึก N คำที่เลือก"
            UI->>P: "commitBatch(selectedWords)"
            P->>DB: "Atomic Batch Write + อัปเดต wordCount"
            DB-->>UI: "อัปเดตคลังคำสำเร็จ"
        else Timeout / ไม่มีเน็ต
            API-->>P: "Error / Timeout"
            P-->>UI: "แสดง Error State + ปุ่มลองใหม่ หรือแนะนำเพิ่มจาก A1 Bank ออฟไลน์"
        end
    end
```

---

## 5. Unified Data Model & ER Diagram (`erDiagram`)

แก้ปัญหา Split-Brain เดิม (`users` vs `state`) โดยรวมข้อมูลทั้งหมดภายใต้ `users/{uid}` และเพิ่มตาราง `REVIEW_LOG`, `DAILY_QUEST`, และ `USER_BADGE` เพื่อรองรับ Analytics และการเก็บข้อมูลวิจัยบทที่ 4

```mermaid
erDiagram
    USER ||--o{ CATEGORY : "owns"
    USER ||--o{ PRACTICE_SESSION : "completes"
    USER ||--o{ REVIEW_LOG : "generates"
    USER ||--o{ DAILY_QUEST : "assigned"
    USER ||--o{ USER_BADGE : "unlocks"
    USER }o--o{ WALLPAPER_ITEM : "owns_and_equips"
    CATEGORY ||--o{ WORD_CARD : "contains"
    WORD_CARD ||--o{ REVIEW_LOG : "tracked_in"

    USER {
        string uid PK
        string email
        string fullName
        int age
        int points "Spendable (-1/day penalty, min 0)"
        int totalPoints "Research metric (never deducted)"
        int totalXp "Level progression with combo"
        int level
        int stars "Earned on 10/10 rounds"
        int streakDays
        int streakFreezeCount
        string lastActiveLocalDate "YYYY-MM-DD"
        string equippedWallpaperId
        boolean comfortMode "Promova theme toggle"
    }

    CATEGORY {
        string categoryId PK
        string name
        string description
        boolean isCustom
        int wordCount
        int masteredCount
        timestamp updatedAt
    }

    WORD_CARD {
        string wordId PK
        string word
        string phonetic "/IPA/"
        string meaningTh
        string pos "noun|verb|adj|adv"
        string lemmaInfo "e.g. go/goes/went"
        string exampleEn
        string exampleTh
        string source "manual|a1_bank|datamuse"
        float fsrsStability
        float fsrsDifficulty
        int memoryTier "1..5 (MochiVocab)"
        int reps
        int lapses
        timestamp dueAt
    }

    REVIEW_LOG {
        string logId PK
        string sessionId FK
        string wordId FK
        string facet "flashcard|quiz|speak|scramble|sentence"
        int rating "1=Again 2=Hard 3=Good 4=Easy"
        boolean isCorrect
        int latencyMs
        int comboAtAnswer
        timestamp reviewedAt
    }

    PRACTICE_SESSION {
        string sessionId PK
        string categoryId FK
        string mode "flashcard|full_4_skills|golden_time"
        int totalQuestions
        int correctCount
        int pointsEarned
        int xpEarned
        int starsEarned
        int masteredDelta
        int durationSec
        timestamp completedAt
    }

    DAILY_QUEST {
        string questId PK
        string localDate "YYYY-MM-DD"
        string questType "golden_time|session|accuracy"
        int targetValue
        int progressValue
        int rewardPoints
        boolean isClaimed
    }

    USER_BADGE {
        string badgeId PK
        string title
        string tier "bronze|silver|gold"
        timestamp unlockedAt
    }

    WALLPAPER_ITEM {
        string wallpaperId PK
        string name
        string costType "points|stars"
        int costAmount
        string themeAsset
    }
```

---

## 6. Upgraded Use Case Catalog (`UC-01` .. `UC-14`)

รักษา Use Case เดิมจากเล่มปี 2567 ทั้ง 10 ข้อ และเพิ่ม 4 ข้อที่ตอบทฤษฎีบทที่ 2 และข้อเสนอแนะบทที่ 5.3 โดยตรง

| รหัส | ชื่อ Use Case | สถานะ | โมดูลหลัก | หน้าจอที่เกี่ยวข้อง (แผน 20 หน้า) |
| :--- | :--- | :---: | :--- | :--- |
| `UC-01` | เข้าสู่ระบบ (Login & Auto-Session) | คงไว้ | Auth | Screen 01 |
| `UC-02` | สมัครสมาชิก (2-Step Registration) | คงไว้ | Auth | Screen 02 |
| `UC-03` | ยืนยันอีเมล (Email Verification) | คงไว้ | Auth | Screen 03 |
| `UC-04` | จัดการโปรไฟล์ส่วนตัว (ชื่อ, อายุ, ออกจากระบบ) | คงไว้ | Profile | Screen 20 |
| `UC-05` | แสดง/ค้นหา/กรองหมวดหมู่คำศัพท์ (`UC-05-02`) | คงไว้ + อัปเกรด | Vocab Studio | Screen 05 |
| `UC-06` | เพิ่ม/แก้ไขชื่อ/ลบหมวดหมู่คำศัพท์ (`UC-06-03`) | คงไว้ + เติมให้ครบ | Vocab Studio | Screen 05 |
| `UC-07` | จัดการคำศัพท์ (ดู, ค้นหา EN/TH, เพิ่ม, **แก้ไข**, ลบ, Datamuse 1–50, Word Detail) | คงไว้ + เติมให้ครบ | Vocab Studio | Screen 06, 07, 08 |
| `UC-08` | ลูปฝึกคำศัพท์ 4 ทักษะ (ความหมาย, พูด, เรียงอักษร Diff, ประโยค Offline POS) + ประวัติ | คงไว้ + อัปเกรด | Active Recall Loop | Screen 09, 11–15 |
| `UC-09` | สะสมแต้ม, Total XP, Level, สตรีค และประวัติคะแนน | คงไว้ + อัปเกรด | Motivation Engine | Screen 04, 15, 20 |
| `UC-10` | ร้านค้าแลก/ติดตั้ง Wallpaper (ด้วยแต้มและดาว) + Streak Freeze | คงไว้ + อัปเกรด | Motivation Shop | Screen 18, 19 |
| `UC-11` | **ทบทวนแบบ Flashcard Swipe (Tap-to-Flip + Gesture)** | **ใหม่ (2569)** | Active Recall Loop | Screen 10 |
| `UC-12` | **FSRS 5-Level, Golden Time Queue & กราฟวิเคราะห์ความจำ** | **ใหม่ (2569)** | SRS & Analytics | Screen 04, 16 |
| `UC-13` | **ภารกิจรายวัน (Daily Quests), เหรียญตรา (Badges) & Mascot State** | **ใหม่ (2569)** | Motivation Engine | Screen 04, 17 |
| `UC-14` | **การ์ดแชร์ผลการเรียนรู้ (9:16) & โหมดอ่านสบายตา (Comfort Mode)** | **ใหม่ (2569)** | Analytics & Access | Screen 15, 20 |

---

## 7. กรอบการวัดผลฝั่ง BA & วิจัย (Thesis Chapters 3 & 4)

เพื่อให้ผลลัพธ์ในบทที่ 4 แข็งแกร่งและตอบกรรมการสอบได้ทั้ง **“ใช้งานดีไหม”**, **“มีแรงจูงใจจริงไหม”**, และ **“จำคำศัพท์ได้จริงหรือเปล่า”** จึงเสนอการเก็บข้อมูลคู่ขนาน 2 ชุด (กลุ่มตัวอย่าง N = 30 คน ตามบทที่ 1.3.2):

### 7.1 Behavioral Telemetry (ส่งออกจาก `REVIEW_LOG` และ `PRACTICE_SESSION` เป็น CSV/JSON)

| ตัวชี้วัด | สูตร / นิยามเชิงปฏิบัติการ | สิ่งที่พิสูจน์ในงานวิจัย |
| :--- | :--- | :--- |
| **Words Mastered Rate (WMR)** | `(คำที่ถึงระดับ FSRS >= 4 / คำทั้งหมดที่ฝึก) × 100%` | ประสิทธิผลด้านการจดจำคำศัพท์ (Retention) |
| **Session Completion Rate (SCR)** | `(รอบที่ฝึกจบ / รอบที่กดเริ่ม) × 100%` | แรงเสียดทาน UX และ ARCS: Attention/Confidence |
| **D1 / D7 Return Rate** | `% ผู้เรียนที่กลับมาฝึกอย่างน้อย 1 รอบในวันที่ 1 และวันที่ 7` | ความต่อเนื่องในการใช้งานจริง (Habit Formation) |
| **Quest & Freeze Adoption** | `% ภารกิจรายวันที่ทำสำเร็จ` & `% ครั้งที่ Streak Freeze กันหลุด` | พิสูจน์คุณค่าของกลไกแรงจูงใจแต่ละตัว |
| **Pre-Test vs. Post-Test Gain** | ผลต่างคะแนนทดสอบก่อน-หลังใช้งาน (`Paired t-test` / `Wilcoxon`) | พิสูจน์ว่าแรงจูงใจนำไปสู่ **การเรียนรู้จริง** ไม่ใช่แค่เก็บแต้ม |

### 7.2 Psychometric Survey: **RIMMS (12 ข้อ)** เสริมแบบสอบถามเดิม

แทนที่หรือต่อยอดแบบประเมินความพึงพอใจ 8 ข้อเดิมด้วย **RIMMS (Loorbach et al., 2015)** ซึ่งย่อมาจาก Keller's ARCS Model (บทที่ 2.2.2) เหลือเพียง **12 ข้อ (มาตราส่วน Likert 5 ระดับ)** เพื่อให้กลุ่มตัวอย่าง 30 คนตอบครบและมีคุณภาพ:
- **Attention (3 ข้อ):** ความน่าสนใจของ iOS Widget Home, Flashcard Swipe, Mascot & Feedback
- **Relevance (3 ข้อ):** การเพิ่มคำศัพท์เอง, Word Detail/Longdo, ตัวอย่างประโยค A1
- **Confidence (3 ข้อ):** ป้ายเวลา `~2 นาที`, Letter-Diff Feedback, ระดับความจำ 5 ขั้นที่เห็นความคืบหน้าชัด
- **Satisfaction (3 ข้อ):** Daily Quests, เหรียญตรา, ร้านค้า Wallpaper/Streak Freeze และการ์ดแชร์ผล

---

> **ขั้นตอนถัดไปหลัง SA Blueprint นี้ได้รับอนุมัติ:** นำทั้ง `5 โมดูล / 14 Use Cases / 20 หน้าจอ` ไปออกแบบ **FigCraft Blueprint 20 หน้าจอ (iOS 18 Widget Bento + Translucent Depth + Minimal Mascot)** ทีละแถว (Row 1–5) ก่อนลงมือเขียนโค้ด Flutter ตามลำดับ Phase 1 → Phase 4 ครับ
