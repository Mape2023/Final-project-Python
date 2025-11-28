
import argparse
import csv
import platform
import subprocess
import time
from datetime import datetime
from pathlib import Path

def ping_once(host):
    system = platform.system().lower()
    if system == "windows":
        cmd = ["ping", "-n", "1", "-w", "1000", host]
    else:
        cmd = ["ping", "-c", "1", "-W", "1", host]

    try:
        start = time.time()
        proc = subprocess.run(cmd, capture_output=True, text=True)
        elapsed_ms = (time.time() - start) * 1000
        out = (proc.stdout or "") + (proc.stderr or "")
        out_lower = out.lower()
        reachable = (proc.returncode == 0)
        latency = None
        if reachable:
            import re
            m = re.search("time=<\\s*ms", out_lower)
            if m:
                latency = float(m.group(1))
            else:
                latency = round(elapsed_ms, 2)
        return reachable, latency
    except Exception:
        return False, None

def run_monitor(targets_path, results_path, interval, count):
    targets = [line.strip() for line in Path(targets_path).read_text().splitlines() if line.strip()]
    Path(results_path).parent.mkdir(parents=True, exist_ok=True)

    fieldnames = ["timestamp", "host", "reachable", "latency_ms"]
    with open(results_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        try:
            empty = (os.path.getsize(results_path) == 0)
        except Exception:
            empty = True
        if empty:
            writer.writeheader()
        for _ in range(count):
            for host in targets:
                reachable, latency = ping_once(host)
                writer.writerow({
                    "timestamp": datetime.utcnow().isoformat(timespec="seconds"),
                    "host": host,
                    "reachable": int(reachable),
                    "latency_ms": latency if latency is not None else ""
                })
            time.sleep(interval)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Network Health Monitor")
    parser.add_argument("--targets", required=True, help="Path to hosts.txt (one host per line)")
    parser.add_argument("--interval", type=int, default=5, help="Seconds between cycles")
    parser.add_argument("--count", type=int, default=4, help="Number of cycles")
    parser.add_argument("--out", default="data/results.csv", help="CSV output path")

    args = parser.parse_args()

    run_monitor(args.targets, args.out, args.interval, args.count)
    print("Done. Results written to {}".format(args.out))
