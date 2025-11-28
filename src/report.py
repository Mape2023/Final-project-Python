
import argparse
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

matplotlib.rcParams['font.family'] = 'DejaVu Sans'

def summarize(results_path):
    totals = defaultdict(lambda: {"up": 0, "down": 0})
    with open(results_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            host = row.get("host")
            reachable = row.get("reachable")
            if str(reachable) in ("1", "True", "true"):
                totals[host]["up"] += 1
            else:
                totals[host]["down"] += 1
    summary = []
    for host, counts in totals.items():
        total = counts["up"] + counts["down"]
        uptime_pct = round((counts["up"] / float(total)) * 100.0, 2) if total else 0.0
        summary.append({
            "host": host,
            "checks": total,
            "up": counts["up"],
            "down": counts["down"],
            "uptime_percent": uptime_pct,
        })
    return summary

def write_summary(summary, out_csv):
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["host", "checks", "up", "down", "uptime_percent"])
        writer.writeheader()
        for row in summary:
            writer.writerow(row)

def plot_uptime(summary, out_png):
    hosts = [row["host"] for row in summary]
    uptimes = [row["uptime_percent"] for row in summary]

    plt.figure(figsize=(8, 4))
    bars = plt.bar(hosts, uptimes, color="#4e79a7")
    plt.title("Uptime Percentage per Host")
    plt.xlabel("Host")
    plt.ylabel("Uptime (%)")
    plt.ylim(0, 100)
    plt.grid(axis='y', linestyle='--', alpha=0.4)

    for bar, val in zip(bars, uptimes):
        plt.text(bar.get_x() + bar.get_width()/2.0, bar.get_height() + 1.0, "{:.1f}%".format(val), ha='center', va='bottom', fontsize=8)

    Path(out_png).parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(out_png)
    plt.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate uptime summary and chart from results.csv")
    parser.add_argument("--results", required=True, help="Path to results CSV produced by monitor.py")
    parser.add_argument("--out", default="reports/uptime_summary.csv", help="Output CSV for summary")
    parser.add_argument("--plot", default="reports/uptime_chart.png", help="Output PNG chart path")

    args = parser.parse_args()

    summary = summarize(args.results)
    write_summary(summary, args.out)
    plot_uptime(summary, args.plot)
    print("Summary saved to {}; chart saved to {}".format(args.out, args.plot))
