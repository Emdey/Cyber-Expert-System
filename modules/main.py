import nmap_scanner
import vuln_rules
import json

def main():
    print("=" * 60)
    print("Simple Python Vulnerability Scanner")
    print("=" * 60)

    # 1. Get Target
    target = input("Enter target IP or Domain (e.g., 192.168.1.1 or scanme.nmap.org): ").strip()
    if not target:
        print("[-] No target provided. Exiting.")
        return

    # 2. Initialize Modules
    try:
        scanner = nmap_scanner.NmapScanner()
        analyzer = vuln_rules.VulnerabilityAnalyzer()
    except Exception as e:
        print(f"[-] Error initializing modules: {e}")
        return

    # 3. Run the Scan
    print(f"\n[+] Scanning target: {target}...")
    print("[i] This may take a moment depending on network speed.")
    
    scan_results = scanner.scan_target(target)

    if not scan_results:
        print("[-] Scan failed or returned no results.")
        return

    # Optional: Print raw open ports found for confirmation
    try:
        host_info = list(scan_results.values())[0] # grab first host
        open_ports = host_info.get('ports', {}).keys()
        print(f"[+] Open ports found: {list(open_ports)}")
    except (IndexError, AttributeError):
        print("[-] Could not parse open ports.")

    # 4. Analyze Results
    print("\n[+] Analyzing results against vulnerability rules...")
    vulnerabilities = analyzer.analyze(scan_results)

    # 5. Generate Report
    print("\n" + "=" * 60)
    print(f"VULNERABILITY REPORT FOR: {target}")
    print("=" * 60)

    if not vulnerabilities:
        print("[+] No high-confidence vulnerabilities found based on current rules.")
    else:
        for vuln in vulnerabilities:
            print(f"SERVICE : {vuln['service']} (Port {vuln['port']})")
            print(f"ISSUE   : {vuln['issue']}")
            print(f"SEVERITY: {vuln['severity']}")
            print("-" * 60)

if __name__ == "__main__":
    main()