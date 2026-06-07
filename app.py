import streamlit as st
from supabase import create_client, Client

# --- PAGE SETUP ---
st.set_page_config(page_title="Hackathon Innovator App", page_icon="💡", layout="centered")

# --- DATABASE CONNECTION ---
try:
    SUPABASE_URL = st.secrets["SUPABASE_URL"]
    SUPABASE_KEY = st.secrets["SUPABASE_KEY"]
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
except Exception as e:
    st.error("🔑 Admin Database keys missing in Streamlit secrets!")
    st.stop()

# --- SIDEBAR NAVIGATION (GUI) ---
st.sidebar.image("https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?auto=format&fit=crop&w=300&q=80")
st.sidebar.title("Navigation Menu")
app_page = st.sidebar.radio("Go to Page:", ["🏠 Home Dashboard", "🖼️ Media Showcase", "📩 Team Contact Form"])

# --- TEAM IDENTITY ---
st.sidebar.markdown("---")
team_name = st.sidebar.text_input("Your Unique Team Name:", placeholder="e.g., TeamAlpha").strip()

if not team_name:
    st.warning("👈 Please enter your Unique Team Name in the sidebar to activate the app!")
    st.stop()
