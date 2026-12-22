import streamlit as st
import pandas as pd
import subprocess
import os

st.set_page_config(page_title="KALI OMNI-HUB: GOD MODE", layout="wide")


def run(cmd):
    """Run a tool without a shell; show a friendly message if it isn't installed."""
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        return res.stdout or res.stderr
    except FileNotFoundError:
        return f"'{cmd[0]}' is not installed. Install it first (see README)."
    except subprocess.TimeoutExpired:
        return f"'{cmd[0]}' timed out after 10 minutes."

st.title("💀 KALI OMNI-HUB: TOTAL COMMAND")

# --- SIDEBAR: SYSTEM & OSINT ---
st.sidebar.header("🔍 OSINT & System")
ip_lookup = st.sidebar.text_input("IP/Domain Lookup")
if st.sidebar.button("Whois"):
    out = run(["whois", ip_lookup])
    st.sidebar.code(out)

# --- THE KITCHEN SINK TABS ---
t1, t2, t3, t4, t5 = st.tabs(["📡 Recon", "🌐 Web Audit", "🔓 Cracking", "💣 Exploits", "📶 Wireless"])

with t1:
    st.header("Nmap Network Mapping")
    target = st.text_input("Target Range", "192.168.1.0/24")
    if st.button("🚀 Execute Nmap"):
        out = run(["nmap", "-A", target])
        st.code(out)

with t2:
    st.header("Nikto Web Audit")
    web_target = st.text_input("URL", "http://127.0.0.1")
    if st.button("🔍 Run Nikto"):
        out = run(["nikto", "-h", web_target])
        st.code(out)

with t3:
    st.header("John the Ripper")
    if st.button("📊 Show Cracked"):
        out = run(["john", "--show", "temp_hash.txt"])
        st.code(out)

with t4:
    st.header("Searchsploit")
    query = st.text_input("Search Exploit-DB")
    if st.button("🔎 Find"):
        out = run(["searchsploit", query])
        st.code(out)

with t5:
    st.header("Wireless Warfare (Aircrack-ng)")
    interface = st.text_input("Wireless Interface", "wlan0mon")
    if st.button("📡 Monitor Mode On"):
        # list form (no shell) so the interface field can't inject commands
        st.code(run(["airmon-ng", "start", interface]))
    if st.button("🕵️ Scan for APs"):
        st.info("Starting airodump-ng... output will save to capture.csv")
        subprocess.Popen(["sudo", "airodump-ng", "-w", "capture", "--output-format", "csv", interface])
