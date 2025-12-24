"""
Example usage of the Network Scanner tool programmatically
"""

from scanner import NmapScanner
from scripts_config import get_scripts


def example_quick_scan():
    """Example: Quick scan of a host"""
    print("=" * 70)
    print("Example 1: Quick Scan")
    print("=" * 70)
    
    scanner = NmapScanner('127.0.0.1', output_dir='./example_scans')
    
    result = scanner.scan(
        scan_type='quick',
        timing='T4'
    )
    
    scanner.display_results(result, detailed=False)
    print()


def example_custom_ports_and_scripts():
    """Example: Custom ports with web scripts"""
    print("=" * 70)
    print("Example 2: Custom Ports with Web Scripts")
    print("=" * 70)
    
    scanner = NmapScanner('127.0.0.1', output_dir='./example_scans')
    
    result = scanner.scan(
        scan_type='version',
        ports='80,443,8080',
        scripts=get_scripts(['http-enum', 'http-title', 'ssl-cert']),
        timing='T4'
    )
    
    scanner.display_results(result, detailed=True)
    print()


def example_aggressive_scan():
    """Example: Aggressive scan with security scripts"""
    print("=" * 70)
    print("Example 3: Aggressive Security Scan")
    print("=" * 70)
    
    scanner = NmapScanner('127.0.0.1', output_dir='./example_scans')
    
    result = scanner.scan(
        scan_type='aggressive',
        scripts='vuln',
        timing='T4',
        output_format='all'
    )
    
    scanner.display_results(result, detailed=True)
    print()


def example_network_range():
    """Example: Scan a network range"""
    print("=" * 70)
    print("Example 4: Network Range Scan")
    print("=" * 70)
    
    # Note: This is just an example - use appropriate network range
    scanner = NmapScanner('192.168.1.0/24', output_dir='./example_scans')
    
    result = scanner.scan(
        scan_type='quick',
        timing='T4'
    )
    
    scanner.display_results(result, detailed=False)
    print()


if __name__ == '__main__':
    print("\nNetwork Scanner - Example Usage\n")
    print("NOTE: These examples use localhost (127.0.0.1) for demonstration.")
    print("Change the target to scan actual hosts.\n")
    
    try:
        # Run examples
        example_quick_scan()
        # Uncomment to run more examples:
        # example_custom_ports_and_scripts()
        # example_aggressive_scan()
        # example_network_range()
        
    except KeyboardInterrupt:
        print("\n[!] Examples interrupted by user")
    except Exception as e:
        print(f"\n[!] Error: {e}")
        print("Make sure nmap is installed and the target is accessible.")

