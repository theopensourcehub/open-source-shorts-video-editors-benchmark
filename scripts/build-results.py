"""Builds results/results.csv and results/results.json of a benchmark repo from runs/*/result.json.

Usage: python3 -I build-results.py <benchmark repo folder>
Only public fields are written. Private search data is never read or written.
Order: Yes, Partly, then the rest; inside each, by quality (high first), then by total minutes.
"""
import csv, json, sys
from pathlib import Path

repo = Path(sys.argv[1]).expanduser()
FIELDS = ["tool", "repo", "url", "version", "tested_on", "result", "failure_cause", "quality_1_5",
          "install_minutes", "run_minutes", "cost_usd", "paid_apis_used", "accounts_needed",
          "agent_interface", "agent_usability", "license", "summary"]
ORDER = {"Yes": 0, "Partly": 1}
rows = []
for f in sorted(repo.glob("runs/*/result.json")):
    d = json.loads(f.read_text())
    rows.append({
        "tool": d.get("tool_name") or d["repo"].split("/")[1],
        "repo": d["repo"],
        "url": f"https://github.com/{d['repo']}",
        "version": d.get("version") or d.get("commit", "")[:12],
        "tested_on": d.get("date"),
        "result": d.get("result"),
        "failure_cause": d.get("failure_cause") or "",
        "quality_1_5": d.get("quality_1_5") if d.get("quality_1_5") is not None else "",
        "install_minutes": d.get("install_minutes"),
        "run_minutes": d.get("run_minutes"),
        "cost_usd": d.get("cost_usd"),
        "paid_apis_used": "; ".join(d.get("paid_apis_used") or []),
        "accounts_needed": "; ".join(d.get("accounts_needed") or []),
        "agent_interface": d.get("agent_interface") or "",
        "agent_usability": d.get("agent_usability") or "",
        "license": d.get("license") or "",
        "summary": d.get("summary") or "",
    })
rows.sort(key=lambda r: (ORDER.get(r["result"], 2), -(r["quality_1_5"] or 0) if r["quality_1_5"] != "" else 0,
                         (r["install_minutes"] or 0) + (r["run_minutes"] or 0)))
out = repo / "results"; out.mkdir(exist_ok=True)
with open(out / "results.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, FIELDS); w.writeheader(); w.writerows(rows)
(out / "results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
print(f"{len(rows)} tools -> results/results.csv, results/results.json")
