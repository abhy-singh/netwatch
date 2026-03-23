# NetWatch 🔒

A network security toolkit I built for my Cybersecurity degree at AUT. It does port scanning, host discovery and generates basic reports. Built using only Python's standard library so there's nothing to install.

> **Note:** Only use this on networks you own or have permission to scan. Unauthorised scanning is illegal.

---

## What it does

- Port scanning (custom range or full 1-65535)
- Finds live hosts on a subnet
- Identifies common services on open ports
- Flags high risk ports (RDP, SMB, Telnet etc)
- Saves scan results as JSON and .txt reports

---

## Requirements

- Python 3.10+
- That's it, no pip install needed

---

## How to run

```bash
git clone https://github.com/abhy-singh/netwatch.git
cd netwatch
python3 netwatch.py
```

You'll get a menu with options:

```
[1] Port Scan          (custom range)
[2] Host Discovery     (subnet sweep)
[3] Full Port Scan     (1-65535)
[4] View Saved Reports
[5] Exit
```

---

## Example

```
[NetWatch] Select option: 1
Enter target IP or hostname: 192.168.1.1
Port range [default: 1-1024]:

[✓] Target resolved: 192.168.1.1
[*] Scanning 1024 ports...

PORT        SERVICE       RISK
22/tcp      SSH           LOW
80/tcp      HTTP          MEDIUM
445/tcp     SMB           HIGH  ⚠ review firewall

Summary: 3 open  |  High: 1  Medium: 1  Low: 1
```

---

## File structure

```
netwatch/
├── netwatch.py
├── modules/
│   ├── scanner.py
│   ├── host_discovery.py
│   ├── report.py
│   ├── banner.py
│   └── utils.py
├── reports/
├── requirements.txt
└── README.md
```

---

## Stuff I want to add later

- UDP scanning
- CVE lookup using the NVD API
- HTML report export
- Nmap integration

---

## Author

Abhy Singh — final year Cybersecurity student at AUT Auckland

- [LinkedIn](https://www.linkedin.com/in/abhy-singh-054671223)
- [GitHub](https://github.com/abhy-singh)
