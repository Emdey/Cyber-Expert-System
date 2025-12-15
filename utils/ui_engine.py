import streamlit as st
import plotly.express as px
import math
import pandas as pd

def setup_ui():
    """
    Injects CSS to transform the app into a 'Red & Blue' Cyber Command Center.
    """
    st.markdown("""
    <style>
        /* --- MAIN BACKGROUND --- */
        .stApp {
            background-color: #02111B; 
            color: #ffffff;
        }
        /* --- SIDEBAR --- */
        [data-testid="stSidebar"] {
            background-color: #051929;
        }
        /* --- LOGO --- */
        .avri-logo {
            font-family: 'Courier New', monospace;
            font-size: 48px !important;
            font-weight: 900;
            color: #FF2A2A !important;
            text-align: center;
            margin-bottom: 0px;
            text-shadow: 0 0 10px #FF0000;
            letter-spacing: -2px;
            line-height: 1;
        }
        .avri-subtitle {
            font-family: sans-serif;
            font-size: 12px;
            color: #aaaaaa;
            text-align: center;
            margin-bottom: 30px;
            text-transform: uppercase;
            letter-spacing: 2px;
        }
        /* --- CUSTOM MENU BUTTONS --- */
        [data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {
            display: none !important;
        }
        [data-testid="stRadio"] > div[role="radiogroup"] > label {
            background-color: #0A2635; 
            padding: 15px !important;
            margin-bottom: 8px !important;
            border-radius: 4px !important;
            border: 1px solid #1E3A52 !important;
            width: 100% !important;
            display: flex !important;
            justify-content: flex-start !important;
            transition: all 0.3s ease;
        }
        [data-testid="stRadio"] > div[role="radiogroup"] > label:hover {
            border-color: #FF2A2A !important;
            cursor: pointer;
        }
        [data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) {
            background-color: #FF2A2A !important;
            border-color: #FF2A2A !important;
        }
        [data-testid="stRadio"] label p {
            font-size: 14px !important;
            font-weight: bold !important;
            color: #FFFFFF !important;
            margin: 0 !important;
        }
        /* --- HEADERS & BUTTONS --- */
        h1, h2, h3, h4, h5 { color: #ffffff !important; font-family: 'Arial Black', sans-serif; }
        .stButton>button {
            background-color: #FF2A2A; color: white; border: none; font-weight: bold; text-transform: uppercase;
        }
        .stButton>button:hover {
            background-color: #990000; box-shadow: 0 0 10px #FF0000;
        }
        .stAlert { background-color: #0A2635; border: none; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- COMPONENT 1: METRIC CARD ---
def render_custom_card(title, value):
    """Renders a single metric card."""
    st.markdown(f"""
    <div style="
        background-color: #051929;
        padding: 20px;
        border-radius: 5px;
        border-left: 5px solid #FF2A2A;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        margin-bottom: 10px;
    ">
        <h4 style="color: #ffffff; margin:0; font-size: 14px; text-transform: uppercase;">{title}</h4>
        <h2 style="color: white; margin:0; font-size: 28px; font-weight: bold;">{value}</h2>
    </div>
    """, unsafe_allow_html=True)

# --- COMPONENT 2: THE 4-CARD HUD ---
def render_metrics_hud(card_data_list):
    """
    Takes a list of 4 tuples: [("Title", "Value"), ("Title", "Value"), ...]
    and renders them in a row.
    """
    cols = st.columns(4)
    for i, (title, value) in enumerate(card_data_list):
        with cols[i]:
            render_custom_card(title, value)

# --- COMPONENT 3: NETWORK RADAR GRAPH ---
def render_network_topology(display_df, target_ip):
    """Generates and displays the Plotly 'Radar' view of open ports."""
    node_x, node_y, node_text, node_color = [0], [0], [target_ip], ['#FF2A2A'] 
    count = len(display_df)
    
    for i, row in display_df.iterrows():
        angle = (2 * math.pi * i) / count
        node_x.append(1.5 * math.cos(angle))
        node_y.append(1.5 * math.sin(angle))
        node_text.append(f"<b>Port {row['port']}</b><br>{row['service']}")
        node_color.append('#00CCFF') 

    fig = px.scatter(
        x=node_x, y=node_y, text=node_text,
        size=[40] + [20]*count, 
        color_discrete_sequence=node_color
    )
    
    fig.update_traces(textposition='top center', marker=dict(symbol="circle", line=dict(width=2, color="white")))
    fig.update_layout(
        plot_bgcolor="#051929", 
        paper_bgcolor="#051929", 
        font_color="white",
        showlegend=False,
        xaxis=dict(showgrid=False, zeroline=False, visible=False),
        yaxis=dict(showgrid=False, zeroline=False, visible=False),
        margin=dict(l=0, r=0, t=0, b=0),
        height=300
    )
    st.plotly_chart(fig, use_container_width=True)

# --- COMPONENT 4: THE ALERT FEED ---
def render_alert_feed(vulnerabilities):
    """Renders a list of vulnerabilities as styled HTML alerts."""
    st.markdown("---")
    st.subheader("🛡️ VULNERABILITY INTELLIGENCE")
    
    if not vulnerabilities:
        st.success("✅ NO KNOWN VULNERABILITIES DETECTED ON OPEN PORTS.")
        return

    for w in vulnerabilities:
        if "CRITICAL" in w: 
            border, bg, icon = "#FF0000", "#330000", "🚨"
        elif "HIGH" in w: 
            border, bg, icon = "#FF9900", "#331a00", "⚠️"
        else: 
            border, bg, icon = "#00CCFF", "#001a33", "ℹ️"
            
        st.markdown(f"""
        <div style="
            border: 1px solid {border};
            background-color: {bg};
            padding: 10px;
            border-radius: 4px;
            margin-bottom: 5px;
            color: white;
            font-family: monospace;
        ">
            <strong>{icon} SYSTEM ALERT:</strong> {w}
        </div>
        """, unsafe_allow_html=True)

# --- SIDEBAR HEADER ---
def render_sidebar_header(username):
    with st.sidebar:
        st.markdown(f"""
        <div style="
            background-color: #02111B; 
            padding: 10px; 
            border-radius: 5px; 
            border: 1px solid #FF2A2A; 
            text-align: center;
            margin-bottom: 20px;">
            <p style="margin:0; color: #ffffff; font-size: 12px;">OPERATOR ID</p>
            <p style="margin:0; color: #fff; font-weight: bold; font-family: monospace;">{username}</p>
        </div>
        """, unsafe_allow_html=True)