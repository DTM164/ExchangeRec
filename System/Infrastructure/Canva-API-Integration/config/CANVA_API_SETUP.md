# Canva API Setup Guide

## Overview

This guide walks you through setting up Canva API access to enable programmatic design creation.

## Prerequisites

- Canva account (Pro recommended for full API access)
- Access to [Canva Developers Portal](https://www.canva.dev/)

## Step 1: Create Canva App

1. Go to [Canva Developers Portal](https://www.canva.dev/)
2. Sign in with your Canva account
3. Click "Create App" or "New App"
4. Fill in app details:
   - **App Name:** "Design Automation" (or your choice)
   - **Description:** "Automated design creation via API"
   - **App Type:** Choose "Connect API" (for REST API access)
5. Click "Create"

## Step 2: Get API Credentials

1. In your app dashboard, go to "Credentials" or "API Keys"
2. You'll see:
   - **Client ID** (public)
   - **Client Secret** (keep private)
3. Copy both values

## Step 3: Configure OAuth

1. In app settings, configure OAuth redirect URIs:
   - For local development: `http://localhost:8080/callback`
   - Add any other redirect URIs you need
2. Set required scopes:
   - `design:read` - Read designs
   - `design:write` - Create/edit designs
   - `asset:read` - Read assets
   - `asset:write` - Upload assets

## Step 4: Save Credentials Locally

1. Create `canva_credentials.json` in `config/` folder:
```json
{
  "client_id": "YOUR_CLIENT_ID",
  "client_secret": "YOUR_CLIENT_SECRET",
  "redirect_uri": "http://localhost:8080/callback"
}
```

2. **IMPORTANT:** Add to `.gitignore`:
```
System/Infrastructure/Canva-API-Integration/config/canva_credentials.json
System/Infrastructure/Canva-API-Integration/config/canva_token.json
```

## Step 5: Authenticate

Run the setup script:

```bash
cd System/Infrastructure/Canva-API-Integration/src
python3 setup_canva_auth.py
```

This will:
1. Open browser for OAuth authentication
2. Ask you to authorize the app
3. Save access token for future use

## Step 6: Test Connection

Test the API connection:

```bash
python3 src/canva_assistant.py
```

Try creating a simple design to verify everything works.

## Troubleshooting

**"Invalid credentials" error:**
- Check Client ID and Secret are correct
- Ensure credentials file is in correct location
- Verify OAuth redirect URI matches

**"Insufficient permissions" error:**
- Check required scopes are enabled in app settings
- Re-authenticate to get new token with correct scopes

**"Design creation failed" error:**
- Verify you have Canva Pro (some features require Pro)
- Check API rate limits haven't been exceeded
- Review Canva API documentation for design creation requirements

## Next Steps

Once setup is complete:
- Use `canva_api.py` module in your Python scripts
- Use `canva_assistant.py` for interactive design creation
- Integrate with Cursor for AI-powered design generation

## Resources

- [Canva API Documentation](https://www.canva.dev/docs/connect/)
- [Canva Developers Portal](https://www.canva.dev/)
- [API Reference](https://www.canva.dev/docs/connect/api-reference/)

