import streamlit as st
import pandas as pd
import time
import random
import plotly.express as px  # Required for the custom colored graphs
import math                  # Required for the Topology Graph geometry

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="A.V.R.I | Autonomous Intelligence", layout="wide", page_icon="🛡️")

# --- THEME CONFIGURATION (Red Branding, Dark Background) ---
def setup_cyber_theme():
    st.markdown("""
    <style>
    /* 1. MAIN BACKGROUND */
    .stApp {
        background-color: #020b1c;
        color: #ffffff;
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }
    
    /* 2. INPUT FIELDS */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] > div {
        background-color: #0a192f !important;
        color: #ffffff !important;
        border: 1px solid #444;
        border-radius: 4px;
    }
    .stTextInput input:focus {
        border: 1px solid #ff3333; /* Red Brand Glow */
        box-shadow: none;
    }
    
    /* 3. BUTTONS (Red Brand) */
    .stButton button {
        background-color: #b30000; /* Dark Red */
        color: white;
        border: none;
        border-radius: 4px;
        font-weight: bold;
        transition: 0.2s;
    }
    .stButton button:hover {
        background-color: #ff3333; /* Bright Red */
        color: white;
    }
    
    /* 4. HEADERS (Red Brand) */
    h1, h2, h3 {
        color: #ff3333 !important; 
        font-weight: 700;
    }
    
    /* 5. METRIC BOXES */
    div[data-testid="stMetric"] {
        background-color: #0a192f;
        border-left: 5px solid #ff3333;
        padding: 15px;
        border-radius: 5px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.5);
    }
    
    /* 6. LOGIN CONTAINER */
    .login-container {
        background-color: #0a192f;
        border: 1px solid #333;
        border-top: 3px solid #ff3333;
        padding: 40px;
        border-radius: 8px;
        text-align: center;
        margin-top: 50px;
    }
    
    /* 7. SIDEBAR STYLING (UPDATED FOR UNIFORM BUTTONS) */
    section[data-testid="stSidebar"] {
        background-color: #050f21;
        border-right: 1px solid #333;
    }
    
    /* Hide the default radio circles */
    .stRadio > label { display: none; }
    div[role="radiogroup"] > label > div:first-child { display: none; }
    
    /* CONTAINER FOR BUTTONS */
    div[role="radiogroup"] {
        gap: 10px;
        width: 100%; /* Force full width */
    }
    
    /* THE BUTTON STYLE (INACTIVE) */
    div[role="radiogroup"] label {
        display: flex;             /* Makes sure it acts like a box */
        justify-content: flex-start; /* Aligns text to left */
        align-items: center;
        width: 100% !important;    /* FORCE EQUAL WIDTH */
        padding: 12px 20px;       /* Uniform Padding */
        border-radius: 6px;
        border: 1px solid transparent;
        transition: 0.2s;
        background-color: #0a192f; /* Dark Blue Grey */
        color: #cccccc !important;
        font-family: 'Segoe UI', monospace;
        margin: 0px;
    }
    
    /* HOVER STATE */
    div[role="radiogroup"] label:hover {
        border: 1px solid #ff3333;
        color: white !important;
        background-color: #0f2442;
    }
    
    /* THE ACTIVE BUTTON (SELECTED STATE) */
    div[role="radiogroup"] label[data-checked="true"] {
        background-color: #b30000 !important; /* BRIGHT RED BACKGROUND */
        color: white !important;
        border: 1px solid #ff3333;
        font-weight: bold;
        box-shadow: 0 0 10px rgba(255, 51, 51, 0.3); /* Glow Effect */
    }
    
    .small-text { color: #888888; font-size: 0.8rem; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
if 'auth_mode' not in st.session_state:
    st.session_state['auth_mode'] = 'login'
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = [
        {"role": "assistant", "content": "Hello! I am A.V.R.I. How can I assist with your security posture today?"}
    ]
if 'user_db' not in st.session_state:
    st.session_state['user_db'] = {"admin": "admin"}

# --- 1. AUTHENTICATION PAGE ---
def login_page():
    setup_cyber_theme()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.markdown("<h1>🛡️ A.V.R.I.</h1>", unsafe_allow_html=True)
        st.caption("Autonomous Vulnerability & Risk Intelligence")
        st.divider()

        if st.session_state['auth_mode'] == 'login':
            username = st.text_input("User ID", placeholder="Enter your ID")
            password = st.text_input("Password", type="password", placeholder="••••••••")
            
            st.write("") 
            if st.button("AUTHENTICATE", use_container_width=True):
                db = st.session_state['user_db']
                if username in db and db[username] == password:
                    st.session_state['logged_in'] = True
                    st.success("✅ Identity Verified")
                    time.sleep(0.5)
                    st.rerun()
                else:
                    st.error("⚠️ Access Denied: Invalid Credentials")
            
            st.markdown("<br><p class='small-text'>Don't have an account?</p>", unsafe_allow_html=True)
            if st.button("Register New User"):
                st.session_state['auth_mode'] = 'signup'
                st.rerun()

        else:
            st.subheader("New User Registration")
            new_user = st.text_input("Create User ID")
            new_pass = st.text_input("Create Password", type="password")
            confirm_pass = st.text_input("Confirm Password", type="password")
            
            st.write("")
            if st.button("CREATE ACCOUNT", use_container_width=True):
                if new_pass != confirm_pass:
                    st.error("Passwords do not match")
                elif not new_user or not new_pass:
                    st.error("All fields are required")
                elif new_user in st.session_state['user_db']:
                    st.error("User ID already exists")
                else:
                    st.session_state['user_db'][new_user] = new_pass
                    st.success("Account Created! Redirecting...")
                    time.sleep(1.5)
                    st.session_state['auth_mode'] = 'login'
                    st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Back to Login"):
                st.session_state['auth_mode'] = 'login'
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)

# --- 2. DASHBOARD PAGE ---
def dashboard_page():
    st.title("📊 A.V.R.I. Command Center")
    st.markdown("---")
    
    # --- SIMULATED LIVE TERMINAL ---
    terminal = st.empty()
    logs = [
        "A.V.R.I. Core Systems initializing...",
        "Neural handshake established...",
        "Scanning external perimeter...",
        "Updates found: KB49231...",
        "System stable."
    ]
    
    for log in logs:
        terminal.code(f">_ SYSTEM_LOG: {log}")
        time.sleep(0.1)
        
    terminal.success("A.V.R.I. Fully Operational")

    # --- METRICS ---
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Network Status", "SECURE", delta="Ping: 14ms")
    m2.metric("Intrusions", "0", delta="-2 Blocked")
    m3.metric("Firewall", "ACTIVE", delta="Uptime: 99.9%")
    m4.metric("Threat Level", "LOW", delta="Stable")
    
    st.divider()
    
    # --- ROW 1: BASIC METRICS ---
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("Traffic Analysis")
        chart_data = pd.DataFrame(
            [[random.randint(10, 50), random.randint(10, 50)] for _ in range(20)],
            columns=['Inbound', 'Outbound']
        )
        
        fig_line = px.line(chart_data, 
                           color_discrete_map={
                               "Inbound": "#10b981",
                               "Outbound": "#3b82f6"
                           })
        
        fig_line.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#ffffff"
        )
        st.plotly_chart(fig_line, use_container_width=True)
        
    with c2:
        st.subheader("System Load")
        system_colors = {
            "Network": "#3b82f6", 
            "CPU":     "#f59e0b", 
            "Memory":  "#10b981", 
            "Disk":    "#94a3b8"
        }

        load_data = pd.DataFrame([
            {"Resource": "Network", "Load": 80},
            {"Resource": "CPU", "Load": 45},
            {"Resource": "Memory", "Load": 20},
            {"Resource": "Disk", "Load": 15}
        ])

        fig_bar = px.bar(
            load_data, 
            x="Resource", y="Load", color="Resource",
            color_discrete_map=system_colors
        )
        
        fig_bar.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#ffffff",
            showlegend=False
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.divider()

    # --- ROW 2: ADVANCED VISUALS ---
    c3, c4 = st.columns([2, 1])

    with c3:
        st.subheader("Global Threat Origins")
        map_data = pd.DataFrame({
            'lat': [37.77, 51.50, 35.68, -33.86, 55.75, 19.07, -23.55],
            'lon': [-122.41, -0.12, 139.69, 151.20, 37.61, 72.87, -46.63],
            'city': ['San Francisco', 'London', 'Tokyo', 'Sydney', 'Moscow', 'Mumbai', 'Sao Paulo'],
            'traffic': [100, 200, 150, 80, 300, 120, 90],
            'type': ['Normal', 'Normal', 'Normal', 'Normal', 'Suspicious', 'Suspicious', 'Normal']
        })

        map_colors = {"Normal": "#3b82f6", "Suspicious": "#f59e0b"}

        fig_map = px.scatter_geo(
            map_data, lat='lat', lon='lon', size='traffic', color='type',
            color_discrete_map=map_colors, hover_name="city", projection="natural earth"
        )

        fig_map.update_layout(
            geo=dict(
                bgcolor='rgba(0,0,0,0)', showland=True, landcolor='#0f172a',
                showocean=True, oceancolor='#020b1c', showlakes=False, coastlinecolor='#1e293b'
            ),
            margin={"r":0,"t":0,"l":0,"b":0},
            paper_bgcolor='rgba(0,0,0,0)',
            font_color="white",
            showlegend=True,
            legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
        )
        st.plotly_chart(fig_map, use_container_width=True)

    with c4:
        st.subheader("Vulnerability Distribution")
        donut_data = pd.DataFrame({
            "Type": ["SQL Injection", "XSS", "Brute Force", "Phishing"],
            "Count": [15, 25, 40, 20]
        })
        donut_colors = {
            "SQL Injection": "#00e5ff", "XSS": "#8b5cf6",
            "Brute Force": "#f59e0b", "Phishing": "#10b981"
        }
        fig_donut = px.pie(
            donut_data, values='Count', names='Type', color='Type',
            color_discrete_map=donut_colors, hole=0.5
        )
        fig_donut.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            font_color="white", showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig_donut, use_container_width=True)


# --- 3. NETWORK SCANNER PAGE (ADVANCED & CONNECTED) ---
def network_page():
    st.title("📡 Network Infrastructure Scanner")
    st.markdown("---")
    
    # 1. TACTICAL CONTROL PANEL
    with st.container():
        c1, c2, c3 = st.columns([2, 1, 1])
        with c1:
            target = st.text_input("Target IP / Range", value="192.168.1.1", help="Enter IP or CIDR")
        with c2:
            scan_mode = st.selectbox("Scan Mode", ["TCP Connect", "Stealth SYN", "UDP Scan", "Version Detect"])
        with c3:
            st.write("") 
            st.write("") 
            run_btn = st.button("INITIATE SCAN", use_container_width=True)

    # 2. THE SCANNING LOGIC
    if run_btn:
        # A. DYNAMIC LOGS BASED ON MODE
        terminal = st.empty()
        
        if scan_mode == "TCP Connect":
            steps = [f"Resolving host {target}...", "Performing full 3-way handshake...", "Checking top 1000 common ports...", "Analyzing TTL responses...", "Finalizing report..."]
        elif scan_mode == "Stealth SYN":
            steps = [f"Resolving host {target}...", "Sending partial TCP SYN packets...", "Listening for SYN/ACK...", "Terminating before handshake completion...", "Obfuscating source IP...", "Finalizing report..."]
        elif scan_mode == "UDP Scan":
            steps = [f"Resolving host {target}...", "Sending UDP packet probes...", "Waiting for ICMP Unreachable...", "Scanning top 100 UDP services...", "Analyzing payload responses...", "Finalizing report..."]
        elif scan_mode == "Version Detect":
            steps = [f"Resolving host {target}...", "Connecting to open ports...", "Grabbing service banners...", "Comparing against CVE database...", "Fingerprinting OS kernel...", "Finalizing report..."]
        
        progress_bar = st.progress(0)
        for i, step in enumerate(steps):
            terminal.code(f"root@AVRI:~# {step}")
            percent_complete = int((i + 1) / len(steps) * 100)
            progress_bar.progress(percent_complete)
            time.sleep(0.4) 
        
        progress_bar.empty()
        terminal.success(f"Scan Complete: Target {target} is UP.")
        st.divider()

        # B. DYNAMIC RESULTS & TOPOLOGY
        res_col1, res_col2 = st.columns([2, 1])

        with res_col1:
            st.subheader("Detected Services")
            
            # --- DATA SIMULATION SWITCH ---
            if scan_mode == "UDP Scan":
                scan_data = pd.DataFrame([
                    {"Port": 53, "Protocol": "UDP", "Service": "DNS (Bind)", "Status": "OPEN", "Risk Score": 15},
                    {"Port": 123, "Protocol": "UDP", "Service": "NTP", "Status": "OPEN", "Risk Score": 5},
                    {"Port": 161, "Protocol": "UDP", "Service": "SNMP", "Status": "OPEN", "Risk Score": 80},
                    {"Port": 500, "Protocol": "UDP", "Service": "IKE VPN", "Status": "OPEN", "Risk Score": 20},
                ])
                recommendation = "💡 Recommendation: Port 161 (SNMP) is exposed. Ensure community strings are complex."

            elif scan_mode == "Version Detect":
                scan_data = pd.DataFrame([
                    {"Port": 22, "Protocol": "TCP", "Service": "OpenSSH 8.2p1", "Status": "OPEN", "Risk Score": 15},
                    {"Port": 80, "Protocol": "TCP", "Service": "Apache 2.4.41", "Status": "OPEN", "Risk Score": 30},
                    {"Port": 443, "Protocol": "TCP", "Service": "Nginx 1.18.0", "Status": "OPEN", "Risk Score": 10},
                    {"Port": 8080, "Protocol": "TCP", "Service": "Tomcat 9.0.31", "Status": "OPEN", "Risk Score": 85},
                ])
                recommendation = "💡 Recommendation: Tomcat 9.0.31 has known CVE-2020-1938. Patch immediately."

            elif scan_mode == "Stealth SYN":
                scan_data = pd.DataFrame([
                    {"Port": 22, "Protocol": "TCP", "Service": "SSH", "Status": "OPEN", "Risk Score": 15},
                    {"Port": 80, "Protocol": "TCP", "Service": "HTTP", "Status": "OPEN", "Risk Score": 30},
                    {"Port": 445, "Protocol": "TCP", "Service": "SMB", "Status": "FILTERED", "Risk Score": 50},
                    {"Port": 3389, "Protocol": "TCP", "Service": "RDP", "Status": "FILTERED", "Risk Score": 60},
                ])
                recommendation = "💡 Recommendation: Firewall is actively blocking SMB & RDP. Internal pivot required."

            else: # TCP Connect
                scan_data = pd.DataFrame([
                    {"Port": 22, "Protocol": "TCP", "Service": "SSH", "Status": "OPEN", "Risk Score": 15},
                    {"Port": 80, "Protocol": "TCP", "Service": "HTTP", "Status": "OPEN", "Risk Score": 30},
                    {"Port": 443, "Protocol": "TCP", "Service": "HTTPS", "Status": "OPEN", "Risk Score": 10},
                    {"Port": 8080, "Protocol": "TCP", "Service": "HTTP-Proxy", "Status": "OPEN", "Risk Score": 85},
                ])
                recommendation = "💡 Recommendation: Port 8080 is open. Verify if this is an authorized web server."

            # RENDER TABLE
            st.dataframe(
                scan_data,
                column_config={
                    "Port": st.column_config.NumberColumn(format="%d"),
                    "Risk Score": st.column_config.ProgressColumn(
                        "Vulnerability Risk", format="%d/100", min_value=0, max_value=100
                    ),
                    "Status": st.column_config.TextColumn("State"),
                },
                use_container_width=True,
                hide_index=True
            )
            st.info(recommendation)

        with res_col2:
            st.subheader("Network Topology")
            
            # --- TOPOLOGY VISUALIZATION (STAR GRAPH) ---
            ports = scan_data["Port"].tolist()
            services = scan_data["Service"].tolist()
            risks = scan_data["Risk Score"].tolist()
            
            # Center Node (Target)
            node_x, node_y = [0], [0]
            node_text = [target]
            node_color, node_size = ["#ffffff"], [20]
            
            # Satellite Nodes (Ports)
            for i, (port, service, risk) in enumerate(zip(ports, services, risks)):
                angle = (2 * math.pi * i) / len(ports)
                node_x.append(math.cos(angle))
                node_y.append(math.sin(angle))
                node_text.append(f"Port {port}<br>{service}")
                
                if risk >= 80: color = "#ff3333" # Critical
                elif risk >= 50: color = "#f59e0b" # High
                else: color = "#10b981" # Low
                node_color.append(color)
                node_size.append(15)

            # Draw Lines
            edge_x, edge_y = [], []
            for x, y in zip(node_x[1:], node_y[1:]):
                edge_x.extend([0, x, None])
                edge_y.extend([0, y, None])

            fig_topo = px.scatter(x=node_x, y=node_y, hover_name=node_text)
            fig_topo.add_scatter(x=edge_x, y=edge_y, mode='lines', line=dict(color='#444', width=1), hoverinfo='skip')
            fig_topo.add_scatter(
                x=node_x, y=node_y, mode='markers+text', 
                marker=dict(size=node_size, color=node_color, line=dict(width=2, color="white")),
                text=[str(p) if i > 0 else "TARGET" for i, p in enumerate([target] + ports)],
                textposition="top center", hoverinfo='text', hovertext=node_text
            )
            
            fig_topo.update_layout(
                showlegend=False, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                font_color="white", xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                margin=dict(l=0, r=0, t=20, b=20)
            )
            st.plotly_chart(fig_topo, use_container_width=True)
            
            # Summary Metric
            crit_count = sum(1 for r in risks if r >= 80)
            st.metric(label="ATTACK SURFACE NODES", value=f"{len(ports)} Points", 
                      delta=f"{crit_count} Critical" if crit_count > 0 else "Safe", 
                      delta_color="inverse")

# --- 4. WEB APPLICATION SCANNER PAGE ---
def web_page():
    st.title("🌐 Web Application Security")
    st.markdown("Analyze URLs for OWASP Top 10 vulnerabilities.")
    
    target_url = st.text_input("Target URL", placeholder="https://example.com")
    
    col1, col2, col3 = st.columns(3)
    c1 = col1.checkbox("SQL Injection", value=True)
    c2 = col2.checkbox("XSS Detection", value=True)
    c3 = col3.checkbox("Security Headers", value=True)
    
    if st.button("Analyze Website"):
        if target_url:
            with st.spinner("Analyzing..."):
                time.sleep(1.5)
                st.warning("⚠️ Vulnerabilities Found!")
                st.json({
                    "Target": target_url,
                    "XSS_Vulnerability": "Found on search parameter",
                    "Headers": "Missing X-Frame-Options",
                })
        else:
            st.error("Please enter a URL")

# --- 5. CLOUD SECURITY PAGE ---
def cloud_page():
    st.title("☁️ Cloud Security Audit")
    st.markdown("Check cloud configurations for AWS, Azure, or GCP.")
    
    provider = st.selectbox("Select Cloud Provider", ["AWS", "Azure", "Google Cloud"])
    uploaded_file = st.file_uploader(f"Upload {provider} Config", type=['json', 'tf', 'yaml'])
    
    if uploaded_file and st.button("Audit Configuration"):
        st.info("Auditing...")
        time.sleep(2)
        st.markdown("### ⚠️ Audit Results")
        st.warning("Issue: Public S3 Bucket Detected") 
        st.success("✅ IAM Policy: Secure")

# --- 6. AI CHATBOT PAGE ---
def chatbot_page():
    st.title("🤖 AI Security Consultant")
    
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask A.V.R.I about cyber security...")
    
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
            
        bot_reply = "Based on my analysis, you should verify the SSL certificates for that domain."
        time.sleep(1)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})
        with st.chat_message("assistant"):
            st.write(bot_reply)

# --- MAIN CONTROLLER WITH PRO SIDEBAR ---
def main():
    if not st.session_state['logged_in']:
        login_page()
    else:
        setup_cyber_theme()
        
        # --- THE INDUSTRY STANDARD SIDEBAR ---
        with st.sidebar:
            # 1. APP BRANDING
            st.markdown("## 🛡️ A.V.R.I.")
            st.caption("v2.4.0 | PROTOTYPE BUILD")
            st.markdown("---")
            
            # 2. USER PROFILE CARD (Visual UI)
            st.markdown(
                """
                <div style="background-color: #0a192f; padding: 15px; border-radius: 10px; border-left: 3px solid #ff3333; margin-bottom: 20px;">
                    <p style="margin:0; font-size: 0.8rem; color: #888;">OPERATIVE ID</p>
                    <p style="margin:0; font-size: 1.2rem; font-weight: bold; color: white;">ADMIN_ALPHA</p>
                    <p style="margin:0; font-size: 0.8rem; color: #10b981;">● ENCRYPTED CONNECTION</p>
                </div>
                """, 
                unsafe_allow_html=True
            )
            
            # 3. NAVIGATION MENU (With Icons)
            page = st.radio(
                "SYSTEM MODULES", 
                ["Command Center", "Net-Infrastructure", "Web-Sec Scanner", "Cloud Audit", "AI Consultant"],
                label_visibility="collapsed"
            )
            
            st.markdown("---")
            
            # 4. LIVE TELEMETRY
            st.caption("SYSTEM TELEMETRY")
            c1, c2 = st.columns(2)
            c1.metric("Latency", "12ms")
            c2.metric("CPU", "14%")
            
            st.caption("VPN TUNNEL")
            st.info("CONNECTED: 10.8.0.42")
            
            st.markdown("---")
            
            # 5. LOGOUT BUTTON
            if st.button("TERMINATE SESSION", use_container_width=True):
                st.session_state['logged_in'] = False
                st.rerun()

        # --- PAGE ROUTING ---
        if page == "Command Center": dashboard_page()
        elif page == "Net-Infrastructure": network_page()
        elif page == "Web-Sec Scanner": web_page()
        elif page == "Cloud Audit": cloud_page()
        elif page == "AI Consultant": chatbot_page()

if __name__ == "__main__":
    main()