# Network Health Monitor

## 📌 Project Overview
The **Network Health Monitor** is a simple Python-based command-line tool designed to check the reachability of multiple hosts or IP addresses. It periodically pings each host, logs the results, and generates a summary report with a visual chart of uptime percentages.

This project is ideal for beginners and IT professionals who want to learn about:
- Network monitoring basics
- File I/O operations
- Data analysis and visualization in Python

---

## ✅ Features
- **Ping Monitoring**: Periodically checks if hosts are reachable.
- **Logging**: Saves results (timestamp, host, status, latency) to a CSV file.
- **Summary Report**: Calculates uptime percentage for each host.
- **Visualization**: Generates a bar chart showing uptime percentages.
- **Cross-Platform**: Works on Windows, Linux, and macOS.

---

## 📂 Project Structure
```
network_health_monitor/
├── README.md
├── src/
│   ├── monitor.py       # Script to monitor hosts and log results
│   └── report.py        # Script to generate summary and chart
├── data/
│   ├── hosts.txt        # List of hosts to monitor
│   └── results.csv      # Created after monitoring
└── reports/
    ├── uptime_summary.csv
    └── uptime_chart.png
```

---

## ⚙️ Installation
1. Install Python 3.x
2. Install required library for charts:
   ```bash
   pip install matplotlib
   ```

---

## ▶️ Usage
### 1. Prepare Hosts File
Edit `data/hosts.txt` and add one host per line:
```
8.8.8.8
1.1.1.1
google.com
localhost
```

### 2. Run Monitoring Script
```bash
python src/monitor.py --targets data/hosts.txt --interval 5 --count 4
```
- `--targets`: Path to hosts file
- `--interval`: Seconds between ping cycles
- `--count`: Number of cycles to run

This creates `data/results.csv` with monitoring logs.

### 3. Generate Report and Chart
```bash
python src/report.py --results data/results.csv --out reports/uptime_summary.csv --plot reports/uptime_chart.png
```

---

## 📊 Output
- **uptime_summary.csv**: Shows checks, up/down counts, and uptime percentage per host.
- **uptime_chart.png**: Bar chart of uptime percentages.

---

## 🔍 Functionalities Explained
- **monitor.py**:
  - Reads hosts from `hosts.txt`
  - Pings each host and logs results to `results.csv`
- **report.py**:
  - Reads `results.csv`
  - Calculates uptime percentage per host
  - Saves summary to CSV and generates a chart

---

## 🚀 Future Enhancements
- Add email alerts for downtime
- Support asynchronous pinging for faster checks
- Build a web dashboard for real-time monitoring

