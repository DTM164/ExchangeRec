#!/usr/bin/env python3
"""
Canva API Authentication Setup
One-time setup script to authenticate and save access token
"""

import json
import webbrowser
from pathlib import Path
from urllib.parse import urlencode, parse_qs
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests

# Configuration paths
config_dir = Path(__file__).parent.parent / "config"
config_dir.mkdir(exist_ok=True)
credentials_path = config_dir / "canva_credentials.json"
token_path = config_dir / "canva_token.json"

class OAuthCallbackHandler(BaseHTTPRequestHandler):
    """Handle OAuth callback and extract authorization code."""
    
    def do_GET(self):
        """Handle GET request from OAuth redirect."""
        if self.path.startswith('/callback'):
            query_params = parse_qs(self.path.split('?')[1] if '?' in self.path else '')
            code = query_params.get('code', [None])[0]
            
            if code:
                self.server.auth_code = code
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(b"""
                    <html>
                    <body>
                        <h1>Authentication Successful!</h1>
                        <p>You can close this window and return to the terminal.</p>
                    </body>
                    </html>
                """)
            else:
                self.send_response(400)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(b"<html><body><h1>Authentication Failed</h1></body></html>")
    
    def log_message(self, format, *args):
        """Suppress server logs."""
        pass

def setup_authentication():
    """Set up Canva API authentication."""
    
    if not credentials_path.exists():
        print("❌ Canva credentials not found!")
        print(f"   Please create {credentials_path} with your Client ID and Secret.")
        print("   See CANVA_API_SETUP.md for instructions.")
        return
    
    # Load credentials
    with open(credentials_path, 'r') as f:
        credentials = json.load(f)
    
    client_id = credentials.get('client_id')
    client_secret = credentials.get('client_secret')
    redirect_uri = credentials.get('redirect_uri', 'http://localhost:8080/callback')
    
    if not client_id or not client_secret:
        print("❌ Missing Client ID or Client Secret in credentials file.")
        return
    
    # Step 1: Get authorization code
    print("\n🔐 Starting Canva API authentication...")
    print("   Opening browser for authorization...\n")
    
    auth_url = "https://www.canva.com/api/oauth/authorize"
    params = {
        'client_id': client_id,
        'redirect_uri': redirect_uri,
        'response_type': 'code',
        'scope': 'design:read design:write asset:read asset:write'
    }
    
    auth_url_with_params = f"{auth_url}?{urlencode(params)}"
    
    # Start local server to receive callback
    server = HTTPServer(('localhost', 8080), OAuthCallbackHandler)
    server.auth_code = None
    
    # Open browser
    webbrowser.open(auth_url_with_params)
    
    print("   Waiting for authorization...")
    print("   (Complete authorization in the browser window)\n")
    
    # Wait for callback (timeout after 5 minutes)
    server.timeout = 300
    server.handle_request()
    
    if not server.auth_code:
        print("❌ Authentication failed - no authorization code received.")
        return
    
    # Step 2: Exchange authorization code for access token
    print("   Exchanging authorization code for access token...")
    
    token_url = "https://api.canva.com/rest/v1/oauth/token"
    token_data = {
        'grant_type': 'authorization_code',
        'code': server.auth_code,
        'redirect_uri': redirect_uri,
        'client_id': client_id,
        'client_secret': client_secret
    }
    
    response = requests.post(token_url, data=token_data)
    
    if response.status_code != 200:
        print(f"❌ Token exchange failed: {response.status_code}")
        print(f"   Response: {response.text}")
        return
    
    token_data = response.json()
    
    # Save token
    with open(token_path, 'w') as f:
        json.dump(token_data, f, indent=2)
    
    print("✅ Authentication successful!")
    print(f"   Token saved to {token_path}\n")
    print("   You can now use the Canva API to create designs.")
    print("   Try running: python3 src/canva_assistant.py\n")

if __name__ == "__main__":
    setup_authentication()

