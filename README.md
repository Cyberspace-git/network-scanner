# Network Scanner Tool

A comprehensive Python-based network scanning tool that provides an advanced wrapper around Nmap with support for NSE (Nmap Scripting Engine) scripts and various scan types.

## Features

- **Multiple Scan Types**: Quick, stealth, aggressive, full port, UDP, OS detection, and more
- **NSE Script Support**: Run individual scripts or script categories (vuln, exploit, discovery, etc.)
- **Preset Configurations**: Pre-configured scan presets for common use cases
- **Flexible Output**: Support for normal, XML, JSON, and combined output formats
- **Structured Results**: Parse and display scan results in a human-readable format
- **CLI Interface**: Easy-to-use command-line interface with comprehensive options

## Prerequisites

### Install Nmap

**Windows:**
1. Download the installer from [https://nmap.org/download.html](https://nmap.org/download.html)
2. Run the installer and follow the instructions
3. Ensure nmap is added to your PATH

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install nmap
```

**Linux (RHEL/CentOS):**
```bash
sudo yum install nmap
```

**macOS:**
```bash
brew install nmap
```

### Python Requirements

- Python 3.6 or higher
- No additional Python packages required (uses standard library only)

## Installation

1. Clone or download this repository
2. Ensure nmap is installed on your system
3. No Python package installation required (uses standard library)

## Usage

### Basic Usage

```bash
# Quick scan of a single host
python cli.py 192.168.1.1 --preset quick

# Scan a network range
python cli.py 192.168.1.0/24 --preset quick

# Stealth scan
python cli.py 192.168.1.1 --preset stealth
```

### Scan Presets

```bash
# Quick scan (top 100 ports)
python cli.py 192.168.1.1 --preset quick

# Stealth SYN scan
python cli.py 192.168.1.1 --preset stealth

# Aggressive scan with OS detection and scripts
python cli.py 192.168.1.1 --preset aggressive

# Full port scan (all 65535 ports)
python cli.py 192.168.1.1 --preset full

# UDP scan
python cli.py 192.168.1.1 --preset udp

# Version detection
python cli.py 192.168.1.1 --preset version

# OS detection
python cli.py 192.168.1.1 --preset os_detect

# Vulnerability scan
python cli.py 192.168.1.1 --preset vulnerability

# Web service scan
python cli.py 192.168.1.1 --preset web_scan
```

### Custom Ports and Scripts

```bash
# Scan specific ports
python cli.py 192.168.1.1 -p 80,443,8080,8443

# Scan port range
python cli.py 192.168.1.1 -p 1-1000

# Run specific NSE scripts
python cli.py 192.168.1.1 --scripts http-enum ssl-cert

# Run script presets
python cli.py 192.168.1.1 --scripts web security

# Run script category
python cli.py 192.168.1.1 --script-category vuln
```

### Output Options

```bash
# Save results to directory
python cli.py 192.168.1.1 --output-dir ./scans

# Save in multiple formats
python cli.py 192.168.1.1 --output-format all --output-dir ./scans

# Show detailed parsed results
python cli.py 192.168.1.1 --detailed
```

### Advanced Options

```bash
# Custom timing template (T0=paranoid, T5=insane)
python cli.py 192.168.1.1 -T T4

# Add custom nmap flags
python cli.py 192.168.1.1 --flags -Pn -sV

# List all available presets
python cli.py --list-presets

# Quiet mode (suppress verbose output)
python cli.py 192.168.1.1 --preset quick --quiet
```

## Programmatic Usage

You can also use the scanner programmatically:

```python
from network_scanner import NmapScanner

# Initialize scanner
scanner = NmapScanner('192.168.1.1', output_dir='./scans')

# Perform a quick scan
result = scanner.scan(
    scan_type='quick',
    ports='80,443',
    scripts='http-enum,ssl-cert',
    timing='T4'
)

# Display results
scanner.display_results(result, detailed=True)

# Check if scan was successful
if result['success']:
    print("Scan completed successfully")
    print(result['stdout'])
else:
    print(f"Scan failed: {result.get('error', 'Unknown error')}")
```

## Available Script Presets

- `basic`: Default scripts
- `web`: HTTP enumeration, SSL certificate checking
- `security`: Vulnerability, exploit, and malware detection
- `smb`: SMB enumeration and vulnerability checks
- `ssh`: SSH host key and authentication method detection
- `database`: MySQL and PostgreSQL enumeration
- `full_security`: Comprehensive security scanning
- `comprehensive`: Default + discovery + version + auth scripts

## Scan Presets

| Preset | Description |
|--------|-------------|
| `quick` | Fast scan of top 100 ports |
| `stealth` | Stealth SYN scan with fragmentation |
| `aggressive` | OS detection, version detection, script scanning |
| `full` | Full port scan (all 65535 ports) |
| `udp` | UDP port scan |
| `version` | Version detection scan |
| `os_detect` | OS detection scan |
| `vulnerability` | Vulnerability scan using NSE scripts |
| `web_scan` | Web service scan on common HTTP/HTTPS ports |

## Output Files

When using `--output-dir`, the tool generates:

- `*_scan.txt`: Normal nmap output
- `*_scan.xml`: XML format for parsing
- `*_scan.json`: JSON format (if supported)

## Examples

### Example 1: Quick Security Assessment
```bash
python cli.py 192.168.1.1 --preset aggressive --scripts security --output-dir ./results
```

### Example 2: Web Application Scan
```bash
python cli.py example.com -p 80,443,8080,8443 --scripts web --output-format all --output-dir ./web_scans
```

### Example 3: Network Discovery
```bash
python cli.py 192.168.1.0/24 --preset quick --scripts discovery
```

### Example 4: Comprehensive Vulnerability Scan
```bash
python cli.py 192.168.1.1 --preset full --script-category vuln --output-dir ./vuln_scans --detailed
```

## Command-Line Arguments

```
positional arguments:
  target                Target host, IP address, or network range (CIDR)

optional arguments:
  -h, --help            Show help message
  -p PORTS, --ports PORTS
                        Port range or specific ports
  -s PRESET, --preset PRESET
                        Use a predefined scan preset
  --scripts SCRIPTS [SCRIPTS ...]
                        NSE scripts to run
  --script-category CATEGORY
                        Run all scripts in a category
  -T {T0,T1,T2,T3,T4,T5}, --timing {T0,T1,T2,T3,T4,T5}
                        Timing template
  -o OUTPUT_DIR, --output-dir OUTPUT_DIR
                        Directory to save scan results
  --output-format {normal,xml,json,all}
                        Output format
  --flags FLAGS [FLAGS ...]
                        Additional nmap flags
  --list-presets        List all available presets
  --detailed            Show detailed parsed results
  --quiet               Suppress verbose output
```

## Security and Legal Notice

⚠️ **WARNING**: This tool should only be used on networks and systems that you own or have explicit permission to scan. Unauthorized network scanning is illegal in many jurisdictions and can result in criminal charges.

- Always obtain proper authorization before scanning
- Be aware of local laws and regulations
- Use responsibly and ethically
- Consider the impact on network performance
- Some scans may be detected by intrusion detection systems

## Troubleshooting

### "nmap is not installed" error
- Ensure nmap is installed on your system
- Verify nmap is in your PATH by running `nmap --version` in terminal

### Permission errors (Linux/macOS)
- Some scan types require root privileges
- Use `sudo` when necessary (e.g., `sudo python cli.py ...`)

### Scan timeouts
- Adjust timing template (use `-T T4` or `-T T5` for faster scans)
- Reduce port ranges or use `--preset quick`
- Check network connectivity

## License

This tool is provided as-is for educational and authorized security testing purposes.

## Contributing

Contributions, issues, and feature requests are welcome!

## Version

Current version: 1.0.0

