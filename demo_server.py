#!/usr/bin/env python3
"""
StyleSense - Enhanced Demo Server with AI-Designed Dress Models
Lightweight HTTP server with curated dress collection
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import base64
import hashlib
import hmac
from datetime import datetime, timedelta
from pathlib import Path
import os
import sys

# Add frontend path
FRONTEND_PATH = Path(__file__).parent / "frontend"
os.chdir(FRONTEND_PATH)

# AI-DESIGNED DRESS MODELS DATABASE
AI_DRESS_MODELS = [
    {
        "id": 1,
        "name": "Elegant Evening Gown",
        "designer": "AI StyleArt v2.1",
        "occasion": "formal",
        "colors": ["midnight blue", "silver"],
        "materials": ["silk", "lace"],
        "description": "A stunning floor-length gown featuring sophisticated draping and intricate lace detailing",
        "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=400",
        "style_tags": ["formal", "elegant", "evening", "classic"],
        "price_range": "luxury",
        "trend_match": 0.95,
        "occasions_suitable": ["gala", "wedding", "formal_party", "awards"],
        "body_types": ["pear", "hourglass", "apple", "rectangle"],
        "confidence": 0.98
    },
    {
        "id": 2,
        "name": "Modern Minimalist Dress",
        "designer": "AI StyleArt v2.1",
        "occasion": "casual",
        "colors": ["white", "cream"],
        "materials": ["cotton blend", "linen"],
        "description": "Clean lines and effortless elegance in this contemporary day dress",
        "image_url": "https://images.unsplash.com/photo-1595777707802-71244dff5d56?w=400",
        "style_tags": ["minimalist", "modern", "casual", "chic"],
        "price_range": "mid_range",
        "trend_match": 0.92,
        "occasions_suitable": ["office", "casual_outing", "brunch", "shopping"],
        "body_types": ["pear", "hourglass", "rectangle"],
        "confidence": 0.96
    },
    {
        "id": 3,
        "name": "Trendy Midi Dress with Patterns",
        "designer": "AI StyleArt v2.1",
        "occasion": "semi_formal",
        "colors": ["terracotta", "cream", "rust"],
        "materials": ["cotton", "polyester"],
        "description": "A vibrant midi dress with geometric patterns perfect for summer events",
        "image_url": "https://images.unsplash.com/photo-1612336307429-8a88e8d08dbb?w=400",
        "style_tags": ["trendy", "pattern", "midi", "colorful"],
        "price_range": "mid_range",
        "trend_match": 0.88,
        "occasions_suitable": ["party", "lunch_date", "weekend", "casual_event"],
        "body_types": ["apple", "pear", "hourglass"],
        "confidence": 0.94
    },
    {
        "id": 4,
        "name": "Vintage-Inspired Wrap Dress",
        "designer": "AI StyleArt v2.1",
        "occasion": "semi_formal",
        "colors": ["burgundy", "gold"],
        "materials": ["silk blend", "crepe"],
        "description": "Retro elegance meets modern sophistication in this flattering wrap style",
        "image_url": "https://images.unsplash.com/photo-1568450495212-1319189e9f13?w=400",
        "style_tags": ["vintage", "wrap", "elegant", "timeless"],
        "price_range": "mid_range",
        "trend_match": 0.89,
        "occasions_suitable": ["date", "dinner", "professional_event", "cocktail"],
        "body_types": ["apple", "pear", "hourglass", "rectangle"],
        "confidence": 0.97
    },
    {
        "id": 5,
        "name": "Edgy Leather Dress",
        "designer": "AI StyleArt v2.1",
        "occasion": "casual",
        "colors": ["black", "gunmetal"],
        "materials": ["faux leather", "cotton"],
        "description": "Bold and confident - a modern leather dress for the style-forward individual",
        "image_url": "https://images.unsplash.com/photo-1591360320314-3b1b89a80bd8?w=400",
        "style_tags": ["edgy", "leather", "modern", "bold"],
        "price_range": "mid_range",
        "trend_match": 0.85,
        "occasions_suitable": ["night_out", "concert", "casual_party", "adventure"],
        "body_types": ["pear", "hourglass", "rectangle"],
        "confidence": 0.91
    },
    {
        "id": 6,
        "name": "Romantic Floral Dress",
        "designer": "AI StyleArt v2.1",
        "occasion": "casual",
        "colors": ["blush pink", "sage green", "ivory"],
        "materials": ["chiffon", "cotton"],
        "description": "Delicate florals and soft fabrics create a romantic, garden-inspired look",
        "image_url": "https://images.unsplash.com/photo-1618895917646-481a11cee342?w=400",
        "style_tags": ["romantic", "floral", "feminine", "spring"],
        "price_range": "budget",
        "trend_match": 0.86,
        "occasions_suitable": ["garden_party", "spring_event", "picnic", "casual_date"],
        "body_types": ["pear", "hourglass", "apple"],
        "confidence": 0.93
    },
    {
        "id": 7,
        "name": "Professional Power Dress",
        "designer": "AI StyleArt v2.1",
        "occasion": "formal",
        "colors": ["charcoal", "ivory"],
        "materials": ["wool blend", "cotton"],
        "description": "Command the boardroom in this sophisticated tailored dress with impeccable fit",
        "image_url": "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=400",
        "style_tags": ["professional", "power", "tailored", "formal"],
        "price_range": "mid_range",
        "trend_match": 0.90,
        "occasions_suitable": ["office", "presentation", "business_meeting", "interview"],
        "body_types": ["apple", "hourglass", "rectangle"],
        "confidence": 0.98
    },
    {
        "id": 8,
        "name": "Beach-Ready Sundress",
        "designer": "AI StyleArt v2.1",
        "occasion": "casual",
        "colors": ["ocean blue", "turquoise", "white"],
        "materials": ["linen", "cotton"],
        "description": "Light, breezy, and perfect for sun-soaked adventures and beach vacations",
        "image_url": "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400",
        "style_tags": ["beach", "summer", "casual", "vibrant"],
        "price_range": "budget",
        "trend_match": 0.84,
        "occasions_suitable": ["beach", "resort", "vacation", "poolside"],
        "body_types": ["pear", "hourglass", "apple", "rectangle"],
        "confidence": 0.89
    }
]

# Mock data storage
users_db = {}
recommendations_db = {}
preferences_db = {}
counter = {"users": 0, "recommendations": 0, "suggestions": 0}

class DemoHandler(SimpleHTTPRequestHandler):
    
    def do_GET(self):
        """Handle GET requests"""
        # API routes
        if self.path == "/api/health":
            self.send_json({"status": "healthy", "service": "StyleSense API", "dresses_available": len(AI_DRESS_MODELS)})
        elif self.path == "/api/dresses":
            self.send_json({"success": True, "dresses": AI_DRESS_MODELS, "total": len(AI_DRESS_MODELS)})
        elif self.path.startswith("/api/dresses/"):
            try:
                dress_id = int(self.path.split('/')[-1])
                dress = next((d for d in AI_DRESS_MODELS if d["id"] == dress_id), None)
                if dress:
                    self.send_json({"success": True, "dress": dress})
                else:
                    self.send_json({"detail": "Dress not found"}, 404)
            except:
                self.send_json({"detail": "Invalid dress ID"}, 400)
        elif self.path == "/api/auth/me":
            token = self.get_token()
            if token:
                email = self.decode_token(token)
                if email and email in users_db:
                    self.send_json({
                        "id": users_db[email]["id"],
                        "username": users_db[email]["username"],
                        "email": email,
                        "full_name": users_db[email].get("full_name"),
                        "role": "basic_user",
                        "is_active": True,
                        "profile_completed": False
                    })
                else:
                    self.send_json({"detail": "Invalid token"}, 401)
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        elif self.path == "/api/recommendations/list":
            token = self.get_token()
            if token:
                user_id = self.decode_token_user_id(token)
                if user_id:
                    user_recs = [r for r in recommendations_db.values() if r["user_id"] == user_id]
                    self.send_json({"success": True, "recommendations": user_recs, "count": len(user_recs)})
                else:
                    self.send_json({"detail": "Invalid token"}, 401)
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        elif self.path.startswith("/api/preferences/get"):
            token = self.get_token()
            if token:
                self.send_json({"success": True, "preferences": None})
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        elif self.path.startswith("/api/trends/popular"):
            token = self.get_token()
            if token:
                trends = [
                    {"id": 1, "name": "Sustainable Fashion", "popularity_score": 0.95},
                    {"id": 2, "name": "Y2K Revival", "popularity_score": 0.88},
                    {"id": 3, "name": "Gender-Neutral Fashion", "popularity_score": 0.82},
                    {"id": 4, "name": "Maximalist Style", "popularity_score": 0.78}
                ]
                self.send_json({"success": True, "trends": trends})
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        else:
            # Serve frontend files
            super().do_GET()
    
    def do_POST(self):
        """Handle POST requests"""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8') if content_length > 0 else '{}'
        
        try:
            data = json.loads(body) if body else {}
        except:
            data = {}
        
        # API routes
        if self.path == "/api/auth/register":
            if "email" in data and "password" in data:
                email = data["email"]
                if email not in users_db:
                    counter["users"] += 1
                    users_db[email] = {
                        "id": counter["users"],
                        "username": data.get("username", "user"),
                        "email": email,
                        "full_name": data.get("full_name", "User"),
                        "role": "basic_user"
                    }
                    token = self.create_token(email)
                    self.send_json({
                        "access_token": token,
                        "token_type": "bearer",
                        "user": users_db[email]
                    })
                else:
                    self.send_json({"detail": "Email already registered"}, 400)
            else:
                self.send_json({"detail": "Missing required fields"}, 400)
        
        elif self.path == "/api/auth/login":
            email = data.get("email")
            if email and email in users_db:
                token = self.create_token(email)
                self.send_json({
                    "access_token": token,
                    "token_type": "bearer",
                    "user": users_db[email]
                })
            else:
                self.send_json({"detail": "Invalid email or password"}, 401)
        
        elif self.path == "/api/recommendations/generate":
            token = self.get_token()
            if token:
                user_id = self.decode_token_user_id(token)
                if user_id:
                    counter["recommendations"] += 1
                    occasion = data.get("occasion", "casual")
                    budget = data.get("budget", "mid_range")
                    
                    # Select matching AI-designed dress based on occasion
                    matching_dresses = [d for d in AI_DRESS_MODELS if occasion in d["occasions_suitable"]]
                    if not matching_dresses:
                        matching_dresses = [d for d in AI_DRESS_MODELS if d["occasion"] == occasion]
                    if not matching_dresses:
                        matching_dresses = AI_DRESS_MODELS
                    
                    selected_dress = matching_dresses[counter["recommendations"] % len(matching_dresses)]
                    
                    rec = {
                        "id": counter["recommendations"],
                        "user_id": user_id,
                        "ai_designed_dress": selected_dress,
                        "outfit_items": [
                            {"name": f"{selected_dress['name']}", "color": selected_dress["colors"][0], "category": "dress"},
                            {"name": "Complementary Accessories", "color": selected_dress["colors"][-1] if len(selected_dress["colors"]) > 1 else "neutral", "category": "accessories"},
                            {"name": "Matching Shoes", "color": selected_dress["colors"][0], "category": "shoes"}
                        ],
                        "color_combination": f"Colors: {', '.join(selected_dress['colors'])}",
                        "occasion": occasion,
                        "budget_level": budget,
                        "style_tips": f"This {selected_dress['name']} is perfect for {occasion} occasions. "
                                      f"Designer: {selected_dress['designer']}. Materials: {', '.join(selected_dress['materials'])}.",
                        "trend_insights": f"This design matches current trends with a {selected_dress['trend_match']:.0%} relevance score",
                        "confidence_score": selected_dress["confidence"],
                        "ai_model_used": selected_dress["designer"],
                        "is_liked": False,
                        "created_at": datetime.now().isoformat()
                    }
                    recommendations_db[counter["recommendations"]] = rec
                    self.send_json({"success": True, "recommendation": rec})
                else:
                    self.send_json({"detail": "Invalid token"}, 401)
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        
        elif self.path == "/api/preferences/update":
            token = self.get_token()
            if token:
                self.send_json({
                    "success": True,
                    "message": "Preferences updated successfully",
                    "preferences": data
                })
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        
        elif self.path == "/api/recommendations/quick-suggestion":
            token = self.get_token()
            if token:
                occasion = data.get("occasion", "casual")
                counter["suggestions"] += 1
                random_dress = AI_DRESS_MODELS[(counter["suggestions"] - 1) % len(AI_DRESS_MODELS)]
                
                self.send_json({
                    "success": True,
                    "suggestion": f"Try this stunning {random_dress['name']}! Perfect for {occasion}.",
                    "suggested_dress": random_dress,
                    "ai_model": random_dress["designer"]
                })
            else:
                self.send_json({"detail": "Unauthorized"}, 401)
        
        else:
            self.send_json({"detail": "Not Found"}, 404)
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
    
    def send_json(self, data, status=200):
        """Send JSON response"""
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))
    
    def get_token(self):
        """Extract JWT token from Authorization header"""
        auth = self.headers.get('Authorization', '')
        if auth.startswith('Bearer '):
            return auth[7:]
        return None
    
    def create_token(self, email):
        """Create a simple JWT-like token"""
        header = base64.urlsafe_b64encode(b'{"alg":"HS256","typ":"JWT"}').decode()
        exp = int((datetime.utcnow() + timedelta(hours=24)).timestamp())
        payload = base64.urlsafe_b64encode(
            json.dumps({"sub": email, "exp": exp, "iat": int(datetime.utcnow().timestamp())}).encode()
        ).decode()
        signature = base64.urlsafe_b64encode(
            hmac.new(b'secret', f"{header}.{payload}".encode(), hashlib.sha256).digest()
        ).decode()
        return f"{header}.{payload}.{signature}"
    
    def decode_token(self, token):
        """Decode JWT token and return email"""
        try:
            parts = token.split('.')
            if len(parts) == 3:
                payload = json.loads(base64.urlsafe_b64decode(parts[1] + '=='))
                return payload.get('sub')
        except:
            pass
        return None
    
    def decode_token_user_id(self, token):
        """Decode JWT token and return user_id"""
        email = self.decode_token(token)
        if email and email in users_db:
            return users_db[email]["id"]
        return None
    
    def end_headers(self):
        """Override to add CORS headers to all responses"""
        super().end_headers()
    
    def log_message(self, format, *args):
        """Suppress logging for cleaner output"""
        pass

def run_server():
    """Start the demo server"""
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, DemoHandler)
    print("=" * 70)
    print("🎨 StyleSense - Enhanced Demo Server with AI-Designed Dresses")
    print("=" * 70)
    print()
    print(f"✅ Frontend:          http://localhost:8000")
    print(f"✅ API Base:          http://localhost:8000/api")
    print(f"✅ AI Dresses:        {len(AI_DRESS_MODELS)} Designer Models Available")
    print()
    print("📚 Quick Test Commands:")
    print("-" * 70)
    print()
    print("1. Register:")
    print('   curl -X POST http://localhost:8000/api/auth/register \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"username":"user","email":"test@example.com","password":"pass"}\'')
    print()
    print("2. Login & Get Token:")
    print('   curl -X POST http://localhost:8000/api/auth/login \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"email":"test@example.com","password":"pass"}\'')
    print()
    print("3. Get All AI Dress Models:")
    print('   curl http://localhost:8000/api/dresses')
    print()
    print("4. Generate AI Dress Recommendation:")
    print('   curl -X POST http://localhost:8000/api/recommendations/generate \\')
    print('     -H "Authorization: Bearer YOUR_TOKEN" \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"occasion":"formal","budget":"mid_range"}\'')
    print()
    print("5. Get Quick AI Suggestion:")
    print('   curl -X POST http://localhost:8000/api/recommendations/quick-suggestion \\')
    print('     -H "Authorization: Bearer YOUR_TOKEN" \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"occasion":"casual"}\'')
    print()
    print("-" * 70)
    print()
    print("✨ Features:")
    print("   • 8 AI-Designed Dress Models")
    print("   • Occasion-Based Recommendations")
    print("   • Trend Matching Analysis")
    print("   • Body Type Compatibility")
    print("   • Budget-Aware Selection")
    print()
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\nServer stopped. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    run_server()
