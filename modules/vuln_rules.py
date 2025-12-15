def check_vulnerabilities(scan_result):
    warnings = []
    ports = scan_result.get('open_ports', [])
    
    for p in ports:
        port = p['port']
        if port == 21: warnings.append("CRITICAL: FTP (Port 21) is unencrypted.")
        if port == 23: warnings.append("CRITICAL: Telnet (Port 23) is insecure.")
        if port == 80: warnings.append("WARNING: HTTP (Port 80) is cleartext. Use HTTPS.")
        if port == 3306: warnings.append("HIGH: MySQL (Port 3306) exposed to public.")
        
    if not warnings and ports:
        warnings.append("✅ Services appear secure.")
    return warnings