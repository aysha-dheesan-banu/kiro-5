import streamlit as st
import json
import random
from datetime import datetime
from typing import Dict, Any
import plotly.graph_objects as go
import pandas as pd

# Configure page
st.set_page_config(
    page_title="VIBECHECK - Social Intelligence Engine",
    page_icon="🎭",
    layout="wide"
)

# Place templates
PLACE_TEMPLATES = {
    "Universal Place": {
        "identity": "General social environment with basic social rules",
        "age_info": "👥 All Ages",
        "key_players": ["Regulars", "Newcomers", "Observers"],
        "unwritten_rules": [
            "Respect the natural rhythm of the place",
            "Acknowledge existing hierarchies",
            "Use attention economy wisely"
        ]
    },
    "Corporate Office": {
        "identity": "Professional workspace with formal hierarchies",
        "age_info": "💼 Ages 22-65",
        "key_players": ["Management", "Team Leads", "Employees"],
        "unwritten_rules": [
            "Meeting etiquette: speak when recognized",
            "Email hierarchy: CC appropriately",
            "Deadline respect is crucial"
        ]
    },
    "Creative Community": {
        "identity": "Artistic environment valuing authenticity",
        "age_info": "🎨 Ages 16-80",
        "key_players": ["Artists", "Curators", "Critics"],
        "unwritten_rules": [
            "Authenticity over commercial appeal",
            "Always credit influences",
            "Support others' creative process"
        ]
    }
}

# Initialize session state
if 'current_place' not in st.session_state:
    st.session_state.current_place = "Universal Place"
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []
if 'custom_places' not in st.session_state:
    st.session_state.custom_places = {}

def calculate_risk_score(intent: str, context: str) -> int:
    """Calculate risk score"""
    score = 0
    intent_lower = intent.lower()
    context_lower = context.lower()
    
    # High risk words
    high_risk = ["challenge", "confront", "disrupt", "interrupt", "criticize"]
    medium_risk = ["suggest", "propose", "ask", "share", "introduce"]
    low_risk = ["listen", "observe", "follow", "agree", "support"]
    
    for word in high_risk:
        if word in intent_lower:
            score += 25
    
    for word in medium_risk:
        if word in intent_lower:
            score += 15
            
    for word in low_risk:
        if word in intent_lower:
            score -= 10
    
    # Context modifiers
    if "busy" in context_lower or "peak" in context_lower:
        score += 20
    if "newcomer" in context_lower:
        score += 15
    if "quiet" in context_lower:
        score -= 15
    
    return max(0, min(score, 100))

def analyze_intent(intent: str, context: str, place_data: Dict) -> Dict:
    """Main analysis function"""
    risk_score = calculate_risk_score(intent, context)
    
    # Determine verdict
    if risk_score >= 70:
        verdict = "🔴 HIGH RISK"
        vibe = "Feels like walking into a minefield"
        advice = "Wait for better timing or build relationships first"
    elif risk_score >= 40:
        verdict = "🟡 MEDIUM RISK"
        vibe = "Feels like walking on thin ice"
        advice = "Proceed carefully and read the room"
    else:
        verdict = "🟢 LOW RISK"
        vibe = "Feels naturally aligned"
        advice = "Go ahead with normal awareness"
    
    rule = random.choice(place_data.get("unwritten_rules", ["Be socially aware"]))
    
    return {
        "risk_score": risk_score,
        "verdict": verdict,
        "vibe": vibe,
        "rule": rule,
        "advice": advice
    }

def create_risk_gauge(risk_score: int):
    """Create risk gauge"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = risk_score,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Risk Level"},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 39], 'color': "lightgreen"},
                {'range': [40, 69], 'color': "yellow"},
                {'range': [70, 100], 'color': "red"}
            ]
        }
    ))
    fig.update_layout(height=300)
    return fig

# CSS Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.main-header {
    font-size: 3rem;
    font-weight: 700;
    text-align: center;
    background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1, #feca57);
    background-size: 400% 400%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: rainbow 3s ease-in-out infinite;
    margin-bottom: 1rem;
}

@keyframes rainbow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.subtitle {
    text-align: center;
    font-size: 1.2rem;
    color: #667eea;
    font-weight: 600;
    margin-bottom: 2rem;
}

.card {
    background: linear-gradient(135deg, #667eea, #764ba2);
    padding: 1.5rem;
    border-radius: 20px;
    margin: 1rem 0;
    color: white;
    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
}

.result-card {
    background: linear-gradient(135deg, #4ecdc4, #44a08d);
    padding: 2rem;
    border-radius: 20px;
    margin: 1rem 0;
    color: white;
    box-shadow: 0 10px 30px rgba(78, 205, 196, 0.3);
}

.stButton > button {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    color: white !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 0.75rem 2rem !important;
    font-weight: 600 !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.5) !important;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🎭 VIBECHECK</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">🌈 Know Before You Go</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("# 🌍 Place Context")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Place selection
    available_places = list(PLACE_TEMPLATES.keys()) + list(st.session_state.custom_places.keys())
    selected_place = st.selectbox("🎯 Select Place", available_places)
    
    if selected_place != st.session_state.current_place:
        st.session_state.current_place = selected_place
        st.rerun()
    
    # Current place info
    if selected_place in PLACE_TEMPLATES:
        place_data = PLACE_TEMPLATES[selected_place]
    else:
        place_data = st.session_state.custom_places.get(selected_place, PLACE_TEMPLATES["Universal Place"])
    
    st.info(f"**Identity:** {place_data['identity']}")
    st.info(f"**Age Group:** {place_data['age_info']}")

# Main interface
tab1, tab2, tab3 = st.tabs(["🎯 Analysis", "📊 Dashboard", "🛠️ Settings"])

with tab1:
    # Quick scenarios
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## ⚡ Quick Scenarios")
    
    col1, col2, col3 = st.columns(3)
    
    scenarios = [
        ("🏢 Challenge Boss", "Challenge authority in meeting"),
        ("💡 New Idea", "Introduce controversial idea"),
        ("🆘 Ask Help", "Ask for help as newcomer"),
        ("📢 Announce", "Make public announcement"),
        ("💬 Give Feedback", "Give unsolicited feedback"),
        ("🚫 Interrupt", "Interrupt ongoing conversation")
    ]
    
    for i, (btn_text, intent_text) in enumerate(scenarios):
        col = [col1, col2, col3][i % 3]
        if col.button(btn_text, key=f"btn_{i}"):
            st.session_state.selected_intent = intent_text
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Main input
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown("### 📝 What do you want to do?")
        user_intent = st.text_area(
            "",
            value=st.session_state.get('selected_intent', ''),
            placeholder="Describe your action...",
            height=100,
            label_visibility="collapsed"
        )
        
        col_a, col_b = st.columns(2)
        with col_a:
            timing = st.selectbox("🕐 When?", ["Normal time", "Peak busy", "Quiet period"])
        with col_b:
            role = st.selectbox("👤 You are?", ["Regular member", "Newcomer", "Authority"])
        
        context = f"{timing}, as {role.lower()}"
        
        if st.button("🧠 VIBECHECK", type="primary", use_container_width=True):
            if user_intent.strip():
                result = analyze_intent(user_intent, context, place_data)
                
                # Store in history
                st.session_state.analysis_history.append({
                    'timestamp': datetime.now().isoformat(),
                    'intent': user_intent,
                    'context': context,
                    'place': selected_place,
                    'risk_score': result['risk_score'],
                    'verdict': result['verdict']
                })
                
                st.session_state.last_result = result
                st.rerun()
            else:
                st.warning("Please enter your intent")
    
    with col_right:
        if 'last_result' in st.session_state:
            result = st.session_state.last_result
            st.plotly_chart(create_risk_gauge(result['risk_score']), use_container_width=True)
            
            if result['risk_score'] >= 70:
                st.error(f"Risk: {result['risk_score']}/100")
            elif result['risk_score'] >= 40:
                st.warning(f"Risk: {result['risk_score']}/100")
            else:
                st.success(f"Risk: {result['risk_score']}/100")

# Display results
if 'last_result' in st.session_state:
    result = st.session_state.last_result
    
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    
    if result['risk_score'] >= 70:
        st.markdown("## 🔴 HIGH RISK DETECTED")
    elif result['risk_score'] >= 40:
        st.markdown("## 🟡 PROCEED WITH CAUTION")
    else:
        st.markdown("## 🟢 LOOKS GOOD TO GO")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        **🎭 Vibe:** {result['vibe']}
        
        **📜 Key Rule:** {result['rule']}
        
        **💡 Advice:** {result['advice']}
        """)
    
    with col2:
        st.markdown("### 🎯 Smart Moves:")
        if result['risk_score'] >= 70:
            st.markdown("• Wait for better timing")
            st.markdown("• Build relationships first")
            st.markdown("• Get permission/advice")
        elif result['risk_score'] >= 40:
            st.markdown("• Test waters carefully")
            st.markdown("• Find an ally")
            st.markdown("• Choose right moment")
        else:
            st.markdown("• Go ahead confidently")
            st.markdown("• Maximize positive impact")
            st.markdown("• Follow up for feedback")
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.header("📊 VIBECHECK Dashboard")
    
    if st.session_state.analysis_history:
        df = pd.DataFrame(st.session_state.analysis_history)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Checks", len(df))
            avg_risk = df['risk_score'].mean()
            st.metric("Average Risk", f"{avg_risk:.1f}")
        
        with col2:
            high_risk_count = len(df[df['risk_score'] >= 70])
            st.metric("High Risk Actions", high_risk_count)
            
        # Recent analyses
        st.subheader("Recent VIBECHECK Results")
        recent = df.tail(5)[['intent', 'risk_score', 'verdict']].copy()
        st.dataframe(recent, use_container_width=True)
    else:
        st.info("No VIBECHECK analyses yet. Try the Analysis tab!")

with tab3:
    st.header("🛠️ VIBECHECK Settings")
    
    # Custom place creator
    st.subheader("Create Custom Place")
    
    with st.expander("🏗️ Build New Place"):
        name = st.text_input("Place Name")
        identity = st.text_area("Place Identity")
        age_info = st.text_input("Age Group")
        
        if st.button("Create Place") and name and identity:
            st.session_state.custom_places[name] = {
                "identity": identity,
                "age_info": age_info or "All Ages",
                "key_players": ["Members"],
                "unwritten_rules": ["Be respectful", "Follow social norms"]
            }
            st.success(f"Created '{name}'!")
            st.rerun()
    
    # Data management
    st.subheader("Data Management")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Clear History"):
            st.session_state.analysis_history = []
            st.success("History cleared!")
            st.rerun()
    
    with col2:
        if st.button("Reset All"):
            st.session_state.analysis_history = []
            st.session_state.custom_places = {}
            st.session_state.current_place = "Universal Place"
            st.success("All data reset!")
            st.rerun()