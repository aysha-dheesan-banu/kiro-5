import streamlit as st
import json
import time
import random
from datetime import datetime
from typing import Dict, Any, List
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw, ImageFont
import io
import numpy as np

# Configure Streamlit page
st.set_page_config(
    page_title="LOCAL.LOGIC - Advanced Place Reasoning Engine",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Embedded place contexts - no external files needed
PLACE_TEMPLATES = {
    "Universal Place": {
        "identity": "A structured social environment with established rhythms, hierarchies, and behavioral expectations",
        "age_info": "👥 All Ages - Universal social dynamics",
        "key_players": ["Regulars", "Gatekeepers", "Newcomers", "Observers"],
        "unwritten_rules": [
            "Rhythm Respect: Actions must align with the place's natural tempo",
            "Hierarchy Acknowledgment: Status differences exist and must be navigated carefully",
            "Attention Economy: Public actions consume collective attention - use sparingly",
            "Context Sensitivity: What works in one moment may fail catastrophically in another",
            "Social Debt: Every interaction creates obligations that must be balanced",
            "Disruption Tolerance: Places have limited capacity for unexpected events"
        ],
        "time_patterns": ["Peak Hours", "Transition Windows", "Recovery Periods", "Ritual Moments"],
        "communication_norms": ["Signal Clarity", "Volume Matching", "Channel Respect", "Timing Precision"],
        "risk_patterns": ["Visibility Amplification", "Context Collapse", "Timing Misalignment", "Status Confusion"]
    },
    "Corporate Office": {
        "identity": "Professional workspace with formal hierarchies and productivity-focused culture",
        "age_info": "💼 Ages 22-65 - Professional workplace",
        "key_players": ["Senior Management", "Middle Managers", "Team Leads", "Individual Contributors", "Support Staff"],
        "unwritten_rules": [
            "Meeting Etiquette: Speak when recognized, prepare beforehand",
            "Email Hierarchy: CC appropriately, respond within expected timeframes",
            "Visibility Balance: Be seen working but don't overshadow superiors",
            "Lunch Politics: Informal conversations carry formal weight",
            "Deadline Respect: Missing commitments affects team credibility",
            "Innovation Timing: New ideas need proper channels and timing"
        ],
        "time_patterns": ["Morning Rush", "Meeting Blocks", "Lunch Hour", "End-of-Day Crunch"],
        "communication_norms": ["Professional Tone", "Clear Action Items", "Appropriate Channels", "Response Timing"],
        "risk_patterns": ["Public Criticism", "Hierarchy Bypass", "Deadline Miss", "Political Misstep"]
    },
    "Creative Community": {
        "identity": "Artistic environment valuing originality, collaboration, and authentic expression",
        "age_info": "🎨 Ages 16-80 - Creative and artistic community",
        "key_players": ["Established Artists", "Emerging Creators", "Curators", "Patrons", "Critics"],
        "unwritten_rules": [
            "Authenticity First: Genuine expression valued over commercial appeal",
            "Credit Culture: Always acknowledge influences and collaborations",
            "Critique Etiquette: Constructive feedback expected, harsh judgment avoided",
            "Support Network: Help others succeed, success is communal",
            "Process Respect: Understand that creative work takes time",
            "Trend Awareness: Know what's current but don't chase blindly"
        ],
        "time_patterns": ["Creative Flow Hours", "Critique Sessions", "Exhibition Periods", "Networking Events"],
        "communication_norms": ["Expressive Language", "Visual Communication", "Story Sharing", "Emotional Honesty"],
        "risk_patterns": ["Authenticity Questions", "Credit Disputes", "Creative Blocks", "Commercial Pressure"]
    }
}

# Initialize session state
if 'current_place' not in st.session_state:
    st.session_state.current_place = "Universal Place"
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []
if 'custom_places' not in st.session_state:
    st.session_state.custom_places = {}
if 'risk_score' not in st.session_state:
    st.session_state.risk_score = 0

def get_current_place_context() -> Dict[str, Any]:
    """Get the current place context"""
    if st.session_state.current_place in PLACE_TEMPLATES:
        return PLACE_TEMPLATES[st.session_state.current_place]
    elif st.session_state.current_place in st.session_state.custom_places:
        return st.session_state.custom_places[st.session_state.current_place]
    else:
        return PLACE_TEMPLATES["Universal Place"]

def calculate_risk_score(intent: str, context: str, place_data: Dict) -> int:
    """Calculate risk score based on intent and place context"""
    score = 0
    intent_lower = intent.lower()
    context_lower = context.lower()
    
    # High risk keywords
    high_risk = ["challenge", "confront", "disrupt", "interrupt", "criticize", "oppose"]
    medium_risk = ["suggest", "propose", "ask", "share", "introduce", "change"]
    low_risk = ["listen", "observe", "follow", "agree", "support", "help"]
    
    # Calculate base score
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
    if "authority" in context_lower:
        score -= 10
    if "quiet" in context_lower:
        score -= 15
    
    return max(0, min(score, 100))

def generate_advanced_reasoning(intent: str, context: str, place_data: Dict) -> Dict[str, str]:
    """Generate sophisticated reasoning based on place context"""
    
    risk_score = calculate_risk_score(intent, context, place_data)
    st.session_state.risk_score = risk_score
    
    # Determine verdict and vibe based on risk score
    if risk_score >= 70:
        verdict = "🔴 HIGH RISK"
        vibe_options = [
            "Feels like walking into a minefield",
            "Feels like challenging the boss publicly",
            "Feels like breaking an unspoken rule"
        ]
    elif risk_score >= 40:
        verdict = "🟡 MEDIUM RISK"
        vibe_options = [
            "Feels like walking on thin ice",
            "Feels like threading a needle",
            "Feels cautiously optimistic"
        ]
    else:
        verdict = "🟢 LOW RISK"
        vibe_options = [
            "Feels naturally aligned",
            "Feels like swimming with the current",
            "Feels comfortable and appropriate"
        ]
    
    vibe = random.choice(vibe_options)
    
    # Generate context-specific reasoning
    rules = place_data.get("unwritten_rules", [])
    relevant_rule = random.choice(rules) if rules else "Be aware of social dynamics"
    
    # Generate actionable advice
    if risk_score >= 70:
        better_move = "Wait for better timing or build relationships first"
        misstep = "Could damage your reputation or create lasting tension"
    elif risk_score >= 40:
        better_move = "Proceed carefully and read the room first"
        misstep = "Might be misunderstood or poorly timed"
    else:
        better_move = "Go ahead with normal social awareness"
        misstep = "Minimal risk if executed thoughtfully"
    
    return {
        "vibe": vibe,
        "verdict": verdict,
        "invisible_rule": relevant_rule,
        "misstep": misstep,
        "better_move": better_move,
        "risk_score": risk_score
    }

def create_realistic_place_image(result: Dict, place_data: Dict, intent: str) -> Image.Image:
    """Create a realistic image of the actual place being suggested"""
    
    # Create figure and axis
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    
    # Risk level colors for overlay
    risk_score = result['risk_score']
    if risk_score >= 70:
        risk_color = '#ff4757'
        overlay_alpha = 0.3
    elif risk_score >= 40:
        risk_color = '#ffa502'
        overlay_alpha = 0.2
    else:
        risk_color = '#2ed573'
        overlay_alpha = 0.1
    
    # Determine place type and create realistic scene
    place_name = place_data.get('identity', '').lower()
    
    if 'office' in place_name or 'professional' in place_name:
        create_corporate_office_scene(ax)
        place_title = "Corporate Office Environment"
    elif 'creative' in place_name or 'artistic' in place_name:
        create_creative_community_scene(ax)
        place_title = "Creative Community Space"
    else:
        create_universal_place_scene(ax)
        place_title = "Universal Social Environment"
    
    # Add risk overlay
    risk_overlay = patches.Rectangle((0, 0), 12, 8, linewidth=0, 
                                   facecolor=risk_color, alpha=overlay_alpha)
    ax.add_patch(risk_overlay)
    
    # Add title and analysis info
    ax.text(6, 7.5, place_title, fontsize=18, ha='center', va='center', 
            weight='bold', color='#2c3e50')
    ax.text(6, 7, f"Analysis: {result['verdict']} (Risk: {risk_score}/100)", 
            fontsize=14, ha='center', va='center', color=risk_color, weight='bold')
    ax.text(6, 0.5, f"Intent: {intent}", fontsize=12, ha='center', va='center', 
            style='italic', color='#34495e')
    
    plt.tight_layout()
    
    # Convert to PIL Image
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=200, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    buf.seek(0)
    img = Image.open(buf)
    plt.close()
    
    return img

def create_corporate_office_scene(ax):
    """Create a realistic corporate office scene"""
    
    # Office floor
    floor = patches.Rectangle((0, 0), 12, 2, facecolor='#ecf0f1', edgecolor='none')
    ax.add_patch(floor)
    
    # Conference table (large oval)
    table = patches.Ellipse((6, 4), 6, 2, facecolor='#8b4513', edgecolor='#654321', linewidth=2)
    ax.add_patch(table)
    
    # Office chairs around table
    chair_positions = [(3.5, 4), (4.5, 5), (6, 5.5), (7.5, 5), (8.5, 4), 
                      (8.5, 3), (7.5, 2.5), (6, 2.5), (4.5, 2.5), (3.5, 3)]
    
    for x, y in chair_positions:
        # Chair back
        chair_back = patches.Rectangle((x-0.2, y-0.1), 0.4, 0.6, 
                                     facecolor='#2c3e50', edgecolor='black')
        ax.add_patch(chair_back)
        # Chair seat
        chair_seat = patches.Circle((x, y-0.3), 0.25, facecolor='#34495e', edgecolor='black')
        ax.add_patch(chair_seat)
    
    # Whiteboard on wall
    whiteboard = patches.Rectangle((1, 6), 4, 1.5, facecolor='white', 
                                 edgecolor='#bdc3c7', linewidth=3)
    ax.add_patch(whiteboard)
    
    # Projector screen
    screen = patches.Rectangle((7, 6), 4, 1.5, facecolor='#f8f9fa', 
                             edgecolor='#495057', linewidth=2)
    ax.add_patch(screen)
    
    # Office windows
    for i in range(3):
        window = patches.Rectangle((0.2 + i*4, 5.5), 1.5, 2, facecolor='#87ceeb', 
                                 edgecolor='#2c3e50', linewidth=2, alpha=0.7)
        ax.add_patch(window)
        # Window frames
        ax.plot([0.2 + i*4 + 0.75, 0.2 + i*4 + 0.75], [5.5, 7.5], 'k-', linewidth=1)
        ax.plot([0.2 + i*4, 0.2 + i*4 + 1.5], [6.5, 6.5], 'k-', linewidth=1)
    
    # Office plants
    plant1 = patches.Circle((1, 2), 0.3, facecolor='#27ae60', alpha=0.8)
    ax.add_patch(plant1)
    plant2 = patches.Circle((11, 2), 0.3, facecolor='#27ae60', alpha=0.8)
    ax.add_patch(plant2)

def create_creative_community_scene(ax):
    """Create a realistic creative community/art studio scene"""
    
    # Wooden floor
    for i in range(12):
        floor_plank = patches.Rectangle((i, 0), 1, 2, facecolor='#deb887', 
                                      edgecolor='#8b7355', linewidth=1)
        ax.add_patch(floor_plank)
    
    # Art easels
    easel_positions = [(2, 3), (5, 4), (8, 3), (10, 4)]
    for x, y in easel_positions:
        # Easel legs
        ax.plot([x-0.3, x+0.3], [y-1, y+1], 'brown', linewidth=4)
        ax.plot([x-0.2, x+0.2], [y-0.5, y+0.5], 'brown', linewidth=4)
        # Canvas
        canvas = patches.Rectangle((x-0.4, y), 0.8, 1, facecolor='white', 
                                 edgecolor='#8b4513', linewidth=2)
        ax.add_patch(canvas)
        # Random art on canvas
        art_colors = ['#e74c3c', '#3498db', '#f39c12', '#9b59b6']
        for i in range(3):
            art_spot = patches.Circle((x + random.uniform(-0.3, 0.3), 
                                     y + random.uniform(0.1, 0.9)), 
                                    random.uniform(0.05, 0.15), 
                                    facecolor=random.choice(art_colors), alpha=0.7)
            ax.add_patch(art_spot)
    
    # Art supply tables
    table1 = patches.Rectangle((1, 5), 2, 1, facecolor='#8b4513', edgecolor='#654321')
    ax.add_patch(table1)
    table2 = patches.Rectangle((9, 5), 2, 1, facecolor='#8b4513', edgecolor='#654321')
    ax.add_patch(table2)
    
    # Paint palettes on tables
    palette1 = patches.Circle((2, 5.5), 0.3, facecolor='white', edgecolor='black')
    ax.add_patch(palette1)
    palette2 = patches.Circle((10, 5.5), 0.3, facecolor='white', edgecolor='black')
    ax.add_patch(palette2)
    
    # Paint spots on palettes
    paint_colors = ['#e74c3c', '#3498db', '#f1c40f', '#27ae60', '#9b59b6']
    for palette_x in [2, 10]:
        for i, color in enumerate(paint_colors):
            angle = i * 72 * np.pi / 180
            spot_x = palette_x + 0.2 * np.cos(angle)
            spot_y = 5.5 + 0.2 * np.sin(angle)
            paint_spot = patches.Circle((spot_x, spot_y), 0.05, facecolor=color)
            ax.add_patch(paint_spot)
    
    # Gallery wall with artwork
    for i in range(4):
        frame = patches.Rectangle((1 + i*2.5, 6.5), 1.5, 1, facecolor='white', 
                                edgecolor='#8b4513', linewidth=3)
        ax.add_patch(frame)
        # Abstract art in frames
        for j in range(5):
            art_element = patches.Circle((1.75 + i*2.5 + random.uniform(-0.5, 0.5), 
                                       7 + random.uniform(-0.3, 0.3)), 
                                       random.uniform(0.05, 0.1), 
                                       facecolor=random.choice(paint_colors), alpha=0.8)
            ax.add_patch(art_element)
    
    # Hanging lights
    for i in range(3):
        light_x = 2 + i*4
        ax.plot([light_x, light_x], [7.5, 7.8], 'black', linewidth=2)
        light = patches.Circle((light_x, 7.3), 0.2, facecolor='#f1c40f', 
                             edgecolor='black', alpha=0.8)
        ax.add_patch(light)

def create_universal_place_scene(ax):
    """Create a universal social environment scene"""
    
    # Ground/floor
    ground = patches.Rectangle((0, 0), 12, 3, facecolor='#95a5a6', edgecolor='none')
    ax.add_patch(ground)
    
    # Central gathering area (circular)
    center_area = patches.Circle((6, 4), 2.5, facecolor='#ecf0f1', 
                               edgecolor='#bdc3c7', linewidth=2)
    ax.add_patch(center_area)
    
    # Seating arrangements around center
    seat_positions = [(4, 4), (8, 4), (6, 2), (6, 6), (4.5, 2.5), (7.5, 2.5), 
                     (4.5, 5.5), (7.5, 5.5)]
    
    for x, y in seat_positions:
        seat = patches.Circle((x, y), 0.3, facecolor='#3498db', edgecolor='#2980b9')
        ax.add_patch(seat)
    
    # Pathways
    path1 = patches.Rectangle((0, 3.5), 12, 1, facecolor='#7f8c8d', alpha=0.5)
    ax.add_patch(path1)
    path2 = patches.Rectangle((5.5, 0), 1, 8, facecolor='#7f8c8d', alpha=0.5)
    ax.add_patch(path2)
    
    # Information boards/signs
    board1 = patches.Rectangle((1, 6), 2, 1.5, facecolor='#34495e', edgecolor='white')
    ax.add_patch(board1)
    board2 = patches.Rectangle((9, 6), 2, 1.5, facecolor='#34495e', edgecolor='white')
    ax.add_patch(board2)
    
    # Trees/natural elements
    tree_positions = [(2, 1.5), (10, 1.5), (1, 4), (11, 4)]
    for x, y in tree_positions:
        # Tree trunk
        trunk = patches.Rectangle((x-0.1, y-0.5), 0.2, 1, facecolor='#8b4513')
        ax.add_patch(trunk)
        # Tree crown
        crown = patches.Circle((x, y+0.3), 0.4, facecolor='#27ae60', alpha=0.8)
        ax.add_patch(crown)
    
    # People gathering areas (represented as small groups)
    group_positions = [(3, 5), (9, 3), (2, 2), (10, 6)]
    for x, y in group_positions:
        for i in range(3):
            person_x = x + random.uniform(-0.3, 0.3)
            person_y = y + random.uniform(-0.2, 0.2)
            person = patches.Circle((person_x, person_y), 0.1, 
                                  facecolor='#e67e22', alpha=0.7)
            ax.add_patch(person)

def generate_suggestions_and_image(intent: str, context: str, place_data: Dict, result: Dict) -> Dict[str, Any]:
    """Generate 3 clear suggestions and create visual elements"""
    
    risk_score = result['risk_score']
    
    # Generate 3 specific suggestions based on the analysis
    if risk_score >= 70:
        suggestions = [
            "🛑 **Wait for Better Timing**: Try this during quieter periods when there's less pressure",
            "👥 **Build Relationships First**: Connect with key people before taking this action",
            "🔄 **Reframe Your Approach**: Consider asking for advice or permission first"
        ]
    elif risk_score >= 40:
        suggestions = [
            "⏰ **Choose Your Moment**: Wait for a more flexible time when rules are relaxed",
            "🎯 **Start Small**: Test the waters with a smaller version of this action first",
            "🤝 **Get Support**: Find an ally to back your action"
        ]
    else:
        suggestions = [
            "✅ **Go Ahead Confidently**: Your action aligns well with this environment",
            "📈 **Maximize Impact**: Consider timing for maximum positive visibility",
            "🔄 **Follow Up**: Check in with others for feedback after your action"
        ]
    
    # Create the place image
    generated_image = create_realistic_place_image(result, place_data, intent)
    
    # Visual elements for UI
    risk_color = "#ff4757" if risk_score >= 70 else "#ffa502" if risk_score >= 40 else "#2ed573"
    place_type = place_data.get('identity', '').lower()
    place_emoji = "🏢" if "office" in place_type else "🎨" if "creative" in place_type else "🌍"
    mood_emoji = "😰" if risk_score >= 70 else "🤔" if risk_score >= 40 else "😊"
    
    return {
        "suggestions": suggestions,
        "generated_image": generated_image,
        "visual_elements": {
            "risk_color": risk_color,
            "place_emoji": place_emoji,
            "mood_emoji": mood_emoji
        }
    }



def create_risk_gauge(risk_score: int):
    """Create a risk gauge visualization"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = risk_score,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Risk Level"},
        delta = {'reference': 50},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 30], 'color': "lightgreen"},
                {'range': [30, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(height=300)
    return fig

def create_analysis_timeline():
    """Create timeline of analysis history"""
    if not st.session_state.analysis_history:
        return None
    
    df = pd.DataFrame(st.session_state.analysis_history)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    fig = px.scatter(df, x='timestamp', y='risk_score', 
                     color='verdict', size='risk_score',
                     hover_data=['intent'],
                     title="Analysis History Timeline")
    
    fig.update_layout(height=400)
    return fig

def main():
    # Enhanced colorful CSS styling
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Global font styling */
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main header with rainbow gradient */
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4, #feca57, #ff9ff3, #54a0ff);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: rainbow 3s ease-in-out infinite;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        letter-spacing: -1px;
    }
    
    @keyframes rainbow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Colorful subtitle */
    .subtitle {
        text-align: center;
        font-size: 1.3rem;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 600;
        margin-bottom: 2rem;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    
    /* Risk level colors */
    .risk-high { 
        background: linear-gradient(135deg, #ff4757, #ff3838);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    .risk-medium { 
        background: linear-gradient(135deg, #ffa502, #ff6348);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    .risk-low { 
        background: linear-gradient(135deg, #2ed573, #1e90ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    
    /* Enhanced analysis result box */
    .analysis-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        margin: 2rem 0;
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.3);
        color: white;
        border: 2px solid rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
    }
    
    .analysis-box h3 {
        color: #ffffff !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
        margin-bottom: 1rem;
    }
    
    /* Colorful cards with glassmorphism */
    .feature-card {
        background: linear-gradient(135deg, #667eea, #764ba2);
        padding: 1.5rem;
        border-radius: 20px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        border: 1px solid rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4);
    }
    
    .example-card {
        background: linear-gradient(135deg, #4ecdc4, #44a08d);
        padding: 1.5rem;
        border-radius: 20px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 10px 30px rgba(78, 205, 196, 0.3);
        border: 1px solid rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease;
    }
    
    .example-card:hover {
        transform: translateY(-3px);
    }
    
    .input-card {
        background: linear-gradient(135deg, #ffeaa7, #fab1a0);
        padding: 1.5rem;
        border-radius: 20px;
        margin: 1rem 0;
        color: #2d3436;
        box-shadow: 0 10px 30px rgba(255, 234, 167, 0.4);
        border: 1px solid rgba(255,255,255,0.3);
        backdrop-filter: blur(10px);
    }
    
    .output-card {
        background: linear-gradient(135deg, #fd79a8, #e84393);
        padding: 1.5rem;
        border-radius: 20px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 10px 30px rgba(253, 121, 168, 0.4);
        border: 1px solid rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
    }
    
    /* Animated buttons with enhanced styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2) !important;
        color: white !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 600 !important;
        font-family: 'Poppins', sans-serif !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3) !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.5) !important;
        background: linear-gradient(135deg, #764ba2, #667eea) !important;
    }
    
    /* Enhanced sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%) !important;
    }
    
    /* Tab styling with glassmorphism */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(255,255,255,0.1);
        border-radius: 15px;
        padding: 5px;
        backdrop-filter: blur(10px);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #667eea, #764ba2) !important;
        color: white !important;
        border-radius: 15px !important;
        padding: 0.7rem 1.5rem !important;
        font-weight: 600 !important;
        font-family: 'Poppins', sans-serif !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        transition: all 0.3s ease !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4) !important;
    }
    
    /* Metrics styling */
    .metric-card {
        background: linear-gradient(135deg, #a8edea, #fed6e3);
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 8px 25px rgba(168, 237, 234, 0.3);
        border: 1px solid rgba(255,255,255,0.3);
        backdrop-filter: blur(10px);
    }
    
    /* Enhanced selectbox and input styling */
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.9) !important;
        border-radius: 15px !important;
        border: 2px solid rgba(102, 126, 234, 0.3) !important;
    }
    
    .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.9) !important;
        border-radius: 15px !important;
        border: 2px solid rgba(102, 126, 234, 0.3) !important;
        font-family: 'Poppins', sans-serif !important;
    }
    
    /* Success/Warning/Info messages with gradients */
    .stSuccess {
        background: linear-gradient(135deg, #2ed573, #1e90ff) !important;
        border-radius: 15px !important;
        border: none !important;
        color: white !important;
    }
    
    .stWarning {
        background: linear-gradient(135deg, #ffa502, #ff6348) !important;
        border-radius: 15px !important;
        border: none !important;
        color: white !important;
    }
    
    .stInfo {
        background: linear-gradient(135deg, #54a0ff, #2e86de) !important;
        border-radius: 15px !important;
        border: none !important;
        color: white !important;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1)) !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }
    
    /* Plotly chart container */
    .js-plotly-plot {
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<h1 class="main-header">🏛️ LOCAL.LOGIC</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">🌈 Advanced Place Reasoning Engine - Understand Social Dynamics Like Never Before! ✨</p>', unsafe_allow_html=True)
    
    # Colorful sidebar for place management
    with st.sidebar:
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown("# 🌍 Place Context")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Place selection with enhanced styling
        available_places = list(PLACE_TEMPLATES.keys()) + list(st.session_state.custom_places.keys())
        selected_place = st.selectbox(
            "🎯 Select Place Type",
            available_places,
            index=available_places.index(st.session_state.current_place) if st.session_state.current_place in available_places else 0
        )
        
        if selected_place != st.session_state.current_place:
            st.session_state.current_place = selected_place
            st.rerun()
        
        # Display current place info with styling and age information
        current_place = get_current_place_context()
        st.markdown('<div class="example-card">', unsafe_allow_html=True)
        st.markdown(f"**🏛️ Identity:** {current_place['identity']}")
        if 'age_info' in current_place:
            st.markdown(f"**👥 Age Group:** {current_place['age_info']}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        with st.expander("📋 Place Details", expanded=False):
            st.markdown("**👥 Key Players:**")
            for player in current_place["key_players"]:
                st.markdown(f"• {player}")
            
            st.markdown("**📜 Unwritten Rules:**")
            for rule in current_place["unwritten_rules"]:
                st.markdown(f"• {rule}")
        
        # Custom place creator with enhanced styling
        st.markdown('<div class="input-card">', unsafe_allow_html=True)
        st.markdown("# 🛠️ Create Custom Place")
        st.markdown('</div>', unsafe_allow_html=True)
        
        with st.expander("🏗️ Build New Place"):
            new_place_name = st.text_input("🏷️ Place Name")
            new_place_identity = st.text_area("🎭 Place Identity", height=100)
            new_place_age = st.text_input("👥 Age Group (e.g., 'Ages 18-25 - College students')")
            new_place_players = st.text_area("👥 Key Players (one per line)", height=100)
            new_place_rules = st.text_area("📜 Unwritten Rules (one per line)", height=150)
            
            if st.button("✨ Create Place", type="primary") and new_place_name and new_place_identity:
                st.session_state.custom_places[new_place_name] = {
                    "identity": new_place_identity,
                    "age_info": new_place_age if new_place_age else "👥 All Ages",
                    "key_players": new_place_players.split('\n') if new_place_players else [],
                    "unwritten_rules": new_place_rules.split('\n') if new_place_rules else [],
                    "time_patterns": ["Peak Hours", "Quiet Periods"],
                    "communication_norms": ["Context Appropriate"],
                    "risk_patterns": ["Misunderstanding", "Social Friction"]
                }
                st.success(f"🎉 Created '{new_place_name}'!")
                st.rerun()
    
    # Main interface with tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🎯 Analysis", "📚 How to Use", "📊 Risk Dashboard", "📈 History", "🔧 Advanced"])
    
    with tab1:
        # Main analysis interface with better layout
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown("# 🎯 Quick Analysis")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Quick scenario buttons in a grid
        st.markdown('<div class="example-card">', unsafe_allow_html=True)
        st.markdown("## ⚡ Try These Scenarios")
        
        col1, col2, col3 = st.columns(3)
        
        scenarios = [
            ("🏢 Challenge boss", "Challenge authority in a meeting"),
            ("💡 Share new idea", "Introduce a controversial idea"), 
            ("🆘 Ask for help", "Ask for help as a newcomer"),
            ("📢 Make announcement", "Make a public announcement"),
            ("💬 Give feedback", "Give unsolicited feedback"),
            ("🎆 Interrupt meeting", "Interrupt conversation to add opinion")
        ]
        
        for i, (button_text, intent_text) in enumerate(scenarios):
            col = [col1, col2, col3][i % 3]
            if col.button(button_text, key=f"scenario_{i}", use_container_width=True):
                st.session_state.selected_intent = intent_text
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Main input area
        col_left, col_right = st.columns([2, 1])
        
        with col_left:
            st.markdown('<div class="input-card">', unsafe_allow_html=True)
            st.markdown("### 📝 What do you want to do?")
            
            user_intent = st.text_area(
                "",
                value=st.session_state.get('selected_intent', ''),
                placeholder="Describe your intended action...",
                height=100,
                label_visibility="collapsed"
            )
            
            # Context selection
            col_a, col_b = st.columns(2)
            with col_a:
                timing = st.selectbox(
                    "🕰️ When?",
                    ["Normal time", "Peak busy time", "Quiet period", "During meeting"]
                )
            
            with col_b:
                role = st.selectbox(
                    "👤 You are?",
                    ["Regular member", "Newcomer", "Authority figure", "Observer"]
                )
            
            context = f"{timing}, as a {role.lower()}"
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Big analysis button
            if st.button("🧠 ANALYZE NOW", type="primary", use_container_width=True):
                if user_intent.strip():
                    with st.spinner("🔮 Analyzing..."):
                        current_place = get_current_place_context()
                        result = generate_advanced_reasoning(user_intent, context, current_place)
                        suggestions_data = generate_suggestions_and_image(user_intent, context, current_place, result)
                        
                        # Store results
                        st.session_state.analysis_history.append({
                            'timestamp': datetime.now().isoformat(),
                            'intent': user_intent,
                            'context': context,
                            'place': st.session_state.current_place,
                            'verdict': result['verdict'],
                            'risk_score': result['risk_score']
                        })
                        
                        st.session_state.last_result = result
                        st.session_state.last_suggestions = suggestions_data
                        st.rerun()
                else:
                    st.warning("⚠️ Please enter what you want to do")
        
        with col_right:
            # Risk gauge and current place info
            if 'last_result' in st.session_state:
                result = st.session_state.last_result
                st.plotly_chart(create_risk_gauge(result['risk_score']), use_container_width=True)
                
                # Verdict badge with better styling
                risk_score = result['risk_score']
                if risk_score >= 70:
                    st.markdown("### 🔴 HIGH RISK")
                    st.error(f"Risk Level: {risk_score}/100")
                elif risk_score >= 40:
                    st.markdown("### 🟡 MEDIUM RISK")
                    st.warning(f"Risk Level: {risk_score}/100")
                else:
                    st.markdown("### 🟢 LOW RISK")
                    st.success(f"Risk Level: {risk_score}/100")
            else:
                st.info("🎯 Run an analysis to see your risk level!")
    # Display analysis results with clean layout
    if 'last_result' in st.session_state and 'last_suggestions' in st.session_state:
        result = st.session_state.last_result
        suggestions_data = st.session_state.last_suggestions
        
        # Main result card
        st.markdown('<div class="analysis-box">', unsafe_allow_html=True)
        
        # Risk level header
        risk_score = result['risk_score']
        if risk_score >= 70:
            st.markdown("## 🔴 HIGH RISK DETECTED")
        elif risk_score >= 40:
            st.markdown("## 🟡 PROCEED WITH CAUTION")
        else:
            st.markdown("## 🟢 LOOKS GOOD TO GO")
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            st.markdown(f"""
            ### 🎭 How it feels:
            *{result['vibe']}*
            
            ### 📜 Key rule to remember:
            {result['invisible_rule']}
            
            ### 💡 What to do instead:
            {result['better_move']}
            """)
        
        with col2:
            st.markdown("### 🎯 Smart Moves:")
            for i, suggestion in enumerate(suggestions_data['suggestions'], 1):
                st.markdown(f"**{i}.** {suggestion}")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Show the place visualization
        if 'generated_image' in suggestions_data:
            st.markdown('<div class="input-card">', unsafe_allow_html=True)
            st.markdown("### 🎨 Place Visualization")
            st.image(suggestions_data['generated_image'], 
                    caption=f"Risk Analysis: {risk_score}/100",
                    use_column_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown("# 📚 How to Use LOCAL.LOGIC")
        st.markdown("### Your Complete Guide to Place-Based Reasoning")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # What is LOCAL.LOGIC section
        st.markdown('<div class="example-card">', unsafe_allow_html=True)
        st.markdown("""
        ## 🤔 What is LOCAL.LOGIC?
        
        LOCAL.LOGIC is like having a **cultural anthropologist in your pocket**! It analyzes social situations and predicts what might happen when you take specific actions in different environments.
        
        **Think of it as:**
        - 🧠 A social GPS that warns you about cultural "traffic jams"
        - 🔮 A crystal ball for understanding unwritten social rules
        - 🎭 A backstage pass to see how places really work
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Input section
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="input-card">', unsafe_allow_html=True)
            st.markdown("""
            ## 📝 What You Input
            
            ### 1. Your Intent (Required)
            **What you want to do:**
            - "Challenge my boss's decision in the meeting"
            - "Share my unfinished artwork for feedback"
            - "Ask a stranger for help on the street"
            - "Interrupt a conversation to add my opinion"
            - "Propose a major change to our workflow"
            
            ### 2. Context (Optional)
            **When and as whom:**
            - **Timing:** Peak busy time, quiet period, transition moment
            - **Your Role:** Newcomer, regular member, authority figure
            - **Example:** "during lunch rush, as a newcomer"
            
            ### 3. Place Type
            **Choose your environment:**
            - 🏢 **Corporate Office** - Professional hierarchies (💼 Ages 22-65)
            - 🎨 **Creative Community** - Artistic collaboration (🎨 Ages 16-80)
            - 🌍 **Universal Place** - General social dynamics (👥 All Ages)
            - 🛠️ **Custom Places** - Your own contexts (Any age group)
            """)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="output-card">', unsafe_allow_html=True)
            st.markdown("""
            ## 🎯 What You Get Back
            
            ### 🎭 VIBE CHECK
            *Intuitive feeling about your action*
            - "Feels like walking on thin ice"
            - "Feels naturally aligned with place dynamics"
            - "Feels like shouting in a library"
            
            ### ⚖️ VERDICT + Risk Score
            - 🟢 **OK** (0-39 risk) - Go for it!
            - 🟡 **CAUTION** (40-69 risk) - Proceed carefully
            - 🔴 **NOT RECOMMENDED** (70-100 risk) - Danger zone!
            
            ### ❓ WHY (2-3 Reasons)
            *Specific explanations based on place rules*
            
            ### 🔍 INVISIBLE RULE
            *The unwritten rule outsiders usually miss*
            
            ### ⚠️ MISSTEP PREDICTION
            *What might realistically go wrong*
            
            ### 💡 BETTER MOVE
            *Alternative approach or timing*
            
            ### 🎯 3 CLEAR SUGGESTIONS
            *Specific actionable recommendations*
            - Wait for better timing
            - Build relationships first  
            - Reframe your approach
            """)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Examples section
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.markdown("## 🌟 Real Examples")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Example 1
        with st.expander("🏢 Corporate Office Example", expanded=True):
            col_a, col_b = st.columns([1, 1])
            with col_a:
                st.markdown("""
                **📝 INPUT:**
                - **Intent:** "Challenge authority in a meeting"
                - **Context:** "Peak busy time, as a newcomer"
                - **Place:** Corporate Office
                """)
            with col_b:
                st.markdown("""
                **🎯 OUTPUT:**
                - **Vibe:** "Feels like walking into a minefield"
                - **Verdict:** 🔴 NOT RECOMMENDED (Risk: 85/100)
                - **Why:** Meeting etiquette violation + hierarchy bypass risk
                - **Invisible Rule:** "Speak when recognized, prepare beforehand"
                - **Better Move:** "Build credibility first through smaller contributions"
                """)
        
        # Example 2
        with st.expander("🎨 Creative Community Example"):
            col_a, col_b = st.columns([1, 1])
            with col_a:
                st.markdown("""
                **📝 INPUT:**
                - **Intent:** "Share unfinished work for feedback"
                - **Context:** "Quiet period, as a regular member"
                - **Place:** Creative Community
                """)
            with col_b:
                st.markdown("""
                **🎯 OUTPUT:**
                - **Vibe:** "Feels naturally aligned with place dynamics"
                - **Verdict:** 🟢 OK (Risk: 15/100)
                - **Why:** Authenticity valued + supportive environment
                - **Invisible Rule:** "Process respect - creative work takes time"
                - **Better Move:** "Proceed with normal context awareness"
                """)
        
        # Use Cases section
        st.markdown('<div class="example-card">', unsafe_allow_html=True)
        st.markdown("""
        ## 🚀 Perfect Use Cases for LOCAL.LOGIC
        
        ### 🏢 Professional Situations
        - Before challenging decisions in meetings
        - When proposing new ideas or changes
        - Navigating office politics and hierarchies
        - Understanding email and communication etiquette
        
        ### 🎨 Creative & Social Communities
        - Sharing work-in-progress for feedback
        - Understanding critique culture
        - Navigating artistic collaborations
        - Building authentic relationships
        
        ### 👥 General Social Dynamics
        - Meeting new people in unfamiliar environments
        - Understanding group dynamics and hierarchies
        - Timing important conversations
        - Avoiding social missteps in new places
        
        ### 🏠 Personal Contexts
        - Family gatherings and traditions
        - Friend group dynamics
        - Dating and relationship situations
        - Community events and meetings
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Quick Start section
        st.markdown('<div class="input-card">', unsafe_allow_html=True)
        st.markdown("""
        ## ⚡ Quick Start Guide
        
        ### Step 1: Choose Your Place
        Use the sidebar to select from built-in places or create your own custom context
        
        ### Step 2: Try a Quick Scenario
        Click one of the quick scenario buttons in the Analysis tab
        
        ### Step 3: Analyze Your Situation
        - Enter what you want to do
        - Set your timing and role
        - Click "Run LOCAL.LOGIC Analysis"
        
        ### Step 4: Understand the Results
        - Check your risk score and verdict
        - Read the reasoning and invisible rules
        - Consider the better move suggestions
        
        ### Step 5: Track Your Patterns
        - View your analysis history
        - Export data for external analysis
        - Learn from your decision patterns
        """)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.header("📊 Risk Dashboard")
        
        if st.session_state.analysis_history:
            # Risk distribution
            df = pd.DataFrame(st.session_state.analysis_history)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Verdict distribution
                verdict_counts = df['verdict'].value_counts()
                fig_pie = px.pie(values=verdict_counts.values, names=verdict_counts.index, 
                               title="Analysis Verdict Distribution")
                st.plotly_chart(fig_pie, use_container_width=True)
            
            with col2:
                # Risk score histogram
                fig_hist = px.histogram(df, x='risk_score', nbins=20, 
                                      title="Risk Score Distribution")
                st.plotly_chart(fig_hist, use_container_width=True)
            
            # Recent high-risk analyses
            high_risk = df[df['risk_score'] >= 70].tail(5)
            if not high_risk.empty:
                st.subheader("🚨 Recent High-Risk Analyses")
                for _, row in high_risk.iterrows():
                    st.warning(f"**{row['intent'][:50]}...** (Risk: {row['risk_score']}) - {row['verdict']}")
        else:
            st.info("📈 Run some analyses to see your risk dashboard!")
    
    with tab4:
        st.header("📈 Analysis History")
        
        if st.session_state.analysis_history:
            # Timeline chart
            timeline_fig = create_analysis_timeline()
            if timeline_fig:
                st.plotly_chart(timeline_fig, use_container_width=True)
            
            # History table
            df = pd.DataFrame(st.session_state.analysis_history)
            df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%Y-%m-%d %H:%M')
            
            st.dataframe(
                df[['timestamp', 'intent', 'place', 'verdict', 'risk_score']].tail(20),
                use_container_width=True
            )
            
            # Export functionality
            if st.button("📥 Export History as JSON"):
                json_data = json.dumps(st.session_state.analysis_history, indent=2)
                st.download_button(
                    label="Download JSON",
                    data=json_data,
                    file_name=f"local_logic_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json"
                )
        else:
            st.info("📝 Your analysis history will appear here after running some analyses!")
    
    with tab5:
        st.header("🔧 Advanced Features")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎛️ Analysis Settings")
            
            # Sensitivity settings
            sensitivity = st.slider("Risk Sensitivity", 0.5, 2.0, 1.0, 0.1)
            st.write("Higher sensitivity = more cautious analysis")
            
            # Randomization
            if st.button("🎲 Generate Random Scenario"):
                scenarios = [
                    "Propose a major change to established workflow",
                    "Question a decision made by leadership",
                    "Share personal information in professional setting",
                    "Interrupt an ongoing conversation",
                    "Offer help to someone struggling publicly"
                ]
                contexts = [
                    "during peak busy time, as a newcomer",
                    "in quiet period, as a regular member",
                    "during transition moment, as an authority figure"
                ]
                
                random_intent = random.choice(scenarios)
                random_context = random.choice(contexts)
                
                st.info(f"**Intent:** {random_intent}")
                st.info(f"**Context:** {random_context}")
        
        with col2:
            st.subheader("📊 System Stats")
            
            stats = {
                "Total Analyses": len(st.session_state.analysis_history),
                "Custom Places": len(st.session_state.custom_places),
                "Available Places": len(PLACE_TEMPLATES) + len(st.session_state.custom_places),
                "Current Session": len([a for a in st.session_state.analysis_history 
                                      if datetime.fromisoformat(a['timestamp']).date() == datetime.now().date()])
            }
            
            for stat, value in stats.items():
                st.metric(stat, value)
        
        # Clear data
        st.subheader("🗑️ Data Management")
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button("Clear Analysis History", type="secondary"):
                st.session_state.analysis_history = []
                st.success("✅ History cleared!")
                st.rerun()
        
        with col_b:
            if st.button("Reset All Data", type="secondary"):
                st.session_state.analysis_history = []
                st.session_state.custom_places = {}
                st.session_state.current_place = "Universal Place"
                st.success("✅ All data reset!")
                st.rerun()

if __name__ == "__main__":
    main()