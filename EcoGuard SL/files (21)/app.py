"""
EcoGuard SL — Streamlit launcher
Run: streamlit run app.py
The full interactive dashboard is served as a rich HTML component.
"""
import streamlit as st
import streamlit.components.v1 as components
import pathlib
import json
from ai import chat_with_groq
from nodes import NODES
from waqi import fetch_node

st.set_page_config(
    page_title="EcoGuard SL",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit chrome for immersive experience
st.markdown("""
<style>
#MainMenu,footer,header{visibility:hidden}
.block-container{padding:2rem 1rem !important;max-width:100%!important;}
/* Make Map Responsive */
iframe {
    height: 75vh !important;
    border-radius: 12px;
}
@media (max-width: 768px) {
    iframe {
        height: 40vh !important;
    }
    .block-container { padding: 0.5rem !important; }
}
/* Chatbot styling */
.stChatInputContainer { padding-bottom: 20px; }
div[data-testid="stChatMessage"] { background-color: rgba(15, 23, 42, 0.4); border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# Load GS Divisions
@st.cache_data
def load_gs_divisions():
    try:
        with open("gs_divisions.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            divisions = []
            for d in data:
                dist_name = d.get("name", "")
                for c in d.get("cities", []):
                    for gn in c.get("dnDivisions", []):
                        divisions.append(f"{dist_name} - {gn}")
            return sorted(list(set(divisions)))
    except Exception as e:
        return ["Colombo - Default"]

gs_list = load_gs_divisions()

# Fetch latest AQI for context
@st.cache_data(ttl=600)
def get_current_aqi_data():
    data_list = []
    for n in NODES:
        res = fetch_node(n.lat, n.lon)
        if res:
            data_list.append({
                "district": n.district,
                "aqi": res["aqi"],
                "no2": res["no2"],
                "pm25": res["pm25"]
            })
    return data_list

current_data = get_current_aqi_data()

# Layout
col1, col2 = st.columns([2.5, 1], gap="medium")

with col1:
    dashboard_html = pathlib.Path("dashboard.html").read_text(encoding="utf-8")
    components.html(dashboard_html, height=900, scrolling=True)

with col2:
    st.markdown("<h3 style='color: #38bdf8;'>AI Assistant</h3>", unsafe_allow_html=True)
    
    # Location Suggestion / Search Box
    selected_location = st.selectbox(
        "📍 Search Location (GN Division)", 
        options=gs_list,
        index=None,
        placeholder="e.g. type 'kuru' for Kurunegala..."
    )
    
    st.markdown("---")
    
    # Chatbot state initialization
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I am EcoGuard AI. How can I help you with air quality today?"}
        ]
        
    # Display chat messages
    chat_container = st.container(height=450)
    with chat_container:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                
    # Chat Input
    if prompt := st.chat_input("Ask about AQI, compare locations, etc..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)
                
            # Call Groq
            with st.chat_message("assistant"):
                with st.spinner("Analyzing..."):
                    try:
                        response_content = chat_with_groq(
                            st.session_state.messages, 
                            selected_location, 
                            current_data
                        )
                        st.markdown(response_content)
                        st.session_state.messages.append({"role": "assistant", "content": response_content})
                    except Exception as e:
                        st.error(f"Error communicating with AI: {e}")
