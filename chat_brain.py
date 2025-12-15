import time
import difflib

# --- THE KNOWLEDGE BASE (Updated for Websites) ---
KNOWLEDGE_BASE = {
    "scan network": 
        "### 🛡️ RECOMMENDED ACTION: NETWORK RECON\n"
        "**Tool:** Nmap (Network Mapper)\n"
        "**Command:**\n```bash\nnmap -sS -T4 <target_ip>\n```\n"
        "**Details:** Performs a Stealth SYN scan to identify open ports without completing the TCP handshake.",
    
    "scan website": 
        "### 🌐 RECOMMENDED ACTION: WEB APP SCAN\n"
        "**Tool:** Nikto or OWASP ZAP\n"
        "**Command:**\n```bash\nnikto -h <target_url>\n```\n"
        "**Details:** Scans for outdated server software, dangerous files, and cookie misconfigurations.",

    "hack wifi": 
        "### 📶 AUDIT PROTOCOL: WIRELESS\n"
        "**Tool:** Aircrack-ng Suite\n"
        "**Command:**\n```bash\nairodump-ng wlan0mon\n```\n"
        "**Warning:** capturing WPA handshakes requires the adapter to be in Monitor Mode.",
    
    "sql injection": 
        "### 💉 VULNERABILITY CHECK: SQLi\n"
        "**Tool:** SQLMap\n"
        "**Command:**\n```bash\nsqlmap -u <url> --dbs\n```\n"
        "**Details:** Automates the detection of SQL injection flaws in database-driven applications.",
    
    "linux processes": 
        "### 🐧 LINUX COMMAND ASSISTANT\n"
        "**Command:** `ps aux | grep <name>`\n"
        "**Alternative:** Use `top` or `htop` for real-time monitoring of system resources.",
        
    "generate report":
        "### 📄 REPORTING MODULE\n"
        "To generate a forensic PDF:\n1. Navigate to 'Network Scanner' or 'Web Auditor'.\n2. Run a diagnostic scan.\n3. Click **'EXPORT FORENSIC PDF'**.",
        
    "who are you":
        "### 🤖 SYSTEM IDENTITY\n"
        "I am **A.V.R.I.** (Automated Vulnerability Recognition Intelligence).\n"
        "I was developed by the Cyber Expert Systems Team to assist with security operations.",
}

def get_security_advice(prompt):
    """
    Returns the best matching expert advice without showing internal math.
    """
    time.sleep(0.4) # Natural delay
    
    # 1. CLEAN INPUT
    # Remove common filler words to improve matching accuracy
    clean_prompt = prompt.lower().replace("help me", "").replace("how do i", "").replace("please", "").strip()
    
    # 2. FIND MATCH
    known_questions = list(KNOWLEDGE_BASE.keys())
    matches = difflib.get_close_matches(clean_prompt, known_questions, n=1, cutoff=0.3)
    
    if matches:
        # Return ONLY the clean, formatted advice
        return KNOWLEDGE_BASE[matches[0]]
    
    # 3. FALLBACK
    else:
        return (
            "### ⚠️ UNRECOGNIZED QUERY\n"
            "I could not correlate your request with the security database.\n\n"
            "**Try these keywords:**\n"
            "* 'Scan Network'\n"
            "* 'Scan Website'\n"
            "* 'SQL Injection'\n"
            "* 'Linux Processes'"
        )