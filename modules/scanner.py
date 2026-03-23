import socket
import threading
from datetime import datetime
from .utils import Colors, get_service_name, get_risk_level


class PortScanner:
    """
    Multi-threaded TCP port scanner with service identification and risk assessment.
    """

    def __init__(self, target: str, port_range: str = "1-1024", timeout: float = 0.5, threads: int = 100):
        self.target = target
        self.port_range = port_range
        self.timeout = timeout
        self.thread_count = threads
        self.open_ports = []
        self._lock = threading.Lock()

    def resolve_target(self) -> str | None:
        try:
            return socket.gethostbyname(self.target)
        except socket.gaierror:
            return None

    def _scan_port(self, ip: str, port: int):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((ip, port))
            if result == 0:
                # Try banner grab
                banner = ""
                try:
                    sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
                    banner = sock.recv(1024).decode(errors="ignore").strip().split("\n")[0]
                except Exception:
                    pass
                with self._lock:
                    self.open_ports.append({
                        "port": port,
                        "service": get_service_name(port),
                        "banner": banner[:80] if banner else "",
                        "risk": "HIGH" if port in {23, 21, 135, 139, 445, 1433, 3389, 5900, 161}
                                else "MEDIUM" if port in {80, 8080, 3306, 5432, 6379, 27017}
                                else "LOW"
                    })
            sock.close()
        except Exception:
            pass

    def scan(self) -> dict:
        start_time = datetime.now()
        print(f"\n  {Colors.CYAN}[*] Resolving target...{Colors.RESET}")

        ip = self.resolve_target()
        if not ip:
            print(f"  {Colors.RED}[!] Could not resolve host: {self.target}{Colors.RESET}")
            return {}

        print(f"  {Colors.GREEN}[✓] Target: {self.target} ({ip}){Colors.RESET}")

        # Parse port range
        try:
            start_port, end_port = map(int, self.port_range.split("-"))
        except ValueError:
            print(f"  {Colors.RED}[!] Invalid port range format. Use start-end (e.g. 1-1024){Colors.RESET}")
            return {}

        ports = list(range(start_port, end_port + 1))
        total = len(ports)
        print(f"  {Colors.CYAN}[*] Scanning {total} ports on {ip}...{Colors.RESET}\n")

        # Thread batching
        self.open_ports = []
        batches = [ports[i:i + self.thread_count] for i in range(0, len(ports), self.thread_count)]

        scanned = 0
        for batch in batches:
            threads = []
            for port in batch:
                t = threading.Thread(target=self._scan_port, args=(ip, port), daemon=True)
                threads.append(t)
                t.start()
            for t in threads:
                t.join()
            scanned += len(batch)
            pct = int((scanned / total) * 30)
            bar = "█" * pct + "░" * (30 - pct)
            print(f"  \r  [{Colors.CYAN}{bar}{Colors.RESET}] {scanned}/{total}", end="", flush=True)

        duration = (datetime.now() - start_time).total_seconds()
        self.open_ports.sort(key=lambda x: x["port"])

        print(f"\n\n  {Colors.GREEN}[✓] Scan complete in {duration:.2f}s{Colors.RESET}")

        return {
            "target": self.target,
            "ip": ip,
            "port_range": self.port_range,
            "duration": round(duration, 2),
            "timestamp": datetime.now().isoformat(),
            "open_ports": self.open_ports
        }

    def display_results(self, results: dict):
        if not results:
            return

        open_ports = results.get("open_ports", [])

        if not open_ports:
            print(f"  {Colors.YELLOW}[~] No open ports found in range {results['port_range']}.{Colors.RESET}")
            return

        print(f"  {Colors.BOLD}{Colors.WHITE}{'PORT':<10}{'SERVICE':<22}{'RISK':<18}{'BANNER'}{Colors.RESET}")
        print(f"  {Colors.DIM}{'─'*70}{Colors.RESET}")

        for entry in open_ports:
            port_str = f"{Colors.CYAN}{entry['port']}/tcp{Colors.RESET}"
            svc_str  = f"{Colors.WHITE}{entry['service']:<22}{Colors.RESET}"
            risk_col = Colors.RED if entry["risk"] == "HIGH" else Colors.YELLOW if entry["risk"] == "MEDIUM" else Colors.GREEN
            risk_str = f"{risk_col}{entry['risk']:<10}{Colors.RESET}"
            banner   = f"{Colors.DIM}{entry['banner']}{Colors.RESET}" if entry["banner"] else ""
            print(f"  {port_str:<20}{svc_str}{risk_str}  {banner}")

        high   = sum(1 for p in open_ports if p["risk"] == "HIGH")
        medium = sum(1 for p in open_ports if p["risk"] == "MEDIUM")
        low    = sum(1 for p in open_ports if p["risk"] == "LOW")

        print(f"\n  {Colors.DIM}{'─'*70}{Colors.RESET}")
        print(f"  Summary: {Colors.GREEN}{len(open_ports)} open{Colors.RESET}  |  "
              f"{Colors.RED}High: {high}{Colors.RESET}  "
              f"{Colors.YELLOW}Medium: {medium}{Colors.RESET}  "
              f"{Colors.GREEN}Low: {low}{Colors.RESET}")
