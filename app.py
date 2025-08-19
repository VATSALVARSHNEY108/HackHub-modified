import streamlit as st
import os
from modules import hackathon_discovery, ai_assistant, team_formation, idea_board

# Set page configuration
st.set_page_config(
    page_title="HackHub - Complete Hackathon Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state for shared data
if 'hackathons_data' not in st.session_state:
    st.session_state.hackathons_data = []
if 'participants' not in st.session_state:
    st.session_state.participants = []
if 'teams' not in st.session_state:
    st.session_state.teams = []
if 'ideas' not in st.session_state:
    st.session_state.ideas = []
if 'gemini_api_key' not in st.session_state:
    st.session_state.gemini_api_key = os.getenv("GEMINI_API_KEY", "")

def main():
    # Creator attribution - appears on every page
    st.markdown("""
    <div style="position: fixed; top: 10px; right: 10px; z-index: 999; 
                background: linear-gradient(45deg, #ff6b6b, #4ecdc4); 
                color: white; padding: 8px 15px; border-radius: 25px; 
                font-weight: bold; font-size: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.2);
                animation: glow 2s ease-in-out infinite alternate;">
        🚀 Created by Vatsal Varshney
    </div>
    <style>
    @keyframes glow {
        from { box-shadow: 0 4px 15px rgba(0,0,0,0.2); }
        to { box-shadow: 0 6px 25px rgba(255,107,107,0.4); }
    }
    </style>
    """, unsafe_allow_html=True)

    # Main header with updated styling
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem 0; margin-bottom: 2.5rem; background: #f9f9f9; border-radius: 10px;">
        <h1 style="color: #FF6B35; margin: 0; font-size: 2.5rem;">🚀 HackHub</h1>
        <p style="color: #555; margin: 0.5rem 0 0 0; font-size: 1.3rem; font-weight: 500;">Your Ultimate Hackathon Platform</p>
        <p style="color: #777; margin: 0.2rem 0; font-size: 1rem;">Discover • Collaborate • Innovate • Succeed</p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar navigation with enhanced styling
    st.sidebar.markdown("""
    <style>
        .sidebar .sidebar-content {
            background: #f8f9fa;
            border-right: 1px solid #e0e0e0;
        }
        .sidebar .sidebar-content h2 {
            color: #FF6B35;
            font-size: 1.5rem;
            font-weight: 600;
        }
    </style>
    """, unsafe_allow_html=True)
    st.sidebar.title("🎯 Navigation")

    # API Key setup in sidebar
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔑 API Configuration")
    api_key = st.sidebar.text_input(
        "Gemini API Key",
        value=st.session_state.gemini_api_key,
        type="password",
        help="Enter your Google Gemini API key for AI features"
    )

    if api_key != st.session_state.gemini_api_key:
        st.session_state.gemini_api_key = api_key
        if api_key:
            os.environ["GEMINI_API_KEY"] = api_key

    if not api_key:
        st.sidebar.info("💡 Add your Gemini API key to enable AI features!")
        st.sidebar.markdown("[Get API Key](https://makersuite.google.com/app/apikey)")
    else:
        st.sidebar.success("✅ API Key configured!")

    st.sidebar.markdown("---")

    # Navigation menu with icons
    page = st.sidebar.radio(
        "Choose Module",
        [
            "🔍 Hackathon Discovery",
            "💡 Idea Board",
            "👥 Team Formation",
            "🤖 AI Assistant"
        ],
        format_func=lambda x: x.split(" ", 1)[1],  # Display without emojis for cleaner look
        label_visibility="collapsed"
    )

    # Platform stats in sidebar with improved layout
    st.sidebar.markdown("---")
    st.sidebar.subheader("📊 Platform Stats")
    col1, col2 = st.sidebar.columns(2)
    with col1:
        st.metric("Hackathons", len(st.session_state.hackathons_data), delta_color="normal")
        st.metric("Ideas", len(st.session_state.ideas), delta_color="normal")
    with col2:
        st.metric("Participants", len(st.session_state.participants), delta_color="normal")
        st.metric("Teams", len(st.session_state.teams), delta_color="normal")

    # Route to appropriate module
    if page == "🔍 Hackathon Discovery":
        hackathon_discovery.render()
    elif page == "💡 Idea Board":
        idea_board.render()
    elif page == "👥 Team Formation":
        team_formation.render()
    elif page == "🤖 AI Assistant":
        ai_assistant.render()

    # Footer with enhanced styling
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1.5rem 0; background: #f9f9f9; border-radius: 10px;">
        <p style="margin: 0; font-size: 0.9rem;">Built by VATSAL VARSHNEY</p>
        <p style="margin: 0.2rem 0 0 0; font-size: 0.8rem; color: #888;">© 2025 HackHub. All rights reserved.</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()