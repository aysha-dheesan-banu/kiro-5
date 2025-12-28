#!/usr/bin/env python3
"""
LOCAL.LOGIC Demo Script
Demonstrates the advanced features of the Place Reasoning Engine
"""

import json
from datetime import datetime
from app import (
    PLACE_TEMPLATES, 
    calculate_risk_score, 
    generate_advanced_reasoning
)

def demo_analysis():
    """Run a demonstration of LOCAL.LOGIC analysis"""
    
    print("🏛️ LOCAL.LOGIC - Advanced Place Reasoning Engine Demo")
    print("=" * 60)
    
    # Demo scenarios
    scenarios = [
        {
            "intent": "Challenge authority in a meeting",
            "context": "during peak busy time, as a newcomer",
            "place": "Corporate Office"
        },
        {
            "intent": "Share unfinished work for feedback",
            "context": "in quiet period, as a regular member",
            "place": "Creative Community"
        },
        {
            "intent": "Perform an unexpected public action",
            "context": "during transition moment, as an outsider",
            "place": "Universal Place"
        }
    ]
    
    results = []
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n📋 SCENARIO {i}: {scenario['place']}")
        print("-" * 40)
        print(f"Intent: {scenario['intent']}")
        print(f"Context: {scenario['context']}")
        
        # Get place data
        place_data = PLACE_TEMPLATES[scenario['place']]
        
        # Run analysis
        result = generate_advanced_reasoning(
            scenario['intent'], 
            scenario['context'], 
            place_data
        )
        
        # Display results
        print(f"\n🎭 VIBE CHECK: {result['vibe']}")
        print(f"⚖️ VERDICT: {result['verdict']} (Risk: {result['risk_score']}/100)")
        print(f"❓ WHY:\n{result['why']}")
        print(f"🔍 INVISIBLE RULE: {result['invisible_rule']}")
        print(f"⚠️ MISSTEP PREDICTION: {result['misstep']}")
        print(f"💡 BETTER MOVE: {result['better_move']}")
        
        results.append({
            'scenario': i,
            'place': scenario['place'],
            'intent': scenario['intent'],
            'context': scenario['context'],
            'verdict': result['verdict'],
            'risk_score': result['risk_score'],
            'timestamp': datetime.now().isoformat()
        })
    
    # Summary statistics
    print(f"\n📊 DEMO SUMMARY")
    print("=" * 30)
    
    risk_scores = [r['risk_score'] for r in results]
    verdicts = [r['verdict'] for r in results]
    
    print(f"Average Risk Score: {sum(risk_scores) / len(risk_scores):.1f}/100")
    print(f"Verdict Distribution:")
    for verdict in set(verdicts):
        count = verdicts.count(verdict)
        print(f"  • {verdict}: {count}")
    
    # Export demo results
    with open(f'demo_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✅ Demo complete! Results exported to JSON file.")
    print(f"🚀 Run 'streamlit run app.py' to try the interactive version!")

def show_place_templates():
    """Display available place templates"""
    print("\n🌍 AVAILABLE PLACE TEMPLATES")
    print("=" * 40)
    
    for place_name, place_data in PLACE_TEMPLATES.items():
        print(f"\n📍 {place_name}")
        print(f"Identity: {place_data['identity']}")
        print(f"Key Players: {', '.join(place_data['key_players'])}")
        print(f"Rules: {len(place_data['unwritten_rules'])} unwritten rules")

if __name__ == "__main__":
    show_place_templates()
    demo_analysis()