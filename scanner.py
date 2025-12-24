"""
Network Scanner using Nmap
Provides comprehensive network scanning capabilities with nmap flags and scripts
"""

import subprocess
import json
import xml.etree.ElementTree as ET
from typing import List, Dict, Optional, Union
import sys
from pathlib import Path


class NmapScanner:
    """Main scanner class for executing nmap scans with various options"""
    
    def __init__(self, target: str, output_dir: Optional[str] = None):
        """
        Initialize the scanner
        
        Args:
            target: Target host or network range
            output_dir: Optional directory for saving scan results
        """
        self.target = target
        self.output_dir = Path(output_dir) if output_dir else None
        if self.output_dir:
            self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Verify nmap is available
        self._verify_nmap()
    
    def _verify_nmap(self):
        """Verify that nmap is installed and accessible"""
        try:
            result = subprocess.run(
                ['nmap', '--version'],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode != 0:
                raise RuntimeError("nmap is not available or not working correctly")
        except FileNotFoundError:
            raise RuntimeError(
                "nmap is not installed. Please install nmap first.\n"
                "Windows: Download from https://nmap.org/download.html\n"
                "Linux: sudo apt-get install nmap (Ubuntu/Debian) or sudo yum install nmap (RHEL/CentOS)\n"
                "macOS: brew install nmap"
            )
    
    def _build_command(self, 
                      scan_type: str = "default",
                      ports: Optional[Union[str, List[int]]] = None,
                      flags: Optional[List[str]] = None,
                      scripts: Optional[List[str]] = None,
                      timing: str = "T3",
                      output_format: str = "all",
                      custom_flags: Optional[List[str]] = None) -> List[str]:
        """
        Build nmap command with specified options
        
        Args:
            scan_type: Type of scan (default, stealth, aggressive, etc.)
            ports: Port range or list of ports to scan
            flags: Additional nmap flags
            scripts: NSE scripts to run
            timing: Timing template (T0-T5)
            output_format: Output format (xml, json, normal, all)
            custom_flags: Custom nmap flags
        
        Returns:
            List of command arguments
        """
        cmd = ['nmap']
        
        # Scan type presets
        scan_presets = {
            "default": [],
            "stealth": ['-sS', '-f'],  # SYN scan with fragmentation
            "aggressive": ['-A'],  # Aggressive scan (OS detection, version detection, etc.)
            "quick": ['-F'],  # Fast scan (top 100 ports)
            "full": ['-p-'],  # Full port scan
            "udp": ['-sU'],  # UDP scan
            "syn": ['-sS'],  # SYN scan
            "connect": ['-sT'],  # TCP connect scan
            "null": ['-sN'],  # Null scan
            "fin": ['-sF'],  # FIN scan
            "xmas": ['-sX'],  # Xmas scan
            "version": ['-sV'],  # Version detection
            "os": ['-O'],  # OS detection
            "ping": ['-sn'],  # Ping scan only
        }
        
        if scan_type in scan_presets:
            cmd.extend(scan_presets[scan_type])
        elif scan_type != "default":
            # Allow custom scan type as flags
            cmd.extend(scan_type.split())
        
        # Port specification
        if ports:
            if isinstance(ports, list):
                ports = ','.join(map(str, ports))
            cmd.extend(['-p', str(ports)])
        
        # Timing template
        if timing and timing.upper() in ['T0', 'T1', 'T2', 'T3', 'T4', 'T5']:
            cmd.append(f'-{timing.upper()}')
        
        # NSE scripts
        if scripts:
            if isinstance(scripts, list):
                script_arg = ','.join(scripts)
            else:
                script_arg = scripts
            cmd.extend(['--script', script_arg])
        
        # Additional flags
        if flags:
            cmd.extend(flags)
        
        # Custom flags
        if custom_flags:
            cmd.extend(custom_flags)
        
        # Output formats
        output_file = None
        if self.output_dir:
            base_name = self.target.replace('/', '_').replace('\\', '_')
            if output_format == "xml" or output_format == "all":
                output_file = self.output_dir / f"{base_name}_scan.xml"
                cmd.extend(['-oX', str(output_file)])
            if output_format == "json" or output_format == "all":
                json_file = self.output_dir / f"{base_name}_scan.json"
                cmd.extend(['-oJ', str(json_file)])
            if output_format == "normal" or output_format == "all":
                normal_file = self.output_dir / f"{base_name}_scan.txt"
                cmd.extend(['-oN', str(normal_file)])
        
        # Verbose output
        cmd.append('-v')
        
        # Target
        cmd.append(self.target)
        
        return cmd
    
    def scan(self,
             scan_type: str = "default",
             ports: Optional[Union[str, List[int]]] = None,
             flags: Optional[List[str]] = None,
             scripts: Optional[List[str]] = None,
             timing: str = "T3",
             output_format: str = "normal",
             custom_flags: Optional[List[str]] = None,
             verbose: bool = True) -> Dict:
        """
        Execute nmap scan
        
        Returns:
            Dictionary containing scan results and metadata
        """
        cmd = self._build_command(
            scan_type=scan_type,
            ports=ports,
            flags=flags,
            scripts=scripts,
            timing=timing,
            output_format=output_format,
            custom_flags=custom_flags
        )
        
        if verbose:
            print(f"[*] Executing: {' '.join(cmd)}")
            print(f"[*] Target: {self.target}")
            print()
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=3600  # 1 hour timeout
            )
            
            output = {
                'command': ' '.join(cmd),
                'target': self.target,
                'returncode': result.returncode,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'success': result.returncode == 0
            }
            
            # Try to parse XML output if available
            if self.output_dir:
                xml_file = self.output_dir / f"{self.target.replace('/', '_').replace('\\', '_')}_scan.xml"
                if xml_file.exists():
                    try:
                        output['parsed_xml'] = self._parse_xml_output(xml_file)
                    except Exception as e:
                        if verbose:
                            print(f"[!] Warning: Could not parse XML output: {e}")
            
            return output
            
        except subprocess.TimeoutExpired:
            return {
                'command': ' '.join(cmd),
                'target': self.target,
                'returncode': -1,
                'error': 'Scan timed out after 1 hour',
                'success': False
            }
        except Exception as e:
            return {
                'command': ' '.join(cmd),
                'target': self.target,
                'returncode': -1,
                'error': str(e),
                'success': False
            }
    
    def _parse_xml_output(self, xml_file: Path) -> Dict:
        """Parse nmap XML output into structured data"""
        tree = ET.parse(xml_file)
        root = tree.getroot()
        
        parsed = {
            'scan_info': {},
            'hosts': []
        }
        
        # Get scan info
        scaninfo = root.find('scaninfo')
        if scaninfo is not None:
            parsed['scan_info'] = {
                'type': scaninfo.get('type', ''),
                'protocol': scaninfo.get('protocol', ''),
                'num_services': scaninfo.get('numservices', '')
            }
        
        # Get hosts
        for host in root.findall('host'):
            host_data = {
                'status': {},
                'addresses': [],
                'ports': [],
                'os': {},
                'hostnames': []
            }
            
            # Status
            status = host.find('status')
            if status is not None:
                host_data['status'] = {
                    'state': status.get('state', ''),
                    'reason': status.get('reason', '')
                }
            
            # Addresses
            for address in host.findall('address'):
                host_data['addresses'].append({
                    'addr': address.get('addr', ''),
                    'addrtype': address.get('addrtype', '')
                })
            
            # Hostnames
            hostnames = host.find('hostnames')
            if hostnames is not None:
                for hostname in hostnames.findall('hostname'):
                    host_data['hostnames'].append({
                        'name': hostname.get('name', ''),
                        'type': hostname.get('type', '')
                    })
            
            # Ports
            ports = host.find('ports')
            if ports is not None:
                for port in ports.findall('port'):
                    port_data = {
                        'protocol': port.get('protocol', ''),
                        'portid': port.get('portid', ''),
                        'state': {},
                        'service': {}
                    }
                    
                    state = port.find('state')
                    if state is not None:
                        port_data['state'] = {
                            'state': state.get('state', ''),
                            'reason': state.get('reason', ''),
                            'reason_ttl': state.get('reason_ttl', '')
                        }
                    
                    service = port.find('service')
                    if service is not None:
                        port_data['service'] = {
                            'name': service.get('name', ''),
                            'product': service.get('product', ''),
                            'version': service.get('version', ''),
                            'extrainfo': service.get('extrainfo', '')
                        }
                    
                    # Scripts
                    scripts = port.findall('script')
                    if scripts:
                        port_data['scripts'] = []
                        for script in scripts:
                            port_data['scripts'].append({
                                'id': script.get('id', ''),
                                'output': script.get('output', '')
                            })
                    
                    host_data['ports'].append(port_data)
            
            # OS detection
            os_match = host.find('os')
            if os_match is not None:
                os_data = {}
                osmatch = os_match.find('osmatch')
                if osmatch is not None:
                    os_data['name'] = osmatch.get('name', '')
                    os_data['accuracy'] = osmatch.get('accuracy', '')
                host_data['os'] = os_data
            
            parsed['hosts'].append(host_data)
        
        return parsed
    
    def display_results(self, result: Dict, detailed: bool = False):
        """Display scan results in a formatted way"""
        if not result['success']:
            print("[!] Scan failed or encountered errors")
            if 'error' in result:
                print(f"    Error: {result['error']}")
            if result.get('stderr'):
                print(f"    Stderr: {result['stderr']}")
            return
        
        print("=" * 70)
        print(f"SCAN RESULTS FOR: {result['target']}")
        print("=" * 70)
        print()
        
        # Display stdout
        if result.get('stdout'):
            print(result['stdout'])
        
        # Display parsed XML if available
        if 'parsed_xml' in result and detailed:
            parsed = result['parsed_xml']
            
            if parsed.get('hosts'):
                print("\n" + "=" * 70)
                print("PARSED RESULTS")
                print("=" * 70)
                
                for i, host in enumerate(parsed['hosts'], 1):
                    print(f"\n[Host {i}]")
                    
                    # Addresses
                    for addr in host.get('addresses', []):
                        print(f"  Address: {addr.get('addr')} ({addr.get('addrtype')})")
                    
                    # Hostnames
                    if host.get('hostnames'):
                        hostnames = ', '.join([h.get('name') for h in host['hostnames']])
                        print(f"  Hostnames: {hostnames}")
                    
                    # Status
                    if host.get('status'):
                        status = host['status']
                        print(f"  Status: {status.get('state')} ({status.get('reason')})")
                    
                    # OS
                    if host.get('os') and host['os'].get('name'):
                        print(f"  OS: {host['os'].get('name')} (Accuracy: {host['os'].get('accuracy')}%)")
                    
                    # Ports
                    if host.get('ports'):
                        print(f"  Open Ports: {len(host['ports'])}")
                        for port in host['ports']:
                            state = port.get('state', {}).get('state', '')
                            if state in ['open', 'open|filtered']:
                                portid = port.get('portid', '')
                                protocol = port.get('protocol', '')
                                service = port.get('service', {})
                                service_name = service.get('name', 'unknown')
                                product = service.get('product', '')
                                version = service.get('version', '')
                                
                                print(f"    {portid}/{protocol} - {state} - {service_name}", end='')
                                if product:
                                    print(f" ({product}", end='')
                                    if version:
                                        print(f" {version}", end='')
                                    print(")", end='')
                                print()
                                
                                # Script output
                                if port.get('scripts'):
                                    for script in port['scripts']:
                                        print(f"      [{script['id']}] {script['output']}")

