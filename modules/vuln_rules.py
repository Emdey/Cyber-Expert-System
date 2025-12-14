# FILE: modules/vuln_rules.py

def check_vulnerabilities(scan_data):
    """
    Analyzes the scan results and returns a list of warnings.
    """
    risks = []
    ports = scan_data.get("open_ports", [])
    
    for p in ports:
        port_num = p['port']
        
        if port_num == 21:
            risks.append("CRITICAL: Port 21 (FTP) is open. Unencrypted file transfer detected.")
        elif port_num == 22:
            risks.append("INFO: Port 22 (SSH) is open. Ensure root login is disabled.")
        elif port_num == 80:
            risks.append("WARNING: Port 80 (HTTP) is open. Traffic is not encrypted (use HTTPS).")
        elif port_num == 3306:
            risks.append("HIGH: Port 3306 (MySQL) exposed to public. Check firewall rules.")
        elif port_num == 23:
            risks.append("CRITICAL: Port 23 (Telnet) detected. OBSOLETE and DANGEROUS.")
            
    if not risks:
        risks.append("✅ System appears clean based on active scan.")
        
    return risks