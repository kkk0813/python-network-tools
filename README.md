# Python Network Tools

A collection of Python scripts for network reconnaissance and IP intelligence gathering, built to demonstrate practical networking and scripting skills.

---

## Tools

### 1. Network Reconnaissance Tool
`network_reconnaissance_tool.py`

Investigates a list of target IP addresses by running three checks in sequence — ping reachability, TCP port scanning, and geolocation enrichment. All findings are logged with timestamps and exported as a structured JSON report.

**What it does:**
- Pings each target with 2 packets to confirm reachability
- Scans ports 22, 80, 443, and 3389 for open TCP connections
- Queries ipapi.co to retrieve city, country, and organisation data
- Logs every action to both the terminal and `recon_report.log`
- Exports full results to `recon_report.json`

**Libraries used:**

| Library | Purpose |
|---|---|
| `socket` | TCP port scanning via `connect_ex()` |
| `subprocess` | Running system `ping` command and capturing output |
| `requests` | HTTP GET requests to the geolocation API |
| `json` | Serialising results to a structured report file |
| `logging` | Timestamped dual-output logging to terminal and file |
| `time` | Rate limit handling between API calls |

**Sample output:**
```
2026-03-19 19:38:43 | INFO | Start recon on 8.8.8.8
2026-03-19 19:38:44 | INFO | 8.8.8.8 is reachable
2026-03-19 19:38:47 | INFO | 8.8.8.8 open ports: [443]
2026-03-19 19:38:48 | INFO | 8.8.8.8 -> Mountain View, United States, Google LLC
2026-03-19 19:38:50 | INFO | Recon complete. Report saved to recon_report.json
```

**Sample `recon_report.json`:**
```json
[
    {
        "ip": "8.8.8.8",
        "reachable": true,
        "open_ports": [443],
        "city": "Mountain View",
        "country_name": "United States",
        "org": "Google LLC"
    }
]
```

---

### 2. IP Intelligence Tool
`ip_intelligence_tool.py`

Queries a single IP address against the ipapi.co geolocation API and prints key network intelligence fields — IP, city, country, and owning organisation. Logs results to both terminal and `ip_report.log`.

**Libraries used:**

| Library | Purpose |
|---|---|
| `requests` | HTTP GET requests to the geolocation API |
| `json` | Parsing the API JSON response |
| `logging` | Timestamped dual-output logging to terminal and file |

---

## Requirements

Python 3.8 or above. Install the one external dependency:

```
pip install requests
```

All other libraries (`socket`, `subprocess`, `json`, `logging`, `time`) are part of the Python standard library — no additional installation needed.

---

## How to Run

```
python network_reconnaissance_tool.py
python ip_intelligence_tool.py
```

**Note:** `ipapi.co` free tier is limited to 30 requests per hour. If geolocation returns `"Unavailable"`, wait an hour and re-run. The ping and port scan steps are unaffected by this limit.

**Windows only** — the ping command uses `-n` flag (Windows syntax). On Linux/Mac change `-n` to `-c` in the `subprocess.run()` call.

---

## Output Files

Both scripts generate output files at runtime. These are excluded from the repository via `.gitignore`:

| File | Description |
|---|---|
| `recon_report.json` | Full recon results in structured JSON |
| `recon_report.log` | Timestamped log of the recon run |
| `ip_report.log` | Timestamped log of the IP intelligence run |