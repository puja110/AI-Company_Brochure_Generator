
from flask import Flask, render_template, request, jsonify, session
import json
import os
import base64
from datetime import datetime
import config

app = Flask(__name__)
# app.secret_key = 'brochure-generator-secret-key-12345'

# Load configuration from config.py
app.config['SECRET_KEY'] = config.SECRET_KEY
app.config['DEBUG'] = config.DEBUG
app.config['UPLOAD_FOLDER'] = config.UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = config.MAX_LOGO_SIZE

# Set secret key for sessions
app.secret_key = config.SECRET_KEY

# Create uploads directory if it doesn't exist
UPLOAD_FOLDER = config.UPLOAD_FOLDER
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
    print(f"Created upload folder: {UPLOAD_FOLDER}")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    try:
        company_data = request.get_json()
        
        if not company_data:
            return jsonify({"success": False, "error": "No data provided"}), 400
        
        # Ensure colors exist
        if 'colors' not in company_data:
            company_data['colors'] = {
                "primary": "#2ecc71",
                "secondary": "#27ae60",
                "accent": "#f39c12"
            }
        
        # Handle logo separately
        logo_filename = None
        if company_data.get('logo'):
            try:
                logo_data = company_data['logo']
                
                # Remove data URL prefix
                if ',' in logo_data:
                    header, encoded = logo_data.split(',', 1)
                else:
                    encoded = logo_data
                
                # Decode and save
                logo_bytes = base64.b64decode(encoded)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                logo_filename = f'logo_{timestamp}.png'
                logo_path = os.path.join(UPLOAD_FOLDER, logo_filename)
                
                with open(logo_path, 'wb') as f:
                    f.write(logo_bytes)
                
                company_data['logo_filename'] = logo_filename
                print(f"Logo saved: {logo_filename}")
                
            except Exception as e:
                print(f"Logo error: {e}")
                company_data['logo_filename'] = None
            
            # Remove base64 from session
            del company_data['logo']
        
        # Print debug info
        print("\n" + "="*60)
        print("DATA RECEIVED:")
        print(f"Name: {company_data.get('name')}")
        print(f"Colors: {company_data.get('colors')}")
        print(f"Logo: {company_data.get('logo_filename', 'None')}")
        print("="*60 + "\n")
        
        # Save to session
        session.clear()
        session['company_data'] = company_data
        session.modified = True
        
        return jsonify({"success": True, "message": "Data saved"})
        
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/brochure")
def brochure():
    company_data = session.get('company_data')
    
    print("\n" + "="*60)
    if company_data:
        print("Using session data")
        print(f"Name: {company_data.get('name')}")
        
        # Add logo URL
        if company_data.get('logo_filename'):
            company_data['logo'] = f"/static/uploads/{company_data['logo_filename']}"
    else:
        print("No session data - using sample")
        company_data = {
            "name": "GreenTech Solutions",
            "tagline": "Powering Tomorrow's Sustainable Future",
            "mission": "To provide sustainable energy solutions.",
            "services": [
                {"title": "Solar", "description": "Solar solutions", "icon": "☀️"},
                {"title": "Audits", "description": "Energy audits", "icon": "📊"},
                {"title": "Grid", "description": "Smart grid", "icon": "⚡"}
            ],
            "achievements": ["500+ homes", "100+ businesses", "30% savings"],
            "contact": {
                "email": "contact@greentech.com",
                "phone": "+1 555-1234",
                "address": "123 Green St"
            },
            "colors": {
                "primary": "#2ecc71",
                "secondary": "#27ae60",
                "accent": "#f39c12"
            },
            "logo": None
        }
    
    print("="*60 + "\n")
    return render_template("brochure.html", company_data=company_data)

@app.route("/test-session")
def test_session():
    company_data = session.get('company_data')
    if company_data:
        return jsonify({
            "session_exists": True,
            "company_name": company_data.get('name'),
            "colors": company_data.get('colors')
        })
    return jsonify({"session_exists": False})

@app.route("/clear-session")
def clear_session():
    session.clear()
    return jsonify({"success": True, "message": "Session cleared"})

if __name__ == "__main__":
    print("\n" + "="*60)
    print("COMPANY BROCHURE GENERATOR")
    print("="*60)
    print("Form:    http://127.0.0.1:5000")
    print("Test:    http://127.0.0.1:5000/test-session")
    print("Clear:   http://127.0.0.1:5000/clear-session")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000, host='127.0.0.1')