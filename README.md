# 🔒 NetWatch — Network Security Toolkit

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A multi-feature **network security toolkit** built in Python for scanning, host discovery, and incident reporting. Developed as part of a Bachelor of Computer & Information Sciences (Cybersecurity major) at **Auckland University of Technology**.

> ⚠️ **For authorised and educational use only.** Only run against networks and systems you have explicit permission to scan.

---

## 🚀 Features

| Feature | Description |
|---|---|
| **Port Scanner** | Multi-threaded TCP port scanner with service identification |
| **Host Discovery** | Sweep a subnet to find live hosts without root privileges |
| **Full Port Scan** | Scan all 65,535 ports on a target |
| **Risk Assessment** | Classifies open ports as HIGH / MEDIUM / LOW risk |
| **Banner Grabbing** | Attempts to grab service banners for fingerprinting |
| **Report Generation** | Auto-saves results as JSON + human-readable TXT |

---

## 📋 Requirements

- Python **3.10+**
- No external dependencies — uses the Python standard library only

---

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/abhysingh/netwatch.git
cd netwatch

# Run directly (no install needed)
python3 netwatch.py
```

---

## 🖥️ Usage

```bash
python3 netwatch.py
```

You'll be presented with the main menu:

```
 ███╗   ██╗███████╗████████╗██╗    ██╗ █████╗ ████████╗ ██████╗██╗  ██╗
 ...

  ┌─────────────────────────────────────────┐
  │           NETWATCH MAIN MENU            │
  ├─────────────────────────────────────────┤
  │  [1] Port Scan          (custom range)  │
  │  [2] Host Discovery     (subnet sweep)  │
  │  [3] Full Port Scan     (1-65535)       │
  │  [4] View Saved Reports                 │
  │  [5] Exit                               │
  └─────────────────────────────────────────┘
```

### Example — Port Scan

```
[NetWatch] Select option: 1
  Enter target IP or hostname: 192.168.1.1
  Port range (e.g. 1-1024) [default: 1-1024]:

  [✓] Target: 192.168.1.1 (192.168.1.1)
  [*] Scanning 1024 ports...

  PORT        SERVICE                RISK      BANNER
  ──────────────────────────────────────────────────────
  22/tcp      SSH                    LOW
  80/tcp      HTTP                   MEDIUM    HTTP/1.1 200 OK
  443/tcp     HTTPS                  LOW
  445/tcp     SMB                    HIGH

  Summary: 4 open  |  High: 1  Medium: 1  Low: 2
```

### Example — Host Discovery

```
[NetWatch] Select option: 2
  Enter subnet (e.g. 192.168.1.0/24): 192.168.1.0/24

  [*] Sweeping 254 hosts on 192.168.1.0/24...

  IP ADDRESS          HOSTNAME                           PORT RESPONDED
  ─────────────────────────────────────────────────────────────────────
  192.168.1.1         router.local                       80
  192.168.1.10        desktop-abc.local                  445
  192.168.1.25        N/A                                22

  [✓] 3 live host(s) found out of 254 scanned.
```

---

## 📁 Project Structure

```
netwatch/
├── netwatch.py              # Main entry point
├── requirements.txt
├── README.md
├── reports/                 # Auto-generated scan reports
│   ├── *.json
│   └── *.txt
└── modules/
    ├── __init__.py
    ├── banner.py            # ASCII banner
    ├── scanner.py           # Multi-threaded port scanner
    ├── host_discovery.py    # Subnet host discovery
    ├── report.py            # JSON + TXT report generator
    └── utils.py             # Colors, menus, port database
```

---

## 📊 Risk Classification

| Risk Level | Port Examples | Why It Matters |
|---|---|---|
| 🔴 **HIGH** | 23 (Telnet), 445 (SMB), 3389 (RDP), 5900 (VNC) | Commonly exploited, often unnecessary |
| 🟡 **MEDIUM** | 80 (HTTP), 3306 (MySQL), 8080 (HTTP Alt) | Attack surface if misconfigured |
| 🟢 **LOW** | 22 (SSH), 443 (HTTPS), 53 (DNS) | Generally expected / lower risk |

---

## 🗺️ Roadmap

- [ ] UDP port scanning
- [ ] OS fingerprinting
- [ ] CVE lookup integration (via NVD API)
- [ ] HTML/PDF report export
- [ ] Nmap integration mode
- [ ] Slack/email alert notifications

---

## 👤 Author

**Abhy Singh**
- 🎓 Bachelor of Computer & Information Sciences — Cybersecurity, AUT
- 🔗 [LinkedIn](https://linkedin.com/in/abhysingh)
- 🐙 [GitHub](https://github.com/abhysingh)

---

## ⚖️ Legal Disclaimer

This tool is intended for **educational purposes** and **authorised network testing only**.
Unauthorised scanning of networks or systems is illegal in New Zealand under the
[Crimes Act 1961](https://www.legislation.govt.nz/act/public/1961/0043/latest/DLM327382.html).
The author assumes no responsibility for misuse.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
