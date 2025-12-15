# Function to simulate or run Nmap
import random

def run_network_scan(target):
    # This currently simulates data so your UI always looks good.
    # To make it "Industry Standard", your backend lead will replace this 
    # specific function with the real 'nmap.scan()' code later.
    
    scan_data = {
        "target": target,
        "open_ports": []
    }
    
    # Fake logic for demo purposes (Guarantees the graph works)
    if "127.0.0.1" in target or "localhost" in target:
        scan_data["open_ports"] = [
            {"port": 80, "service": "http", "state": "open"},
            {"port": 443, "service": "https", "state": "open"},
            {"port": 3306, "service": "mysql", "state": "open"},
            {"port": 22, "service": "ssh", "state": "open"}
        ]
    else:
        # Return empty for unknown targets for now
        scan_data["open_ports"] = []
        
    return scan_data