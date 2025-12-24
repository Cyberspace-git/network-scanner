"""
Configuration for common Nmap NSE scripts and scan presets
"""

# Common NSE script categories and individual scripts
NSE_SCRIPTS = {
    'default': 'default',
    'vuln': 'vuln',
    'exploit': 'exploit',
    'malware': 'malware',
    'discovery': 'discovery',
    'auth': 'auth',
    'brute': 'brute',
    'dos': 'dos',
    'fuzzer': 'fuzzer',
    'intrusive': 'intrusive',
    'safe': 'safe',
    'version': 'version',
    'broadcast': 'broadcast',
    'external': 'external',
    
    # Individual useful scripts
    'http-enum': 'http-enum',
    'http-title': 'http-title',
    'http-methods': 'http-methods',
    'ssl-heartbleed': 'ssl-heartbleed',
    'ssl-cert': 'ssl-cert',
    'ssh-hostkey': 'ssh-hostkey',
    'smb-os-discovery': 'smb-os-discovery',
    'smb-enum-shares': 'smb-enum-shares',
    'ftp-anon': 'ftp-anon',
    'dns-brute': 'dns-brute',
    'snmp-info': 'snmp-info',
    'vulners': 'vulners',
    'cve': 'vulners',
    'backdoor': 'backdoor',
    'dns-zone-transfer': 'dns-zone-transfer',
    'mysql-enum': 'mysql-enum',
    'postgres-brute': 'postgres-brute',
    'rdp-enum-encryption': 'rdp-enum-encryption',
}

# Preset script combinations
SCRIPT_PRESETS = {
    'basic': ['default'],
    'web': ['http-enum', 'http-title', 'http-methods', 'ssl-cert'],
    'security': ['vuln', 'exploit', 'malware'],
    'smb': ['smb-os-discovery', 'smb-enum-shares', 'smb-vuln-ms17-010'],
    'ssh': ['ssh-hostkey', 'ssh-auth-methods'],
    'database': ['mysql-enum', 'postgres-brute'],
    'full_security': ['vuln', 'exploit', 'malware', 'backdoor'],
    'comprehensive': ['default', 'discovery', 'version', 'auth'],
}

# Common scan type presets with descriptions
SCAN_PRESETS = {
    'quick': {
        'description': 'Fast scan of top 100 ports',
        'type': 'quick',
        'timing': 'T4',
        'ports': None
    },
    'stealth': {
        'description': 'Stealth SYN scan with fragmentation',
        'type': 'stealth',
        'timing': 'T2',
        'ports': None
    },
    'aggressive': {
        'description': 'Aggressive scan with OS detection, version detection, script scanning',
        'type': 'aggressive',
        'timing': 'T4',
        'scripts': ['default', 'discovery'],
        'ports': None
    },
    'full': {
        'description': 'Full port scan (all 65535 ports)',
        'type': 'full',
        'timing': 'T4',
        'ports': '-',
    },
    'udp': {
        'description': 'UDP port scan',
        'type': 'udp',
        'timing': 'T3',
        'ports': '1-1000'
    },
    'version': {
        'description': 'Version detection scan',
        'type': 'version',
        'timing': 'T4',
        'scripts': ['version'],
        'ports': None
    },
    'os_detect': {
        'description': 'OS detection scan',
        'type': 'os',
        'timing': 'T4',
        'ports': None
    },
    'vulnerability': {
        'description': 'Vulnerability scan using NSE scripts',
        'type': 'version',
        'timing': 'T4',
        'scripts': ['vuln', 'exploit'],
        'ports': None
    },
    'web_scan': {
        'description': 'Web service scan',
        'type': 'version',
        'timing': 'T4',
        'scripts': ['http-enum', 'http-title', 'http-methods', 'ssl-cert'],
        'ports': '80,443,8000,8080,8443'
    },
}

def get_scripts(script_names: list) -> str:
    """
    Convert script names to nmap script argument
    
    Args:
        script_names: List of script names or preset names
    
    Returns:
        Comma-separated script string for nmap
    """
    scripts = []
    for name in script_names:
        name = name.lower()
        if name in SCRIPT_PRESETS:
            scripts.extend(SCRIPT_PRESETS[name])
        elif name in NSE_SCRIPTS:
            scripts.append(NSE_SCRIPTS[name])
        else:
            scripts.append(name)  # Assume it's a valid script name
    
    return ','.join(scripts)

