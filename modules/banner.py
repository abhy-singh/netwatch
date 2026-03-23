from .utils import Colors

BANNER = f"""
{Colors.CYAN}
 ███╗   ██╗███████╗████████╗██╗    ██╗ █████╗ ████████╗ ██████╗██╗  ██╗
 ████╗  ██║██╔════╝╚══██╔══╝██║    ██║██╔══██╗╚══██╔══╝██╔════╝██║  ██║
 ██╔██╗ ██║█████╗     ██║   ██║ █╗ ██║███████║   ██║   ██║     ███████║
 ██║╚██╗██║██╔══╝     ██║   ██║███╗██║██╔══██║   ██║   ██║     ██╔══██║
 ██║ ╚████║███████╗   ██║   ╚███╔███╔╝██║  ██║   ██║   ╚██████╗██║  ██║
 ╚═╝  ╚═══╝╚══════╝   ╚═╝    ╚══╝╚══╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝
{Colors.RESET}
{Colors.PURPLE} Network Security Toolkit v1.0  |  Author: Abhy Singh  |  AUT Cybersecurity{Colors.RESET}
{Colors.YELLOW} [!] For authorised and educational use only.{Colors.RESET}
{Colors.DIM} ─────────────────────────────────────────────────────────────────────────{Colors.RESET}
"""


def print_banner():
    print(BANNER)
