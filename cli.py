"""
Command-line interface for the Network Scanner
"""

import argparse
import sys
from pathlib import Path

try:
    from .scanner import NmapScanner
    from .scripts_config import SCRIPT_PRESETS, SCAN_PRESETS, get_scripts
except ImportError:
    # Allow running as standalone script
    from scanner import NmapScanner
    from scripts_config import SCRIPT_PRESETS, SCAN_PRESETS, get_scripts


def print_banner():
    """Print tool banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════════╗
║                   NETWORK SCANNER TOOL                            ║
║              Advanced Nmap Wrapper with NSE Support               ║
╚═══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def list_presets():
    """List available scan and script presets"""
    print("\n=== SCAN PRESETS ===")
    for name, preset in SCAN_PRESETS.items():
        print(f"  {name:15} - {preset['description']}")
    
    print("\n=== SCRIPT PRESETS ===")
    for name, scripts in SCRIPT_PRESETS.items():
        print(f"  {name:15} - {', '.join(scripts)}")


def main():
    parser = argparse.ArgumentParser(
        description='Network Scanner Tool - Advanced Nmap wrapper with NSE script support',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Quick scan
  python cli.py 192.168.1.1 --preset quick
  
  # Stealth scan
  python cli.py 192.168.1.0/24 --preset stealth
  
  # Aggressive scan with scripts
  python cli.py 192.168.1.1 --preset aggressive
  
  # Custom scan with specific ports and scripts
  python cli.py 192.168.1.1 -p 80,443,8080 --scripts http-enum,ssl-cert
  
  # Vulnerability scan
  python cli.py 192.168.1.1 --preset vulnerability --output-dir ./scans
  
  # Full port scan with web scripts
  python cli.py 192.168.1.1 --preset full --scripts web
  
  # UDP scan
  python cli.py 192.168.1.1 --preset udp
  
  # OS detection
  python cli.py 192.168.1.1 --preset os_detect
        """
    )
    
    parser.add_argument('target', help='Target host, IP address, or network range (CIDR)')
    parser.add_argument('-p', '--ports', help='Port range or specific ports (e.g., 80,443 or 1-1000)')
    parser.add_argument('-s', '--preset', choices=list(SCAN_PRESETS.keys()),
                       help='Use a predefined scan preset')
    parser.add_argument('--scripts', nargs='+', help='NSE scripts to run (can use script presets like "web", "security")')
    parser.add_argument('--script-category', help='Run all scripts in a category (e.g., vuln, discovery, auth)')
    parser.add_argument('-T', '--timing', choices=['T0', 'T1', 'T2', 'T3', 'T4', 'T5'],
                       default='T3', help='Timing template (T0=paranoid, T5=insane)')
    parser.add_argument('-o', '--output-dir', help='Directory to save scan results')
    parser.add_argument('--output-format', choices=['normal', 'xml', 'json', 'all'],
                       default='normal', help='Output format')
    parser.add_argument('--flags', nargs='+', help='Additional nmap flags (e.g., -Pn, -sV)')
    parser.add_argument('--list-presets', action='store_true', help='List all available presets and exit')
    parser.add_argument('--detailed', action='store_true', help='Show detailed parsed results')
    parser.add_argument('--quiet', action='store_true', help='Suppress verbose output')
    
    args = parser.parse_args()
    
    # Print banner
    if not args.quiet:
        print_banner()
    
    # List presets if requested
    if args.list_presets:
        list_presets()
        sys.exit(0)
    
    # Initialize scanner
    try:
        scanner = NmapScanner(args.target, args.output_dir)
    except RuntimeError as e:
        print(f"[!] Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Determine scan parameters
    scan_type = "default"
    ports = args.ports
    scripts = None
    flags = args.flags or []
    timing = args.timing
    
    # Apply preset if specified
    if args.preset:
        preset = SCAN_PRESETS[args.preset]
        scan_type = preset['type']
        if not ports and preset.get('ports'):
            ports = preset['ports']
        if not args.timing and preset.get('timing'):
            timing = preset['timing']
        if preset.get('scripts') and not args.scripts and not args.script_category:
            scripts = preset['scripts']
    
    # Handle scripts
    if args.scripts:
        scripts = get_scripts(args.scripts)
    elif args.script_category:
        scripts = args.script_category
    
    # Convert scripts list to string if needed
    if isinstance(scripts, list):
        scripts = get_scripts(scripts)
    
    # Display scan configuration
    if not args.quiet:
        print(f"[*] Target: {args.target}")
        print(f"[*] Scan Type: {scan_type}")
        if ports:
            print(f"[*] Ports: {ports}")
        if scripts:
            print(f"[*] Scripts: {scripts}")
        print(f"[*] Timing: {timing}")
        if args.output_dir:
            print(f"[*] Output Directory: {args.output_dir}")
        print()
    
    # Execute scan
    try:
        result = scanner.scan(
            scan_type=scan_type,
            ports=ports,
            flags=flags,
            scripts=scripts,
            timing=timing,
            output_format=args.output_format,
            verbose=not args.quiet
        )
        
        # Display results
        if not args.quiet:
            scanner.display_results(result, detailed=args.detailed)
        
        # Exit with appropriate code
        sys.exit(0 if result['success'] else 1)
        
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"[!] Error during scan: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

