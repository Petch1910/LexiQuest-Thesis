# LexiQuest — English Vocabulary Learning & Retention (FSRS × ARCS × SDT)

**KMUTNB B.Sc. Thesis Project** · Flutter 3.44.7 / Dart 3.12.2 / Firebase Auth & Cloud Firestore

LexiQuest is an Android mobile application engineered to improve long-term English vocabulary retention through the **Free Spaced Repetition Scheduler (FSRS)** paired with a research-grounded **ARCS × SDT** motivational system across **24 screens (V6.4 spec)**.

---

## Core Architecture & Features

- **Flat Feature-First Codebase (`lib/`):** 39 lean Dart files organized under `lib/core/`, `lib/data/`, and `lib/features/` (zero Clean Architecture boilerplate).
- **FSRS 5-Level Engine (`fsrs ^2.0.1`):** Deterministic replay from Append-Only `review_logs`, 5-level mastery scale (`L1–L5` × 4 = 20-segment gauge), Golden Time detection (`0.75..0.90` retrievability), and real next-interval previews on Flashcard rating buttons.
- **6 Practice Modes + 4-Skill Mixed Mode + Wrong-Word Clinic:**
  - `12` Speak Practice (Word-Level Levenshtein STT + `alternates` + 1-tap Dictation fallback)
  - `13` Single-Step 3D Flashcard (swipe left/right or 4 FSRS ratings)
  - `14` Meaning Quiz (4 choices, Combo `x1.5`, TTS audio, Hint booster)
  - `15` Audio Dictation (Dark Wave Banner, Auto-Scale Keycaps for 12–15 chars on `360px`, LCS Alignment Diff)
  - `16` Matching Pairs (Instant Match on 2nd tap, 3 Hearts, 6/6 perfect scoring)
  - `17` Sentence Builder (100% offline POS-colored chips from `starter_a1.json`, zero external tunnel)
  - `MixedSkillsScreen` rotating all 4 skills through a single `ReviewSessionCoordinator` with Single-Commit Guard
- **Research Integrity & Thai PDPA Compliance:**
  - **Thai PDPA Sections 19, 20, 23, 33:** Readable full Privacy Notice (`02`, `23`), separate Guardian Verification for minors `<20`, gated `telemetry` collection, Personal UTF-8 BOM CSV export, and permanent Account/Data Erasure (`deleteAccountAndWithdrawConsent`).
  - **Pre-test / Post-test Strict Isolation:** Pre-test confirmation (single attempt), server-enforced 168-hour (Day 7) Post-test lock via `request.time` in `firestore.rules`, isolated from FSRS cards & Wrong-Word Clinic.
  - **Dual-Currency & Online-Only Atomic Shop:** `spendablePoints` deducted inside `runTransaction`; `cumulativeScore` is monotonically immutable for research scoring.
  - **Fresh-UUID Tombstone Wins & 6-Second Soft-Delete Undo:** Deleting and re-adding the same word always mints a fresh UUID v4 document.
- **6 WCAG 2.1 Verified Themes (`test/core/wcag_contrast_test.dart`):**
  - Free (`23`): `Lumina Daylight`, `Warm Paper`, `Deep Focus` (`reduceMotion: true`)
  - Reward Shop (`21` / `22`): `Midnight Aurora`, `Sakura Study`, `Matcha Zen`
- **160-Word Offline A1–A2 Dataset (`assets/data/starter_a1.json`):** 6 packs (`Travel`, `Food`, `Daily`, `Study`, `Work & Tech`, `Health & Sport`) ready for 28-day field trials.

---

## Unified Firestore Schema (`users/{uid}`)

- `users/{uid}` — profile, PDPA consent, dual-currency (`cumulativeScore`, `spendablePoints`), boosters (`streakShieldCount`, `hintCount`), theme & outfit, Pre/Post-test timestamps
- `users/{uid}/categories/{catId}` — categories (`deletedAt` tombstone)
- `users/{uid}/words/{uuid}` — vocab cards with FSRS state (`deletedAt` tombstone)
- `users/{uid}/review_logs/{logId}` — append-only review history
- `users/{uid}/assessments/{pre_test|post_test}` — isolated immutable assessment records
- `users/{uid}/inventory/{itemId}` — server purchase ledger
- `users/{uid}/quests/{yyyy-MM-dd}` — daily quest progress & idempotent claims
- `users/{uid}/telemetry/{eventId}` — PDPA-gated research events

---

## Development, Testing & Release Build

```powershell
# 1. Install dependencies
flutter pub get

# 2. Static analysis & full test suite (43 tests incl. WCAG 2.1, FSRS, PDPA, Shop Tx, and 24-screen 360x800 E2E)
flutter analyze
flutter test

# 3. Deploy Firestore Security Rules (vocab-learning-app-219ef)
firebase deploy --only firestore:rules

# 4. Build signed split-per-ABI Release APKs (requires local android/key.properties)
flutter build apk --release --split-per-abi
```

## Chapter 4 Anonymized Research Data Export

```powershell
# Self-test exporter without Firebase credentials
python tools/export_thesis_data.py --self-test

# Export anonymized PDPA-consented CSV + Paired t-test summary (SPSS/Excel ready)
python tools/export_thesis_data.py --service-account serviceAccountKey.json --out thesis_chapter4.csv
```
