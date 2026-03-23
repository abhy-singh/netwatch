import socket
import threading
import ipaddress
from datetime import datetime
from .utils import Colors


class HostDiscovery:
    """
    Discovers live hosts on a subnet using TCP connect attempts
    on common ports (80, 443, 22, 445).
    No root/admin privileges required.
    """

    PROBE_PORTS = [80, 443, 22, 445, 8080, 135]

    def __init__(self, subnet: str, timeout: float = 0.4, threads: int = 50):
        self.subnet = subnet
        self.timeout = timeout
        self.thread_count = threads
        self.live_hosts = []
        self._lock = threading.Lock()

    def _probe_host(self, ip: str):
        for port in self.PROBE_PORTS:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(self.timeout)
                result = sock.connect_ex((ip, port))
                sock.close()
                if result == 0:
                    hostname = ""
                    try:
                        hostname = socket.gethostbyaddr(ip)[0]
                    except Exception:
                        pass
                    with self._lock:
                        self.live_hosts.append({
                            "ip": ip,
                            "hostname": hostname,
                            "open_port": port
                        })
                    return  # found alive, no need to probe more ports
            except Exception:
                pass

    def discover(self) -> dict:
        start = datetime.now()
        self.live_hosts = []

        try:
            network = ipaddress.IPv4Network(self.subnet, strict=False)
        except ValueError:
            print(f"  {Colors.RED}[!] Invalid subnet: {self.subnet}. Use CIDR notation e.g. 192.168.1.0/24{Colors.RESET}")
            return {}

        hosts = list(network.hosts())
        total = len(hosts)
        print(f"\n  {Colors.CYAN}[*] Sweeping {total} hosts on {self.subnet}...{Colors.RESET}\n")

        batches = [hosts[i:i + self.thread_count] for i in range(0, len(hosts), self.thread_count)]
        scanned = 0

        for batch in batches:
            threads = []
            for ip in batch:
                t = threading.Thread(target=self._probe_host, args=(str(ip),), daemon=True)
                threads.append(t)
                t.start()
            for t in threads:
                t.join()
            scanned += len(batch)
            pct = int((scanned / total) * 30)
            bar = "█" * pct + "░" * (30 - pct)
            print(f"  \r  [{Colors.CYAN}{bar}{Colors.RESET}] {scanned}/{total}", end="", flush=True)

        duration = (datetime.now() - start).total_seconds()
        self.live_hosts.sort(key=lambda x: list(map(int, x["ip"].split("."))))

        print(f"\n\n  {Colors.GREEN}[✓] Discovery complete in {duration:.2f}s{Colors.RESET}")

        return {
            "subnet": self.subnet,
            "total_scanned": total,
            "live_hosts": self.live_hosts,
            "duration": round(duration, 2),
            "timestamp": datetime.now().isoformat()
        }

    def display_results(self, results: dict):
        if not results:
            return

        live = results.get("live_hosts", [])
        if not live:
            print(f"  {Colors.YELLOW}[~] No live hosts found on {results['subnet']}.{Colors.RESET}")
            return

        print(f"  {Colors.BOLD}{Colors.WHITE}{'IP ADDRESS':<20}{'HOSTNAME':<35}{'PORT RESPONDED'}{Colors.RESET}")
        print(f"  {Colors.DIM}{'─'*65}{Colors.RESET}")

        for host in live:
            ip_str   = f"{Colors.GREEN}{host['ip']:<20}{Colors.RESET}"
            host_str = f"{Colors.WHITE}{(host['hostname'] or 'N/A'):<35}{Colors.RESET}"
            port_str = f"{Colors.CYAN}{host['open_port']}{Colors.RESET}"
            print(f"  {ip_str}{host_str}{port_str}")

        print(f"\n  {Colors.DIM}{'─'*65}{Colors.RESET}")
        print(f"  {Colors.GREEN}[✓] {len(live)} live host(s) found out of {results['total_scanned']} scanned.{Colors.RESET}")
