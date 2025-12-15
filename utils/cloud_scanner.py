import json

def audit_cloud_config(file_bytes):
    report = []
    try:
        data = json.loads(file_bytes)
        text = json.dumps(data)
        
        if '"Action": "*"' in text:
            report.append("CRITICAL: Admin Privileges Found (Action: *)")
        if '"Principal": "*"' in text:
            report.append("HIGH: Public Bucket Access Found")
            
        if not report: report.append("✅ Configuration looks safe.")
        return report
    except:
        return ["❌ Invalid JSON file."]