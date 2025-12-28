#!/usr/bin/env python3
"""
Test script for automatic image generation in LOCAL.LOGIC
"""

from app import create_realistic_place_image, PLACE_TEMPLATES
import matplotlib.pyplot as plt

def test_image_generation():
    """Test the automatic image generation feature"""
    
    print("🎨 Testing Automatic Image Generation")
    print("=" * 50)
    
    # Test scenarios
    test_cases = [
        {
            "name": "High Risk Corporate",
            "result": {
                "verdict": "NOT RECOMMENDED",
                "risk_score": 85,
                "vibe": "Feels like walking into a minefield blindfolded"
            },
            "place": PLACE_TEMPLATES["Corporate Office"],
            "intent": "Challenge authority in meeting"
        },
        {
            "name": "Medium Risk Creative",
            "result": {
                "verdict": "CAUTION", 
                "risk_score": 55,
                "vibe": "Feels like threading a needle in dim light"
            },
            "place": PLACE_TEMPLATES["Creative Community"],
            "intent": "Share controversial artwork"
        },
        {
            "name": "Low Risk Universal",
            "result": {
                "verdict": "OK",
                "risk_score": 25,
                "vibe": "Feels naturally aligned with place dynamics"
            },
            "place": PLACE_TEMPLATES["Universal Place"],
            "intent": "Ask for help politely"
        }
    ]
    
    # Generate and save test images
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🖼️  Generating Image {i}: {test_case['name']}")
        print(f"   Intent: {test_case['intent']}")
        print(f"   Verdict: {test_case['result']['verdict']}")
        print(f"   Risk: {test_case['result']['risk_score']}/100")
        
        try:
            # Generate the realistic place image
            img = create_realistic_place_image(
                test_case['result'], 
                test_case['place'], 
                test_case['intent']
            )
            
            # Save the image
            filename = f"test_image_{i}_{test_case['name'].lower().replace(' ', '_')}.png"
            img.save(filename)
            print(f"   ✅ Saved: {filename}")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print(f"\n🎉 Image generation test complete!")
    print(f"📁 Check the generated PNG files to see the automatic visualizations")

if __name__ == "__main__":
    test_image_generation()