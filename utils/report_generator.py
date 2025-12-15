from fpdf import FPDF
import datetime

class CyberReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        # Deep Navy Blue Color for Header
        self.set_text_color(5, 15, 33)
        self.cell(0, 10, 'A.V.R.I. // SECURITY INTELLIGENCE REPORT', 0, 1, 'C')
        self.line(10, 20, 200, 20) # Horizontal line
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'CONFIDENTIAL - Page {self.page_no()}', 0, 0, 'C')

def create_base_pdf(title, target):
    pdf = CyberReport()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Executive Summary Box
    pdf.set_fill_color(240, 240, 240)
    pdf.rect(10, 35, 190, 25, 'F')
    
    pdf.set_xy(12, 38)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, f"Module: {title}", ln=True)
    
    pdf.set_xy(12, 48)
    pdf.set_font("Arial", size=10)
    pdf.cell(0, 5, f"Target Identity: {target}", ln=True)
    pdf.cell(0, 5, f"Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
    pdf.ln(25)
    return pdf

# --- 1. WEB REPORT ---
def generate_web_report(url, scan_results):
    pdf = create_base_pdf("WEB APPLICATION SECURITY", url)
    
    # Vulnerabilities
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Vulnerability Assessment Findings", ln=True)
    pdf.set_font("Arial", size=10)
    
    if scan_results.get("vulnerabilities"):
        for vuln in scan_results["vulnerabilities"]:
            if "Missing" in vuln or "Risk" in vuln:
                pdf.set_text_color(179, 0, 0) # Red
                pdf.cell(0, 8, f"[CRITICAL] {vuln}", ln=True)
            else:
                pdf.set_text_color(0, 100, 0) # Green
                pdf.cell(0, 8, f"[PASS] {vuln}", ln=True)
    else:
        pdf.cell(0, 10, "No vulnerabilities detected.", ln=True)
    
    pdf.set_text_color(0, 0, 0)
    pdf.ln(5)

    # Headers
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Server Header Analysis", ln=True)
    pdf.set_font("Courier", size=8)
    
    headers = scan_results.get("headers_analyzed", {})
    for key, value in headers.items():
        clean_line = f"{key}: {value}"[:90]
        pdf.cell(0, 5, clean_line, ln=True)

    return pdf.output(dest='S').encode('latin-1')

# --- 2. NETWORK REPORT ---
def generate_network_report(target_ip, scan_data, vuln_warnings):
    pdf = create_base_pdf("NETWORK INFRASTRUCTURE SCAN", target_ip)

    # Expert Analysis
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Expert Rule Analysis", ln=True)
    pdf.set_font("Arial", size=10)
    
    if vuln_warnings:
        for warn in vuln_warnings:
            pdf.set_text_color(179, 0, 0)
            pdf.multi_cell(0, 8, f"ALERT: {warn}")
    else:
        pdf.set_text_color(0, 100, 0)
        pdf.cell(0, 10, "System appears secure based on active rules.", ln=True)
    
    pdf.set_text_color(0,0,0)
    pdf.ln(10)

    # Port Table
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Open Port Detected", ln=True)
    
    # Table Header
    pdf.set_fill_color(200, 200, 200)
    pdf.set_font("Arial", 'B', 10)
    pdf.cell(30, 8, "Port", 1, 0, 'C', 1)
    pdf.cell(40, 8, "State", 1, 0, 'C', 1)
    pdf.cell(80, 8, "Service", 1, 1, 'C', 1) # '1' at end means new line
    
    # Table Rows
    pdf.set_font("Arial", size=10)
    if not scan_data.empty:
        for index, row in scan_data.iterrows():
            pdf.cell(30, 8, str(row['Port']), 1, 0, 'C')
            pdf.cell(40, 8, str(row['Status']), 1, 0, 'C')
            pdf.cell(80, 8, str(row['Service']), 1, 1, 'C')
    else:
        pdf.cell(150, 8, "No open ports found or host is down.", 1, 1, 'C')

    return pdf.output(dest='S').encode('latin-1')

# --- 3. CLOUD REPORT ---
def generate_cloud_report(filename, audit_findings):
    pdf = create_base_pdf("CLOUD CONFIGURATION AUDIT", filename)
    
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "IAM Policy Audit Findings", ln=True)
    pdf.set_font("Arial", size=10)
    
    for line in audit_findings:
        if "CRITICAL" in line:
            pdf.set_text_color(179, 0, 0) # Red
            pdf.set_font("Arial", 'B', 10)
        elif "HIGH" in line:
            pdf.set_text_color(255, 140, 0) # Orange
            pdf.set_font("Arial", 'B', 10)
        elif "MEDIUM" in line:
            pdf.set_text_color(0, 0, 255) # Blue
            pdf.set_font("Arial", size=10)
        else:
            pdf.set_text_color(0, 100, 0) # Green
            pdf.set_font("Arial", size=10)
            
        pdf.multi_cell(0, 8, line)
        pdf.ln(2)

    return pdf.output(dest='S').encode('latin-1')