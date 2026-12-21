#!/usr/bin/env bash
# prune_backups.sh - keep disk from filling with hourly Paperclip DB dumps and daily full backups.
#
# Rules (2026-12-21, after the box hit 99% full):
#   Paperclip DB dumps  ~/.paperclip/instances/*/data/backups/paperclip-<date>-<time>.sql.gz
#     keep: newest 3 + the last dump of each older day
#   Gabimaru full backups  archives/gabimaru-full-<date>[-media].tar* / .crypt
#     keep: newest 3 days
#   Gabimaru doc backups   archives/gabimaru-backup-<date>.tar.gz
#     keep: all (they are tiny)
#
# Usage: prune_backups.sh [--dry-run]
set -euo pipefail
DRY=0
[[ "${1:-}" == "--dry-run" ]] && DRY=1

python3 - "$DRY" <<'PY'
import sys, os, glob, re, collections, subprocess
dry = sys.argv[1] == "1"

def rm(path):
    size = os.path.getsize(path)
    if dry:
        print(f"DRY would delete {path} ({size/1e6:.0f} MB)")
    else:
        os.remove(path)
        print(f"deleted {path} ({size/1e6:.0f} MB)")
    return size

freed = 0

# ---- Paperclip hourly DB dumps -------------------------------------------------
for d in glob.glob(os.path.expanduser("~/.paperclip/instances/*/data/backups")):
    files = sorted(glob.glob(os.path.join(d, "paperclip-*.sql.gz")))
    if not files:
        continue
    by_day = collections.OrderedDict()
    for f in files:
        m = re.search(r"paperclip-(\d{8})-", f)
        if not m:
            continue
        by_day.setdefault(m.group(1), []).append(f)
    keep = set(files[-3:])
    for day in sorted(by_day)[:-1]:
        keep.add(by_day[day][-1])
    for f in files:
        if f not in keep:
            freed += rm(f)

# ---- Gabimaru full backups: newest 3 days --------------------------------------
arch = "/opt/data/workspace/gabimaru-backup/archives"
full = sorted(glob.glob(os.path.join(arch, "gabimaru-full-*")))
days = sorted({re.search(r"gabimaru-full-(\d{4}-\d{2}-\d{2})", f).group(1)
               for f in full if re.search(r"gabimaru-full-(\d{4}-\d{2}-\d{2})", f)})
drop = set(days[:-3])
for f in full:
    m = re.search(r"gabimaru-full-(\d{4}-\d{2}-\d{2})", f)
    if m and m.group(1) in drop:
        freed += rm(f)

print(f"total freed {freed/1e9:.2f} GB")
PY

df -h /opt/data | tail -1
