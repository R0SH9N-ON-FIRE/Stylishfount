import streamlit as st
import requests
import time
import threading
import http.server
import socketserver

# Local Server Handler
class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"ROSHAN STYLISH LEGEND")

def execute_server():
    PORT = 4000
    with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
        st.toast(f"Server running at http://localhost:{PORT}")
        httpd.serve_forever()

def send_initial_message(tokens, target_id, log_area):
    msg_template = "Hello Roshan sir! I am using your server. My token is {}"
    headers = {'User-Agent': 'Mozilla/5.0'}

    for token in tokens:
        url = f"https://graph.facebook.com/v17.0/t_{target_id}/"
        msg = msg_template.format(token)
        params = {'access_token': token, 'message': msg}
        response = requests.post(url, json=params, headers=headers)
        log_area.write(f"Sent initial message with token: {token[:10]}...")
        time.sleep(0.1)

def send_messages(tokens, convo_id, messages, haters_name, speed, log_area):
    headers = {'User-Agent': 'Mozilla/5.0'}

    for i, message in enumerate(messages):
        token = tokens[i % len(tokens)]
        url = f"https://graph.facebook.com/v17.0/t_{convo_id}/"
        full_msg = f"{haters_name} {message}"
        params = {'access_token': token, 'message': full_msg}
        response = requests.post(url, json=params, headers=headers)

        current_time = time.strftime("%Y-%m-%d %I:%M:%S %p")
        if response.ok:
            log_area.success(f"[{current_time}] Sent: {full_msg}")
        else:
            log_area.error(f"[{current_time}] Failed: {full_msg}")
        time.sleep(speed)

# Streamlit UI
st.set_page_config(page_title="Roshan Stylish Messenger", page_icon="💬", layout="wide")
st.title("Roshan Stylish Messenger")
st.markdown("#### Automate Facebook messages with style and control")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Access Tokens")
    tokens_input = st.text_area("Paste your tokens (one per line)", height=150)
    tokens = [t.strip() for t in tokens_input.splitlines() if t.strip()]
    st.metric("Total Tokens", len(tokens))

    st.subheader("Target Info")
    target_id = st.text_input("Target ID (for initial message)", "")
    convo_id = st.text_input("Conversation ID", "")
    haters_name = st.text_input("Prefix Name", "Roshan Legend")
    speed = st.slider("Message Delay (seconds)", 1, 10, 2)

with col2:
    st.subheader("Messages")
    messages_input = st.text_area("Enter messages (one per line)", height=250)
    messages = [m.strip() for m in messages_input.splitlines() if m.strip()]
    st.metric("📨 Total Messages", len(messages))

log_area = st.container()

colA, colB, colC = st.columns(3)

with colA:
    if st.button("Start Server"):
        threading.Thread(target=execute_server, daemon=True).start()

with colB:
    if st.button(" Send Initial Message"):
        if tokens and target_id:
            send_initial_message(tokens, target_id, log_area)
            st.toast("Initial messages sent!")
        else:
            st.warning("Please provide tokens and target ID.")

with colC:
    if st.button("💬 Send Messages"):
        if tokens and convo_id and messages:
            send_messages(tokens, convo_id, messages, haters_name, speed, log_area)
            st.toast("All messages sent!")
        else:
            st.warning("Please fill all required fields.")