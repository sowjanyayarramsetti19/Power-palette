import urllib.request
import json

try:
    response = urllib.request.urlopen('http://localhost:8000/api/dresses')
    data = json.loads(response.read())
    
    print("\n" + "="*70)
    print("✨ StyleSense - AI-Designed Dress Models")
    print("="*70 + "\n")
    print(f"📦 Total Models Available: {data['total']}\n")
    
    for i, dress in enumerate(data['dresses'], 1):
        print(f"{i}. {dress['name']}")
        print(f"   Designer: {dress['designer']}")
        print(f"   Occasion: {dress['occasion'].upper()}")
        print(f"   Colors: {', '.join(dress['colors'])}")
        print(f"   Materials: {', '.join(dress['materials'])}")
        print(f"   Trend Match: {dress['trend_match']:.0%}")
        print(f"   Confidence: {dress['confidence']:.0%}")
        print()
    
    print("="*70)
    print("✅ Server is running with all AI dress models!")
    print("🌐 Access at: http://localhost:8000")
    print("="*70)
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("Make sure the server is running: python demo_server.py")
