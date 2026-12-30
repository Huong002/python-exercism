#!/usr/bin/env python3
"""Orchestrator wave/sub-wave helper for python-exercism EN -> VI translation.

Implements the dispatch contract in:
    specs/001-vi-translation/contracts/orchestrator-dispatch.md
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROMPT_TEMPLATE = """Bạn là worker dịch thuật EN → VI cho repo /home/tranhuong/Documents/ps/python-exercism (nhánh 001-vi-translation).
Batch: {batch_id} | Register: {register}
Files ({file_count}): {files_json}

Quy tắc bắt buộc (từ tech-doc-translate-vi & vietnamese-tech-writing):
1. Turn 1: Đọc song song translation/glossary.json và toàn bộ files trong batch.
2. Turn 2: Ghi đè bản dịch tiếng Việt song song cho từng file:
   - Giữ nguyên 100% code fence (```...```), info string, inline code (`...`), URL, <a id>, <img src>.
   - Giữ nguyên thẻ mở/đóng ~~~~exercism/note|caution|advanced nhưng dịch prose bên trong.
   - Đổi shortcut reference link [id] thành [văn bản tiếng Việt][id] để không đứt [id]: url.
   - Thuật ngữ Tier 1 giữ tiếng Anh; Tier 2 dịch + (*English*) lần đầu trong file; cấm mọi calque trong glossary.
   - Unicode NFC, bỏ dấu kiểu mới (hoà, thuỷ, xoá, huỷ), register "{register}", 1 câu / 1 dòng.
   - KHÔNG sửa file .py, config.json, hay file ngoài batch.
3. Turn 3: Chạy `python3 translation/validate_exercism_vi.py --batch-id {batch_id} --json`.
   - Nếu exit != 0, chỉ sửa các file lỗi và chạy lại (tối đa 2 lượt sửa).
   - Trả về DUY NHẤT JSON tóm tắt theo contract orchestrator-dispatch.md. KHÔNG in lại nội dung file đã dịch."""


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def load_manifest(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_manifest(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def recompute_wave_status(manifest: dict[str, Any], wave_id: str) -> None:
    wave = next((w for w in manifest["waves"] if w["wave_id"] == wave_id), None)
    if not wave:
        return
    if wave["status"] == "paused_quota":
        return
    batches = [b for b in manifest["batches"] if b["wave_id"] == wave_id]
    statuses = {b["status"] for b in batches}
    if statuses == {"validated"}:
        wave["status"] = "completed"
    elif statuses == {"pending"}:
        wave["status"] = "pending"
    else:
        wave["status"] = "in_progress"


def cmd_status(manifest: dict[str, Any]) -> int:
    print(f"{'Wave':<28} {'Tier':>4} {'En':>5} {'Status':<13} {'Batches (val/tot)':>18} {'Files (val/tot)':>16}")
    print("-" * 92)
    for w in manifest["waves"]:
        wid = w["wave_id"]
        wb = [b for b in manifest["batches"] if b["wave_id"] == wid]
        wf = [f for f in manifest["files"] if f["wave_id"] == wid]
        b_val = sum(1 for b in wb if b["status"] == "validated")
        f_val = sum(1 for f in wf if f["status"] == "validated")
        en_s = "yes" if w["enabled"] else "no"
        print(f"{wid:<28} {w['tier']:>4} {en_s:>5} {w['status']:<13} {f'{b_val}/{len(wb)}':>18} {f'{f_val}/{len(wf)}':>16}")
    skipped = sum(1 for f in manifest["files"] if f["status"] == "skipped")
    total_val = sum(1 for f in manifest["files"] if f["status"] == "validated")
    print("-" * 92)
    print(f"Total files: {len(manifest['files'])} | validated: {total_val} | skipped (Tier D): {skipped}")
    return 0


def cmd_next_subwave(manifest: dict[str, Any], manifest_path: Path, args: argparse.Namespace) -> int:
    routing = manifest["routing"]
    pause_pct = float(routing["quota_pause_threshold_pct"])
    max_workers = int(routing["max_parallel_workers"])

    if args.wave:
        target_waves = [w for w in manifest["waves"] if w["wave_id"] == args.wave]
        if not target_waves:
            print(f"ERROR: Wave '{args.wave}' not found.", file=sys.stderr)
            return 2
    else:
        target_waves = [w for w in manifest["waves"] if w["enabled"] and w["status"] != "completed"]

    if not target_waves:
        print(json.dumps({"action": "done", "batches": []}, ensure_ascii=False, indent=2))
        return 0

    wave = target_waves[0]
    if args.quota_5h is not None and args.quota_5h >= pause_pct:
        wave["status"] = "paused_quota"
        save_manifest(manifest_path, manifest)
        print(
            json.dumps(
                {
                    "action": "paused_quota",
                    "wave_id": wave["wave_id"],
                    "quota_5h": args.quota_5h,
                    "threshold": pause_pct,
                    "batches": [],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    if args.quota_5h is not None and args.quota_5h >= 60:
        max_workers = min(max_workers, 3)
    if wave["wave_id"] == "wave-4-approaches-articles":
        max_workers = min(max_workers, 3)
    if args.limit is not None:
        max_workers = min(max_workers, args.limit)

    pending = [
        b for b in manifest["batches"] if b["wave_id"] == wave["wave_id"] and b["status"] == "pending"
    ][:max_workers]

    payloads = []
    for b in pending:
        files = b["file_paths"]
        prompt = PROMPT_TEMPLATE.format(
            batch_id=b["batch_id"],
            register=b["register"],
            file_count=len(files),
            files_json=json.dumps(files, ensure_ascii=False),
        )
        payloads.append(
            {
                "batch_id": b["batch_id"],
                "wave_id": b["wave_id"],
                "model_tier": b["model_tier"],
                "model": b["assigned_model"],
                "fallback_model": routing["models"][f"fallback_{b['model_tier']}"],
                "register": b["register"],
                "files": files,
                "est_en_tokens": b["est_en_tokens"],
                "glossary_path": "translation/glossary.json",
                "validator_cmd": f"python3 translation/validate_exercism_vi.py --batch-id {b['batch_id']} --json",
                "prompt": prompt,
            }
        )

    print(
        json.dumps(
            {
                "action": "dispatch" if payloads else "wait_or_done",
                "wave_id": wave["wave_id"],
                "max_workers": max_workers,
                "batches": payloads,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def cmd_mark_in_progress(manifest: dict[str, Any], manifest_path: Path, args: argparse.Namespace) -> int:
    batch = next((b for b in manifest["batches"] if b["batch_id"] == args.batch_id), None)
    if not batch:
        print(f"ERROR: Batch '{args.batch_id}' not found.", file=sys.stderr)
        return 2
    routing = manifest["routing"]
    if args.fallback:
        batch["fallback_used"] = True
        batch["assigned_model"] = routing["models"][f"fallback_{batch['model_tier']}"]
    batch["status"] = "in_progress"
    if args.worker_id:
        batch["worker_conversation_id"] = args.worker_id
    ts = now_iso()
    fset = set(batch["file_paths"])
    for f in manifest["files"]:
        if f["path"] in fset:
            f["status"] = "in_progress"
            f["updated_at"] = ts
    wave = next((w for w in manifest["waves"] if w["wave_id"] == batch["wave_id"]), None)
    if wave and wave["status"] == "paused_quota":
        wave["status"] = "in_progress"
    recompute_wave_status(manifest, batch["wave_id"])
    save_manifest(manifest_path, manifest)
    print(f"Marked {batch['batch_id']} in_progress (model={batch['assigned_model']})")
    return 0


def cmd_ingest_report(manifest: dict[str, Any], manifest_path: Path, args: argparse.Namespace) -> int:
    raw = sys.stdin.read() if args.report_json == "-" else Path(args.report_json).read_text(encoding="utf-8")
    report = json.loads(raw)
    batch_id = report["batch_id"]
    batch = next((b for b in manifest["batches"] if b["batch_id"] == batch_id), None)
    if not batch:
        print(f"ERROR: Batch '{batch_id}' not found.", file=sys.stderr)
        return 2

    ts = now_iso()
    exit_code = int(report.get("validator_exit", 1))
    model_used = report.get("model_used", batch["assigned_model"])
    fix_attempts = int(report.get("fix_attempts", 0))
    status = "validated" if (report.get("status") == "validated" and exit_code == 0) else "failed"

    batch["status"] = status
    batch["error_summary"] = report.get("notes") or None
    if model_used.startswith("Gemini Hydrogen"):
        batch["fallback_used"] = True

    file_statuses = {item["path"]: item for item in report.get("files", [])}
    for f in manifest["files"]:
        if f["batch_id"] != batch_id:
            continue
        item = file_statuses.get(f["path"], {})
        f["attempts"] = int(f.get("attempts", 0)) + 1 + fix_attempts
        f["model_used"] = model_used
        f["updated_at"] = ts
        if status == "validated" and item.get("status", "validated") == "validated":
            f["status"] = "validated"
            f["validator_exit"] = 0
        else:
            f["status"] = "failed" if item.get("status") != "validated" else "validated"
            f["validator_exit"] = 0 if f["status"] == "validated" else exit_code

    recompute_wave_status(manifest, batch["wave_id"])
    save_manifest(manifest_path, manifest)
    print(f"Ingested {batch_id}: status={status}, validator_exit={exit_code}, model={model_used}")
    return 0


def cmd_record_checkpoint(manifest: dict[str, Any], manifest_path: Path, args: argparse.Namespace) -> int:
    wave = next((w for w in manifest["waves"] if w["wave_id"] == args.wave), None)
    if not wave:
        print(f"ERROR: Wave '{args.wave}' not found.", file=sys.stderr)
        return 2
    if args.commit not in wave["checkpoint_commits"]:
        wave["checkpoint_commits"].append(args.commit)
    save_manifest(manifest_path, manifest)
    print(f"Recorded checkpoint {args.commit} on {args.wave}")
    return 0


def cmd_enable_wave(manifest: dict[str, Any], manifest_path: Path, args: argparse.Namespace) -> int:
    wave = next((w for w in manifest["waves"] if w["wave_id"] == args.wave), None)
    if not wave:
        print(f"ERROR: Wave '{args.wave}' not found.", file=sys.stderr)
        return 2
    wave["enabled"] = True
    save_manifest(manifest_path, manifest)
    print(f"Enabled wave {args.wave}")
    return 0


def cmd_retry_failed(manifest: dict[str, Any], manifest_path: Path, args: argparse.Namespace) -> int:
    routing = manifest["routing"]
    count = 0
    for b in manifest["batches"]:
        if args.wave and b["wave_id"] != args.wave:
            continue
        if b["status"] == "failed":
            b["status"] = "pending"
            b["fallback_used"] = True
            b["assigned_model"] = routing["models"][f"fallback_{b['model_tier']}"]
            b["error_summary"] = None
            fset = set(b["file_paths"])
            for f in manifest["files"]:
                if f["path"] in fset and f["status"] == "failed":
                    f["status"] = "pending"
            recompute_wave_status(manifest, b["wave_id"])
            count += 1
    save_manifest(manifest_path, manifest)
    print(f"Queued {count} failed batch(es) for retry on Gemini Hydrogen fallback.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Orchestrator helper for translation waves.")
    parser.add_argument("--manifest", default="translation/manifest.json", help="Manifest path.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show progress per wave.")

    p_next = sub.add_parser("next-subwave", help="Select next sub-wave batches.")
    p_next.add_argument("--wave", default=None)
    p_next.add_argument("--quota-5h", type=float, default=None)
    p_next.add_argument("--limit", type=int, default=None)

    p_mark = sub.add_parser("mark-in-progress", help="Mark a batch in_progress.")
    p_mark.add_argument("--batch-id", required=True)
    p_mark.add_argument("--worker-id", default=None)
    p_mark.add_argument("--fallback", action="store_true")

    p_ing = sub.add_parser("ingest-report", help="Ingest worker JSON report.")
    p_ing.add_argument("--report-json", required=True, help="JSON path or '-' for stdin.")

    p_ckpt = sub.add_parser("record-checkpoint", help="Record checkpoint commit SHA.")
    p_ckpt.add_argument("--wave", required=True)
    p_ckpt.add_argument("--commit", required=True)

    p_en = sub.add_parser("enable-wave", help="Enable a wave in manifest.")
    p_en.add_argument("--wave", required=True)

    p_ret = sub.add_parser("retry-failed", help="Queue failed batches for Hydrogen fallback.")
    p_ret.add_argument("--wave", default=None)

    args = parser.parse_args()
    mpath = Path(args.manifest)
    if not mpath.exists():
        print(f"ERROR: Manifest '{mpath}' not found.", file=sys.stderr)
        return 2
    manifest = load_manifest(mpath)

    if args.cmd == "status":
        return cmd_status(manifest)
    if args.cmd == "next-subwave":
        return cmd_next_subwave(manifest, mpath, args)
    if args.cmd == "mark-in-progress":
        return cmd_mark_in_progress(manifest, mpath, args)
    if args.cmd == "ingest-report":
        return cmd_ingest_report(manifest, mpath, args)
    if args.cmd == "record-checkpoint":
        return cmd_record_checkpoint(manifest, mpath, args)
    if args.cmd == "enable-wave":
        return cmd_enable_wave(manifest, mpath, args)
    if args.cmd == "retry-failed":
        return cmd_retry_failed(manifest, mpath, args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
