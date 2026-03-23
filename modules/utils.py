class Colors:
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    RED     = "\033[91m"
    PURPLE  = "\033[95m"
    BLUE    = "\033[94m"
    WHITE   = "\033[97m"
    DIM     = "\033[2m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"


MENU = f"""
{Colors.CYAN}  ┌─────────────────────────────────────────┐
  │           NETWATCH MAIN MENU            │
  ├─────────────────────────────────────────┤
  │  {Colors.WHITE}[1]{Colors.CYAN} Port Scan          (custom range)    │
  │  {Colors.WHITE}[2]{Colors.CYAN} Host Discovery     (subnet sweep)    │
  │  {Colors.WHITE}[3]{Colors.CYAN} Full Port Scan     (1-65535)         │
  │  {Colors.WHITE}[4]{Colors.CYAN} View Saved Reports                   │
  │  {Colors.WHITE}[5]{Colors.CYAN} Exit                                 │
  └─────────────────────────────────────────┘{Colors.RESET}"""


def print_menu():
    print(MENU)


def get_input(prompt: str) -> str:
    return input(f"{Colors.CYAN}{prompt}{Colors.RESET}")


# Common port descriptions for human-readable output
COMMON_PORTS = {
    20:   "FTP Data",
    21:   "FTP Control",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    67:   "DHCP Server",
    68:   "DHCP Client",
    69:   "TFTP",
    80:   "HTTP",
    110:  "POP3",
    119:  "NNTP",
    123:  "NTP",
    135:  "MS RPC",
    137:  "NetBIOS Name",
    138:  "NetBIOS Datagram",
    139:  "NetBIOS Session",
    143:  "IMAP",
    161:  "SNMP",
    162:  "SNMP Trap",
    179:  "BGP",
    389:  "LDAP",
    443:  "HTTPS",
    445:  "SMB",
    465:  "SMTPS",
    514:  "Syslog",
    587:  "SMTP (Submission)",
    636:  "LDAPS",
    993:  "IMAPS",
    995:  "POP3S",
    1433: "MSSQL",
    1521: "Oracle DB",
    1723: "PPTP VPN",
    2049: "NFS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP Alt",
    8443: "HTTPS Alt",
    8888: "HTTP Dev",
    9200: "Elasticsearch",
    27017:"MongoDB",
}


def get_service_name(port: int) -> str:
    return COMMON_PORTS.get(port, "Unknown")


# Risk levels for common open ports
HIGH_RISK_PORTS = {23, 21, 135, 137, 138, 139, 445, 1433, 3389, 5900, 161}
MEDIUM_RISK_PORTS = {80, 8080, 8888, 3306, 5432, 6379, 27017, 9200}


def get_risk_level(port: int) -> str:
    if port in HIGH_RISK_PORTS:
        return f"{Colors.RED}HIGH{Colors.RESET}"
    elif port in MEDIUM_RISK_PORTS:
        return f"{Colors.YELLOW}MEDIUM{Colors.RESET}"
    else:
        return f"{Colors.GREEN}LOW{Colors.RESET}"
