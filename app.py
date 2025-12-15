import streamlit as st
import pandas as pd
import time

# --- 1. SYSTEM IMPORTS ---
try:
    from utils import ui_engine          
    from utils import auth_manager       
    from utils import nmap_scanner       
    from utils import web_scanner        
    from utils import cloud_scanner      
    from utils import report_generator   
    from modules import vuln_rules       
    import chat_brain                    
except ImportError as e:
    st.error(f"⚠️ SYSTEM INTEGRITY ERROR: {e}")
    st.stop()

# --- 2. CONFIGURATION ---
st.set_page_config(page_title="A.V.R.I. Enterprise", page_icon="🛡️", layout="wide", initial_sidebar_state="expanded")
ui_engine.setup_ui()

# --- 3. STATE & AUTH ---
if 'logged_in' not in st.session_state: st.session_state['logged_in'] = False
if 'username' not in st.session_state: st.session_state['username'] = ''

def login_page():
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        ui_engine.render_custom_card("SYSTEM ACCESS", "LOCKED")
        tab1, tab2 = st.tabs(["🔐 LOGIN", "📝 REGISTER"])
        with tab1:
            u = st.text_input("Operator ID", key="l_u")
            p = st.text_input("Access Key", type="password", key="l_p")
            if st.button("AUTHENTICATE", use_container_width=True):
                if auth_manager.verify_login(u, p):
                    st.session_state['logged_in'] = True
                    st.session_state['username'] = u
                    st.rerun()
                else: st.error("ACCESS DENIED")
        with tab2:
            nu = st.text_input("New Operator ID", key="n_u")
            np = st.text_input("New Access Key", type="password", key="n_p")
            if st.button("CREATE ACCOUNT", use_container_width=True):
                success, msg = auth_manager.create_user(nu, np)
                if success: st.success(msg)
                else: st.error(msg)

# --- 4. MAIN APP ---
def main_app():
    # SIDEBAR
    with st.sidebar:
        st.markdown('<p class="avri-logo">A.V.R.I.</p>', unsafe_allow_html=True)
        st.markdown('<p class="avri-subtitle">Cyber Defense System</p>', unsafe_allow_html=True)
        ui_engine.render_sidebar_header(st.session_state['username'])
        menu = st.radio("MODULES", ["📊 DASHBOARD", "📡 NETWORK RECON", "🌐 WEB AUDITOR", "☁️ CLOUD SENTINEL", "🧠 AI CONSULTANT"], label_visibility="collapsed")
        st.markdown("---")
        if st.button("LOGOUT"):
            st.session_state['logged_in'] = False
            st.rerun()

    # A. DASHBOARD
    if menu == "📊 DASHBOARD":
        st.title("COMMAND CENTER")
        # Using the new UI Engine function!
        ui_engine.render_metrics_hud([
            ("THREAT LEVEL", "LOW"), ("ACTIVE SCANS", "0"),
            ("NETWORKS", "ONLINE"), ("AI ENGINE", "READY")
        ])
        st.markdown("### 📡 LIVE TELEMETRY")
        st.info("System initialized. Select a module to begin active reconnaissance.")

    # B. NETWORK RECON (Refactored & Pretty)
    elif menu == "📡 NETWORK RECON":
        st.title("NETWORK RECONNAISSANCE")
        
        # Input Section
        with st.container():
            st.markdown("### 🎯 TARGET ACQUISITION")
            c1, c2 = st.columns([3, 1])
            with c1: target = st.text_input("Target IP / Domain", "scanme.nmap.org", label_visibility="collapsed")
            with c2: scan_btn = st.button("🚀 INITIATE SCAN", use_container_width=True)

        if scan_btn:
            with st.status("⚙️ EXECUTING NMAP ENGINE...", expanded=True) as status:
                scan_result = nmap_scanner.run_network_scan(target)
                vuln_warnings = vuln_rules.check_vulnerabilities(scan_result)
                status.update(label="✅ SCAN COMPLETE", state="complete", expanded=False)
            
            if scan_result.get('status') == 'up':
                st.markdown("---")
                
                # 1. PREPARE DATA
                df = pd.DataFrame(scan_result['open_ports'])
                port_cnt = str(len(df)) if not df.empty else "0"
                vuln_cnt = str(len(vuln_warnings))
                threat = "CRITICAL" if any("CRITICAL" in w for w in vuln_warnings) else ("ELEVATED" if int(vuln_cnt) > 0 else "LOW")
                
                # 2. RENDER HUD
                ui_engine.render_metrics_hud([
                    ("HOST STATUS", "ONLINE"), ("OPEN PORTS", port_cnt),
                    ("VULNERABILITIES", vuln_cnt), ("THREAT LEVEL", threat)
                ])

                # 3. RENDER VISUALS
                st.markdown("<br>", unsafe_allow_html=True)
                if not df.empty:
                    if 'product' not in df.columns: df['product'] = "Unknown"
                    if 'version' not in df.columns: df['version'] = ""
                    
                    c_tab, c_graph = st.columns(2)
                    with c_tab:
                        st.subheader("📋 PORT REGISTRY")
                        st.dataframe(df[['port', 'service', 'product', 'version']], use_container_width=True, hide_index=True, height=300)
                    with c_graph:
                        st.subheader("🕸️ TOPOLOGY")
                        ui_engine.render_network_topology(df, target)
                    
                    # 4. RENDER ALERTS
                    ui_engine.render_alert_feed(vuln_warnings)
                    
                    # 5. REPORT
                    st.markdown("<br>", unsafe_allow_html=True)
                    report = report_generator.generate_network_report(target, df, vuln_warnings)
                    st.download_button("⬇️ EXPORT MISSION REPORT", report, f"Scan_{target}.pdf", mime="application/pdf", use_container_width=True)
                else:
                    st.warning("Host UP, but no open ports found.")
            else:
                st.error("❌ TARGET UNREACHABLE")

    # C. WEB AUDITOR (Applied same UI Logic)
    elif menu == "🌐 WEB AUDITOR":
        st.title("WEB APPLICATION SECURITY")
        url = st.text_input("TARGET URL", "https://")
        
        if st.button("🚀 RUN DIAGNOSTICS"):
            with st.spinner("ANALYZING HEADERS..."):
                results = web_scanner.scan_website(url)
            
            if "error" in results:
                st.error(results['error'])
            else:
                vulns = results['vulnerabilities']
                ssl_stat = "SECURE" if "https" in url else "INSECURE"
                head_cnt = str(len(results.get("headers_analyzed", [])))
                risk = "HIGH" if any("CRITICAL" in v for v in vulns) else "LOW"
                
                # Reuse the HUD!
                ui_engine.render_metrics_hud([
                    ("SSL ENCRYPTION", ssl_stat), ("HEADERS SCANNED", head_cnt),
                    ("RISK SCORE", risk), ("STATUS", "COMPLETE")
                ])
                
                # Reuse the Alert Feed!
                ui_engine.render_alert_feed(vulns)

    # D. CLOUD SENTINEL
    elif menu == "☁️ CLOUD SENTINEL":
        st.title("CLOUD CONFIGURATION AUDIT")
        st.markdown("Upload AWS IAM Policy (JSON).")
        f = st.file_uploader("UPLOAD POLICY", type=['json'])
        if f and st.button("AUDIT FILE"):
            results = cloud_scanner.audit_cloud_config(f.getvalue())
            # Simple list for now, could be upgraded to Alerts later
            for line in results:
                if "CRITICAL" in line: st.error(line)
                else: st.success(line)

    # E. AI CONSULTANT
    elif menu == "🧠 AI CONSULTANT":
        st.title("AI SECURITY OPERATIONS")
        if "messages" not in st.session_state:
            st.session_state.messages = [{"role": "assistant", "content": "### 🤖 A.V.R.I. ONLINE\nAwaiting queries."}]
        for msg in st.session_state.messages:
            st.chat_message(msg["role"]).write(msg["content"])
        if prompt := st.chat_input("Enter security query..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.chat_message("user").write(prompt)
            response = chat_brain.get_security_advice(prompt)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.chat_message("assistant").write(response)

# --- 5. RUN ---
if st.session_state['logged_in']: main_app()
else: login_page()