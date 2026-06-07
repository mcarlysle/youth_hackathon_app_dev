import streamlit as st
from supabase import create_client, Client

# 1. Page Configuration & App Title
st.set_page_config(page_title="Hackathon Workspace", page_icon="🚀")
st.title("🚀 My Hackathon App Sandbox")

# 2. Connect to the Admin Supabase Database Safely
try:
    SUPABASE_URL = st.secrets["SUPABASE_URL"]
    SUPABASE_KEY = st.secrets["SUPABASE_KEY"]
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
except Exception as e:
    st.error("🔑 Connection keys missing. Please add the Admin Database keys to your Streamlit Advanced Settings!")
    st.stop()

# 3. Identify the Team (Crucial for the shared database model)
st.sidebar.header("⚙️ Project Setup")
team_name = st.sidebar.text_input("Enter your Unique Team Name:", placeholder="e.g., CyberKnights").strip()

# If they haven't typed a team name yet, stop the app here and wait for input
if not team_name:
    st.warning("👈 Please enter a unique Team Name in the sidebar to load your app environment.")
    st.stop()

st.sidebar.success(f"Connected to environment: **{team_name}**")

# 4. App Features: Save Data to the Cloud
st.subheader(f"📊 {team_name} Data Input")
with st.form("data_form", clear_on_submit=True):
    user_name = st.text_input("Your Name")
    app_data = st.text_area("What data do you want to save to the database?")
    submit = st.form_submit_button("Save to Cloud ☁️")

    if submit:
        if user_name and app_data:
            # Insert the data and tag it with their specific team name
            payload = {"team_name": team_name, "user_name": user_name, "app_data": app_data}
            supabase.table("hackathon_apps").insert(payload).execute()
            st.success("🎉 Data saved successfully!")
        else:
            st.warning("Please fill out all fields.")

st.markdown("---")

# 5. App Features: Display Data (Filtered by Team Name only)
st.subheader(f"📋 Live Data Feed for Team: {team_name}")
try:
    # The '.eq("team_name", team_name)' filter ensures teams don't overwrite or see each other's data
    response = supabase.table("hackathon_apps").select("*").eq("team_name", team_name).order("created_at", descending=True).execute()
    
    if not response.data:
        st.info("No data logged yet. Submit the form above to see your entries appear here.")
    else:
        for item in response.data:
            with st.container():
                st.write(f"**Logged by {item['user_name']}:** {item['app_data']}")
                st.caption(f"Time: {item['created_at'][:19]}")
                st.markdown("---")
except Exception as e:
    st.error("Error loading data feed.")
