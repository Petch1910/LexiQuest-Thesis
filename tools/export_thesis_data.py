#!/usr/bin/env python3
"""
LexiQuest-Thesis Anonymized Research Data Exporter (Chapter 4 SPSS/Excel CSV)
- Enforces Thai PDPA Section 20 consent filter (accepted == true AND (age >= 20 OR guardianVerified == true))
- Strips all PII (displayName, email, guardian details) and assigns anonymized IDs (P001, P002, ...)
- Computes Pre/Post gain, 28-day retention metrics, accuracy, and Paired t-test summary using stdlib only.

Usage:
  1) Self-test (no Firebase key required):
     python tools/export_thesis_data.py --self-test
  2) Live Firestore export (requires `pip install firebase-admin` + serviceAccountKey.json):
     python tools/export_thesis_data.py --service-account serviceAccountKey.json --out thesis_chapter4.csv
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


def has_pdpa_consent(user: dict[str, Any]) -> bool:
    consent = user.get("pdpaConsent") or {}
    age = int(user.get("age") or 0)
    return bool(consent.get("accepted")) and (
        age >= 20 or bool(consent.get("guardianVerified"))
    )


def anonymize_uid(uid: str, index: int) -> str:
    digest = hashlib.sha256(uid.encode("utf-8")).hexdigest()[:6].upper()
    return f"P{index:03d}_{digest}"


def build_participant_row(
    index: int,
    uid: str,
    user: dict[str, Any],
    words: list[dict[str, Any]],
    logs: list[dict[str, Any]],
    pre_test: dict[str, Any] | None,
    post_test: dict[str, Any] | None,
    now: datetime | None = None,
) -> dict[str, Any]:
    ref_now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    cutoff_28d = ref_now - timedelta(days=28)

    active_words = [w for w in words if not w.get("deletedAt")]
    mastered = sum(1 for w in active_words if int(w.get("memoryLevel") or 1) >= 4)

    total_reviews = len(logs)
    correct_reviews = sum(1 for l in logs if l.get("isCorrect") is True)
    accuracy_pct = round((correct_reviews / total_reviews) * 100, 2) if total_reviews else 0.0

    active_days: set[str] = set()
    for l in logs:
        ts = l.get("reviewedAt")
        dt = _to_utc_datetime(ts)
        if dt and dt >= cutoff_28d:
            active_days.add(dt.strftime("%Y-%m-%d"))

    pre_score = int(pre_test["score"]) if pre_test and "score" in pre_test else None
    pre_total = int(pre_test["total"]) if pre_test and "total" in pre_test else None
    post_score = int(post_test["score"]) if post_test and "score" in post_test else None
    post_total = int(post_test["total"]) if post_test and "total" in post_test else None
    gain = (
        post_score - pre_score
        if pre_score is not None and post_score is not None
        else None
    )

    age = int(user.get("age") or 0)
    return {
        "participant_id": anonymize_uid(uid, index),
        "age_group": "<20_guardian_verified" if age < 20 else ">=20_adult",
        "pre_score": "" if pre_score is None else pre_score,
        "pre_total": "" if pre_total is None else pre_total,
        "post_score": "" if post_score is None else post_score,
        "post_total": "" if post_total is None else post_total,
        "score_gain": "" if gain is None else gain,
        "total_words": len(active_words),
        "mastered_l4_l5": mastered,
        "retention_ratio_pct": round((mastered / len(active_words)) * 100, 2)
        if active_words
        else 0.0,
        "total_reviews": total_reviews,
        "accuracy_pct": accuracy_pct,
        "active_days_28d": len(active_days),
        "streak_days": int(user.get("streakDays") or 0),
        "cumulative_score": int(user.get("cumulativeScore") or 0),
    }


def _to_utc_datetime(val: Any) -> datetime | None:
    if val is None:
        return None
    if isinstance(val, datetime):
        return val if val.tzinfo else val.replace(tzinfo=timezone.utc)
    if isinstance(val, str):
        try:
            dt = datetime.fromisoformat(val.replace("Z", "+00:00"))
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except ValueError:
            return None
    return None


def compute_paired_t_summary(rows: list[dict[str, Any]]) -> dict[str, float | int]:
    pairs = [
        (float(r["pre_score"]), float(r["post_score"]))
        for r in rows
        if r["pre_score"] != "" and r["post_score"] != ""
    ]
    n = len(pairs)
    if n == 0:
        return {"n_paired": 0}
    diffs = [post - pre for pre, post in pairs]
    mean_pre = sum(p for p, _ in pairs) / n
    mean_post = sum(q for _, q in pairs) / n
    mean_diff = sum(diffs) / n
    if n < 2:
        return {
            "n_paired": n,
            "mean_pre": round(mean_pre, 3),
            "mean_post": round(mean_post, 3),
            "mean_gain": round(mean_diff, 3),
            "t_stat": 0.0,
        }
    var = sum((d - mean_diff) ** 2 for d in diffs) / (n - 1)
    sd = math.sqrt(var)
    t_stat = (mean_diff / (sd / math.sqrt(n))) if sd > 0 else float("inf")
    return {
        "n_paired": n,
        "mean_pre": round(mean_pre, 3),
        "mean_post": round(mean_post, 3),
        "mean_gain": round(mean_diff, 3),
        "sd_gain": round(sd, 3),
        "t_stat": round(t_stat, 4) if math.isfinite(t_stat) else 9999.0,
    }


def write_csv(rows: list[dict[str, Any]], out_path: Path) -> None:
    fieldnames = [
        "participant_id",
        "age_group",
        "pre_score",
        "pre_total",
        "post_score",
        "post_total",
        "score_gain",
        "total_words",
        "mastered_l4_l5",
        "retention_ratio_pct",
        "total_reviews",
        "accuracy_pct",
        "active_days_28d",
        "streak_days",
        "cumulative_score",
    ]
    # UTF-8 with BOM for clean Excel / SPSS import
    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def run_self_test() -> int:
    now = datetime(2026, 12, 26, 8, 0, tzinfo=timezone.utc)
    synthetic = [
        (
            "uid_adult_1",
            {
                "displayName": "PII_SHOULD_NOT_APPEAR",
                "email": "secret@kmutnb.ac.th",
                "age": 21,
                "pdpaConsent": {"accepted": True},
                "streakDays": 14,
                "cumulativeScore": 820,
            },
            [{"memoryLevel": 5}, {"memoryLevel": 4}, {"memoryLevel": 2, "deletedAt": "x"}],
            [{"isCorrect": True, "reviewedAt": now.isoformat()}],
            {"score": 6, "total": 15},
            {"score": 13, "total": 15},
        ),
        (
            "uid_minor_no_guardian",
            {
                "displayName": "MinorBlocked",
                "age": 17,
                "pdpaConsent": {"accepted": True, "guardianVerified": False},
            },
            [],
            [],
            {"score": 5, "total": 15},
            {"score": 10, "total": 15},
        ),
        (
            "uid_minor_ok",
            {
                "displayName": "MinorOK",
                "age": 18,
                "pdpaConsent": {"accepted": True, "guardianVerified": True},
                "streakDays": 9,
                "cumulativeScore": 610,
            },
            [{"memoryLevel": 4}, {"memoryLevel": 3}],
            [{"isCorrect": True, "reviewedAt": now.isoformat()}],
            {"score": 7, "total": 15},
            {"score": 12, "total": 15},
        ),
    ]

    rows: list[dict[str, Any]] = []
    idx = 1
    for uid, u, words, logs, pre, post in synthetic:
        if not has_pdpa_consent(u):
            continue
        rows.append(build_participant_row(idx, uid, u, words, logs, pre, post, now=now))
        idx += 1

    assert len(rows) == 2, f"Expected 2 PDPA-valid rows, got {len(rows)}"
    assert "PII_SHOULD_NOT_APPEAR" not in str(rows)
    assert "secret@kmutnb.ac.th" not in str(rows)
    assert rows[0]["score_gain"] == 7
    assert rows[0]["total_words"] == 2  # tombstoned word excluded
    assert rows[1]["age_group"] == "<20_guardian_verified"

    stats = compute_paired_t_summary(rows)
    assert stats["n_paired"] == 2
    assert stats["mean_gain"] == 6.0
    print(f"SELF-TEST PASS: {len(rows)} rows, stats={stats}")
    return 0


def run_live_export(service_account: Path, out_path: Path) -> int:
    try:
        import firebase_admin
        from firebase_admin import credentials, firestore
    except ImportError:
        print(
            "Missing dependency: run `pip install firebase-admin` first.",
            file=sys.stderr,
        )
        return 1

    if not firebase_admin._apps:
        firebase_admin.initialize_app(credentials.Certificate(str(service_account)))
    db = firestore.client()

    rows: list[dict[str, Any]] = []
    idx = 1
    for user_doc in db.collection("users").stream():
        u = user_doc.to_dict() or {}
        if not has_pdpa_consent(u):
            continue
        uid = user_doc.id
        words = [d.to_dict() or {} for d in user_doc.reference.collection("words").stream()]
        logs = [d.to_dict() or {} for d in user_doc.reference.collection("review_logs").stream()]
        pre_snap = user_doc.reference.collection("assessments").document("pre_test").get()
        post_snap = user_doc.reference.collection("assessments").document("post_test").get()
        rows.append(
            build_participant_row(
                idx,
                uid,
                u,
                words,
                logs,
                pre_snap.to_dict() if pre_snap.exists else None,
                post_snap.to_dict() if post_snap.exists else None,
            )
        )
        idx += 1

    write_csv(rows, out_path)
    stats = compute_paired_t_summary(rows)
    print(f"Exported {len(rows)} anonymized PDPA-consented participants -> {out_path}")
    print(f"Summary stats: {stats}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="LexiQuest-Thesis Anonymized CSV Exporter")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit self-test")
    parser.add_argument("--service-account", type=Path, help="Path to Firebase serviceAccountKey.json")
    parser.add_argument("--out", type=Path, default=Path("thesis_chapter4.csv"), help="Output CSV path")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.service_account:
        parser.error("Provide --service-account <path> or --self-test")
    return run_live_export(args.service_account, args.out)


if __name__ == "__main__":
    raise SystemExit(main())
