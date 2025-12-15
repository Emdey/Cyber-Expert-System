import requests
import urllib3

# Disable warnings for self-signed certificates (common in testing)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

REQUIRED_HEADERS = {
    "Strict-Transport-Security": "Protects against Man-in-the-Middle attacks.",
    "X-Frame-Options": "Prevents Clickjacking attacks.",
    "X-Content-Type-Options": "Prevents MIME-sniffing exploits.",
    "Content-Security-Policy": "Mitigates Cross-Site Scripting (XSS).",
    "X-XSS-Protection": "Legacy protection for XSS attacks."
}

def scan_website(url):
    """
    Analyzes the target URL for security headers and SSL status.
    """
    results = {
        "vulnerabilities": [],
        "headers_analyzed": [],
        "secure_count": 0,
        "missing_count": 0,
        "score": 100
    }
    
    # Clean up URL input
    if not url.startswith("http"):
        url = "https://" + url

    try:
        # 1. The Request
        response = requests.get(url, timeout=5, verify=False)
        headers = response.headers
        
        # 2. Analyze Headers
        for header, description in REQUIRED_HEADERS.items():
            # Case-insensitive check
            found = any(h.lower() == header.lower() for h in headers.keys())
            
            if found:
                results["secure_count"] += 1
                results["headers_analyzed"].append(header)
            else:
                results["missing_count"] += 1
                # Add penalty to score
                results["score"] -= 20
                # Add to vulnerability list
                results["vulnerabilities"].append(f"MISSING HEADER: {header} ({description})")

        # 3. SSL Check (Basic)
        if url.startswith("https"):
            pass # Good
        else:
            results["score"] -= 30
            results["vulnerabilities"].append("CRITICAL: NO SSL ENCRYPTION (HTTP ONLY)")

        # Cap score at 0
        if results["score"] < 0: results["score"] = 0
            
    except requests.exceptions.RequestException as e:
        return {"error": f"Connection Failed: {str(e)}"}

    return results