#!/usr/bin/env python3
"""
NetWatch - Network Security Toolkit
Author: Abhy Singh
GitHub: github.com/abhysingh/netwatch
Description: A multi-feature network security toolkit for scanning, analysis,
             and incident reporting. Built as part of a Cybersecurity degree at AUT.
"""

import sys
import os
from modules.banner import print_banner
from modules.scanner import PortScanner
from modules.host_discovery import HostDiscovery
from modules.report import ReportGenerator
from modules.utils import print_menu, get_input, Colors


def main():
    print_banner()

    while True:
        print_menu()
        choice = get_input("\n[NetWatch] Select option: ").strip()

        if choice == "1":
            target = get_input("  Enter target IP or hostname: ").strip()
            port_range = get_input("  Port range (e.g. 1-1024) [default: 1-1024]: ").strip() or "1-1024"
            scanner = PortScanner(target, port_range)
            results = scanner.scan()
            scanner.display_results(results)
            save = get_input("\n  Save report? (y/n): ").strip().lower()
            if save == "y":
                reporter = ReportGenerator(target, "port_scan", results)
                reporter.save()

        elif choice == "2":
            subnet = get_input("  Enter subnet (e.g. 192.168.1.0/24): ").strip()
            discovery = HostDiscovery(subnet)
            hosts = discovery.discover()
            discovery.display_results(hosts)
            save = get_input("\n  Save report? (y/n): ").strip().lower()
            if save == "y":
                reporter = ReportGenerator(subnet, "host_discovery", hosts)
                reporter.save()

        elif choice == "3":
            target = get_input("  Enter target IP or hostname: ").strip()
            scanner = PortScanner(target, "1-65535")
            print(f"\n  {Colors.YELLOW}[!] Full scan may take a while...{Colors.RESET}")
            results = scanner.scan()
            scanner.display_results(results)
            # auto-save full scans
            reporter = ReportGenerator(target, "full_scan", results)
            path = reporter.save()
            print(f"  {Colors.GREEN}[✓] Report auto-saved to: {path}{Colors.RESET}")

        elif choice == "4":
            print(f"\n  {Colors.CYAN}Listing saved reports in ./reports/{Colors.RESET}")
            report_dir = os.path.join(os.path.dirname(__file__), "reports")
            if not os.path.exists(report_dir) or not os.listdir(report_dir):
                print(f"  {Colors.YELLOW}No reports found.{Colors.RESET}")
            else:
                for i, f in enumerate(sorted(os.listdir(report_dir)), 1):
                    print(f"  [{i}] {f}")

        elif choice == "5":
            print(f"\n  {Colors.GREEN}[NetWatch] Thanks for using NetWatch. Stay secure, Abhy!{Colors.RESET}\n")
            sys.exit(0)

        else:
            print(f"  {Colors.RED}[!] Invalid option. Please choose 1-5.{Colors.RESET}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {Colors.YELLOW}[!] Interrupted. Exiting NetWatch.{Colors.RESET}\n")
        sys.exit(0)
