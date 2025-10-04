import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import random

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 20px 0;
    }
    
    .stat-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        text-align: center;
        margin: 10px 0;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: bold;
        text-align: center;
        color: #333;
        font-family: 'Courier New', monospace;
        margin: 30px 0;
    }
    
    .quote-box {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        margin: 20px 0;
        font-style: italic;
        font-size: 18px;
    }
    
    .motivation-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'timer_start_time' not in st.session_state:
    st.session_state.timer_start_time = None

# Sample data
def get_sample_data():
    deadlines = [
        {"subject": "System Fundamentals", "date": "2024-10-05", "status": "Tomorrow"},
        {"subject": "Application Devt.", "date": "2024-10-06", "status": "2 days"},
        {"subject": "Rizal", "date": "2024-10-04", "status": "Today"}
    ]
    
    study_history = [
        {"date": "Sept 29", "subject": "System Fundamentals", "hours": 4},
        {"date": "Oct 2", "subject": "Application Devt.", "hours": 7},
        {"date": "Oct 1", "subject": "Rizal", "hours": 2}
    ]
    
    weekly_hours = [4, 5, 6, 7, 8, 9, 10]  # Mon-Sun
    
    quotes = [
        "Believe in yourself! You are capable of amazing things when you put your mind to it.",
        "Every small step forward is progress worth celebrating.",
        "Success is not final, failure is not fatal: it is the courage to continue that counts.",
        "The only way to do great work is to love what you do.",
        "Don't watch the clock; do what it does. Keep going."
    ]
    
    return deadlines, study_history, weekly_hours, quotes

def dashboard_section():
    st.markdown('<div class="main-header"><h1>📊 Dashboard</h1></div>', unsafe_allow_html=True)
    
    deadlines, study_history, weekly_hours, quotes = get_sample_data()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("### 📅 Upcoming Deadlines")
        for deadline in deadlines:
            col_deadline, col_status = st.columns([3, 1])
            with col_deadline:
                st.write(f"**{deadline['subject']}**")
                st.write(f"Due: {deadline['date']}")
            with col_status:
                if deadline['status'] == 'Today':
                    st.markdown('<span style="background: #ff6b6b; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;">Today</span>', unsafe_allow_html=True)
                elif deadline['status'] == 'Tomorrow':
                    st.markdown('<span style="background: #ff6b6b; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;">Tomorrow</span>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<span style="background: #ff6b6b; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;">{deadline["status"]}</span>', unsafe_allow_html=True)
            st.divider()
        
        # Study History
        st.markdown("### 📚 Study History")
        df_history = pd.DataFrame(study_history)
        st.dataframe(df_history, use_container_width=True, hide_index=True)
    
    with col2:
        # Weekly Study Hours Chart
        st.markdown("### 📊 Weekly Study Hours")
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        fig = px.bar(x=days, y=weekly_hours, title="Study Hours by Day")
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # AI Smart Calendar Preview
        st.markdown("### 🤖 AI Smart Calendar")
        current_date = datetime.now()
        st.write(f"**{current_date.strftime('%B %Y')}**")
        
        # Simple calendar grid
        calendar_data = []
        for i in range(7):
            row = []
            for j in range(7):
                day_num = i * 7 + j + 1
                if day_num <= 31:  # Assuming current month has 31 days
                    row.append(day_num)
                else:
                    row.append("")
            calendar_data.append(row)
        
        calendar_df = pd.DataFrame(calendar_data, columns=['S', 'M', 'T', 'W', 'T', 'F', 'S'])
        st.dataframe(calendar_df, use_container_width=True, hide_index=True)

def calendar_section():
    st.markdown('<div class="main-header"><h1>📅 AI Smart Calendar</h1></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📅 AI Smart Calendar")
        current_date = datetime.now()
        
        # Calendar navigation
        col_prev, col_month, col_next = st.columns([1, 2, 1])
        with col_prev:
            if st.button("‹ Previous"):
                st.rerun()
        with col_month:
            st.markdown(f"### {current_date.strftime('%B %Y')}")
        with col_next:
            if st.button("Next ›"):
                st.rerun()
        
        # Calendar grid
        st.markdown("#### Calendar View")
        calendar_data = []
        for i in range(6):  # 6 weeks
            row = []
            for j in range(7):  # 7 days
                day_num = i * 7 + j + 1
                if day_num <= 31:
                    row.append(day_num)
                else:
                    row.append("")
            calendar_data.append(row)
        
        calendar_df = pd.DataFrame(calendar_data, columns=['S', 'M', 'T', 'W', 'T', 'F', 'S'])
        st.dataframe(calendar_df, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("### 📋 Today's Schedule")
        schedule = [
            {"time": "10:00 AM", "task": "System Fundamentals"},
            {"time": "01:00 PM", "task": "Application Making"},
            {"time": "07:00 PM", "task": "Rizal History"},
            {"time": "09:00 PM", "task": "Review & Planning"}
        ]
        
        for item in schedule:
            st.write(f"**{item['time']}** - {item['task']}")
            st.divider()

def timer_section():
    st.markdown('<div class="main-header"><h1>⏱️ Focus Timer</h1></div>', unsafe_allow_html=True)
    
    st.markdown('<div class="quote-box">Focus now, succeed later!</div>', unsafe_allow_html=True)
    
    # Timer display
    minutes = st.session_state.timer_time // 60
    seconds = st.session_state.timer_time % 60
    timer_display = f"{minutes:02d}:{seconds:02d}"
    st.markdown(f'<div class="timer-display">{timer_display}</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", type="primary", use_container_width=True):
            if not st.session_state.timer_running:
                st.session_state.timer_running = True
                st.session_state.timer_start_time = time.time()
                st.rerun()
    
    with col2:
        if st.button("Pause", use_container_width=True):
            if st.session_state.timer_running:
                st.session_state.timer_running = False
                st.rerun()
    
    with col3:
        if st.button("Reset", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    # Timer logic
    if st.session_state.timer_running:
        if st.session_state.timer_time > 0:
            time.sleep(1)
            st.session_state.timer_time -= 1
            st.rerun()
        else:
            st.session_state.timer_running = False
            st.success("🎉 Focus session completed!")
            st.balloons()

def motivation_section():
    st.markdown('<div class="main-header"><h1>💪 Motivation Zone</h1></div>', unsafe_allow_html=True)
    
    deadlines, study_history, weekly_hours, quotes = get_sample_data()
    
    # Daily Quote
    random_quote = random.choice(quotes)
    st.markdown(f'<div class="quote-box">"{random_quote}"</div>', unsafe_allow_html=True)
    st.markdown("**Daily Quote of the Day**")
    
    # Streak Motivation
    st.markdown('<div class="motivation-card"><h2>Day 3 Streak - Keep going! 🔥</h2><p>You\'re building amazing habits!</p></div>', unsafe_allow_html=True)
    
    # Statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="stat-card"><h2 style="color: #667eea; font-size: 32px;">2</h2><p>Tasks Completed</p></div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="stat-card"><h2 style="color: #667eea; font-size: 32px;">9</h2><p>Total Study Time</p></div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="stat-card"><h2 style="color: #667eea; font-size: 32px;">87%</h2><p>Focus Rate</p></div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="stat-card"><h2 style="color: #667eea; font-size: 32px;">12</h2><p>Goals Achieved</p></div>', unsafe_allow_html=True)

def main():
    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; margin-bottom: 30px;">
            <h1 style="color: #667eea; margin: 0;">TT</h1>
            <h2 style="margin: 0;">Task Tackler</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Streak Card
        st.markdown("""
        <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); 
                    color: white; padding: 20px; border-radius: 15px; text-align: center; margin: 20px 0;">
            <div style="font-size: 14px; opacity: 0.9;">Current Streak</div>
            <div style="font-size: 32px; font-weight: bold;">3 Days</div>
            <div style="font-size: 24px;">🔥</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        st.markdown("### Main Menu")
        
        if st.button("📊 Dashboard", use_container_width=True):
            st.session_state.current_page = "dashboard"
            st.rerun()
        
        if st.button("📅 AI Smart Calendar", use_container_width=True):
            st.session_state.current_page = "calendar"
            st.rerun()
        
        if st.button("⏱️ Focus Timer", use_container_width=True):
            st.session_state.current_page = "timer"
            st.rerun()
        
        if st.button("💪 Motivation Zone", use_container_width=True):
            st.session_state.current_page = "motivation"
            st.rerun()
        
        # User Profile
        st.markdown("---")
        st.markdown("**👤 Jastine Mae Siega**")
    
    # Initialize current page
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "dashboard"
    
    # Main content based on selected page
    if st.session_state.current_page == "dashboard":
        dashboard_section()
    elif st.session_state.current_page == "calendar":
        calendar_section()
    elif st.session_state.current_page == "timer":
        timer_section()
    elif st.session_state.current_page == "motivation":
        motivation_section()

if __name__ == "__main__":
    main()
