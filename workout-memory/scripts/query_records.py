#!/usr/bin/env python3
"""Query and summarize personal records and bests from ~/Health/Workout/workout_log.jsonl."""

import json
from pathlib import Path
import sys

def flatten_reps(val):
    if val is None:
        return []
    if isinstance(val, (int, float)):
        return [int(val)]
    if isinstance(val, list):
        out = []
        for x in val:
            out.extend(flatten_reps(x))
        return out
    return []

def format_rpe(val):
    if val is None:
        return "not recorded"
    if isinstance(val, dict):
        return ", ".join(f"{k}: {v}" for k, v in val.items())
    return str(val)

def main():
    log_path = Path.home() / "Health/Workout/workout_log.jsonl"
    if not log_path.exists():
        print(f"Log file not found: {log_path}", file=sys.stderr)
        sys.exit(1)

    rows = []
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue

    groups = {}
    for r in rows:
        ex = r.get("exercise", "Unknown")
        groups.setdefault(ex, []).append(r)

    print(f"Total exercises: {len(groups)} | Total records: {len(rows)}\n")

    for name, records in sorted(groups.items()):
        is_cardio = name.lower() in {"walking", "walking treadmill", "stair machine"} or any(
            r.get("duration_minutes") or r.get("distance_km") for r in records
        )
        is_assisted = "assisted" in name.lower()

        loaded_records = [
            r for r in records
            if r.get("weight_kg") is not None and isinstance(r.get("weight_kg"), (int, float))
        ]

        if loaded_records and not is_cardio:
            def sort_key(r):
                reps = flatten_reps(r.get("reps"))
                max_rep = max(reps) if reps else 0
                sets = r.get("sets") if isinstance(r.get("sets"), int) else 0
                return (r.get("weight_kg", 0), max_rep, sets)

            best = max(loaded_records, key=sort_key)
            reps_list = flatten_reps(best.get("reps"))
            reps_str = "/".join(map(str, reps_list)) if reps_list else "reps not recorded"
            load_label = "assistance" if is_assisted else "load"
            weight_str = f"{best['weight_kg']} kg ({load_label})"
            if best.get("weight_lb"):
                weight_str += f" / {best['weight_lb']} lb"

            rpe_str = format_rpe(best.get("rpe"))
            print(f"- {name}: {weight_str}, {best.get('sets')} sets × {reps_str} (RPE: {rpe_str}) [{best.get('date')}]")

        elif is_cardio:
            best = max(
                records,
                key=lambda r: (
                    r.get("duration_minutes") or (r.get("duration_seconds", 0) / 60) or 0,
                    r.get("distance_km") or 0,
                )
            )
            dur = best.get("duration_minutes") or (round(best.get("duration_seconds", 0) / 60) if best.get("duration_seconds") else "N/A")
            dist = best.get("distance_km", "N/A")
            spd = best.get("speed_kmh", "N/A")
            incline = best.get("peak_incline") or best.get("incline") or "N/A"
            print(f"- {name} (Cardio): {dur} min, {dist} km, {spd} km/h, incline: {incline}% [{best.get('date')}]")

        else:
            best = max(
                records,
                key=lambda r: (
                    max(flatten_reps(r.get("reps")) or [0]),
                    r.get("sets") if isinstance(r.get("sets"), int) else 0,
                )
            )
            reps_list = flatten_reps(best.get("reps"))
            reps_str = "/".join(map(str, reps_list)) if reps_list else "reps not recorded"
            print(f"- {name} (Bodyweight/Unloaded): {best.get('sets')} sets × {reps_str} [{best.get('date')}]")

if __name__ == "__main__":
    main()
