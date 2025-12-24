# Quick Start Guide

## Installation

1. **Install Nmap** (if not already installed):
   - Windows: Download from https://nmap.org/download.html
   - Linux: `sudo apt-get install nmap` (Ubuntu/Debian) or `sudo yum install nmap` (RHEL/CentOS)
   - macOS: `brew install nmap`

2. **Verify installation**:
   ```bash
   nmap --version
   ```

3. **No Python dependencies needed** - uses standard library only!

## Quick Examples

### Basic Scans

```bash
# Quick scan of a single host
python cli.py 192.168.1.1 --preset quick

# Scan a network range
python cli.py 192.168.1.0/24 --preset quick

# Stealth scan (SYN with fragmentation)
python cli.py 192.168.1.1 --preset stealth
```

### Common Use Cases

```bash
# Web server scan
python cli.py example.com -p 80,443,8080 --scripts web

# Full vulnerability scan
python cli.py 192.168.1.1 --preset vulnerability --output-dir ./results

# Quick network discovery
python cli.py 192.168.1.0/24 --preset quick --scripts discovery

# Aggressive scan with all details
python cli.py 192.168.1.1 --preset aggressive --detailed --output-format all

# Custom scan with specific scripts
python cli.py 192.168.1.1 -p 22,80,443 --scripts ssh-hostkey http-enum ssl-cert
```

## Common Scan Types

| Command | What it does |
|---------|--------------|
| `--preset quick` | Fast scan, top 100 ports |
| `--preset stealth` | Stealth SYN scan |
| `--preset aggressive` | OS detection + version + scripts |
| `--preset full` | All 65535 ports |
| `--preset vulnerability` | Security vulnerability scan |
| `--preset web_scan` | Web services on common ports |

## Script Presets

| Preset | Scripts included |
|--------|------------------|
| `--scripts web` | http-enum, http-title, http-methods, ssl-cert |
| `--scripts security` | vuln, exploit, malware detection |
| `--scripts smb` | SMB enumeration and vulnerabilities |
| `--scripts ssh` | SSH host key and auth methods |
| `--script-category vuln` | All vulnerability scripts |

## Output Options

```bash
# Save to directory (creates .txt, .xml, .json files)
python cli.py 192.168.1.1 --output-dir ./scans

# Show detailed parsed results
python cli.py 192.168.1.1 --detailed

# Multiple output formats
python cli.py 192.168.1.1 --output-format all --output-dir ./scans
```

## Timing Templates

- `-T T0`: Paranoid (slowest, very stealthy)
- `-T T1`: Sneaky
- `-T T2`: Polite
- `-T T3`: Normal (default)
- `-T T4`: Aggressive (faster)
- `-T T5`: Insane (fastest, may overwhelm networks)

## List Available Options

```bash
# See all presets
python cli.py --list-presets

# Get help
python cli.py --help
```

## Important Notes

⚠️ **Only scan systems you own or have permission to scan!**

- Unauthorized scanning is illegal
- Some scans may be detected by IDS/IPS
- Stealth scans require root/administrator privileges on Linux/Unix
- Full scans can take a long time and use significant bandwidth

## Troubleshooting

**"nmap is not installed"**
- Install nmap first (see Installation above)
- Verify with `nmap --version`

**Permission denied**
- On Linux/macOS, some scans need sudo: `sudo python cli.py ...`
- Try different scan types that don't require root

**Scan takes too long**
- Use `--preset quick` for faster scans
- Reduce port range: `-p 1-1000` instead of full scan
- Use faster timing: `-T T4` or `-T T5`

