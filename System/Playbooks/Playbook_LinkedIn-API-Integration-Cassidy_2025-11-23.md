2. **Select "Ask Assistant" Action**

3. **Configure:**    - **Action name**: `Draft LinkedIn Posts`    - **Select Assistant**: Choose your LinkedIn Post Assistant (e.g., "Social Media – LinkedIn Assistant")    - **Prompt**:      ```      Draft 3 LinkedIn post variants on this topic: ${Manual Trigger.Topic}

     Use this archetype: ${Manual Trigger.Archetype}

     ${Manual Trigger.Audience ? `Target audience: ${Manual Trigger.Audience}` : ''}

     Informed by these analytics insights:      ${Summarize Analytics Insights}

     Follow all brand guidelines, tone standards, and compliance requirements from your knowledge base.      ```

### Step 6: Add Final Formatting Step

1. **Click "+" After the Draft Posts Step**

2. **Select "Generate Text" Action**

3. **Configure:**    - **Action name**: `Format Final Output`    - **Prompt**:      ```      Format these LinkedIn post drafts for easy review:

     ${Draft LinkedIn Posts}

     Structure the output clearly with:      - Analytics insights applied (summary)      - Each variant labeled (Option 1, Option 2, Option 3)      - Character counts for each variant      - Next steps for review/publishing

     Keep formatting clean and scannable.      ```    - **AI Model**: Default

### Step 7: Publish Workflow

1. **Click "Publish" (Top Right)**

2. **Name This Version** (optional):    - Example: `v1.0 - Initial Setup`

3. **Click "Publish"** (even if there are warnings about missing secrets - they're now created)

### Step 8: Test the Workflow

1. **Click "Test Workflow"**

2. **Enter Test Values:**    - **Topic**: `Bitcoin's positive outlook`    - **Archetype**: `Education`    - **Audience**: `Institutional`

3. **Click "Run Workflow"**

4. **Review Results:**    - **Step 1 (Pull LinkedIn Analytics)**: May fail if token/permissions aren't correct, but workflow should continue    - **Step 2 (Summarize Analytics Insights)**: Should generate insights (generic if API failed)    - **Step 3 (Draft LinkedIn Posts)**: Should produce 3 variants    - **Step 4 (Format Final Output)**: Should show formatted posts with character counts

5. **Troubleshoot if Needed:**    - **401 Unauthorized**: Check access token validity    - **403 Forbidden**: Check OAuth scopes and organization permissions    - **400 Bad Request**: Check URL format and organization ID

---

## Part 3: Advanced Configuration (Optional)

### Add Time Range to Analytics Query

**To pull analytics for a specific time period:**

1. Go back to "Pull LinkedIn Analytics" step 2. Update URL to:    ```    https://api.linkedin.com/v2/organizationalEntityShareStatistics?q=organizationalEntity&organizationalEntity=${secrets.LINKEDIN_ORG_ID}&timeIntervals=(timeRange:(start:1672531200000,end:1704067200000))    ``` 3. Replace timestamps with your desired range (Unix epoch milliseconds)

### Add Post Publishing Capability

**To publish posts directly to LinkedIn:**

1. **Create New Workflow Step** (after Format Final Output) 2. **Action**: Send API Request 3. **Action name**: `Publish to LinkedIn` 4. **URL**:    ```    https://api.linkedin.com/v2/ugcPosts    ``` 5. **Method**: `POST` 6. **Headers:**    - Key: `Authorization` / Value: `Bearer ${secrets.LINKEDIN_API_TOKEN}`    - Key: `LinkedIn-Version` / Value: `202410`    - Key: `Content-Type` / Value: `application/json` 7. **Body** (switch to raw JSON):    ```json    {      "author": "urn:li:organization:${secrets.LINKEDIN_ORG_ID}",      "lifecycleState": "PUBLISHED",      "specificContent": {        "com.linkedin.ugc.ShareContent": {          "shareCommentary": {            "text": "${Draft LinkedIn Posts}"          },          "shareMediaCategory": "NONE"        }      },      "visibility": {        "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"      }    }    ```

---

## Part 4: Maintenance & Troubleshooting

### Token Expiration

**LinkedIn access tokens expire after 60 days.**

**To refresh:** 1. Go to LinkedIn Developer Portal → Your App → Auth tab 2. Generate new access token 3. Go to Cassidy workflow → "Pull LinkedIn Analytics" step 4. Click "..." menu → "Manage Secret Keys" 5. Find `LINKEDIN_API_TOKEN` and update value 6. Test workflow to confirm

### API Rate Limits

**LinkedIn API limits:**

- 500 requests per day per app
- 100 requests per hour per user
**If you hit rate limits:**

- Add caching to workflow (store results, reuse for 1 hour)
- Reduce workflow frequency
- Request higher limits from LinkedIn
### Common Errors

| Error Code | Meaning | Solution | |------------|---------|----------| | `400 Bad Request` | URL or parameters incorrect | Verify organization ID format, check URL syntax | | `401 Unauthorized` | Invalid or expired token | Regenerate access token in LinkedIn Developer Portal | | `403 Forbidden` | Missing permissions | Check OAuth scopes, verify app has access to organization | | `404 Not Found` | Organization ID wrong | Verify organization ID via API call (Part 1, Step 6) | | `429 Too Many Requests` | Rate limit exceeded | Wait or implement caching | | `500 Server Error` | LinkedIn API issue | Retry later, check LinkedIn status page |

### Updating Secrets

**To update any secret:** 1. Go to workflow editor 2. Click on the step using the secret 3. Click "..." menu next to the step name 4. Select "Manage Secret Keys" 5. Find the secret and click "Edit" 6. Update value 7. Save

---

## Checklist: LinkedIn API Integration Complete

Before declaring integration complete, verify:

``` □ LinkedIn Developer App created and verified □ OAuth scopes configured (r_organization_social minimum) □ Access token generated and saved securely □ Organization ID obtained (numeric format) □ Cassidy workflow created with Manual Trigger □ Send API Request step configured with correct URL □ Authorization header includes Bearer ${secrets.LINKEDIN_API_TOKEN} □ LinkedIn-Version header included □ LINKEDIN_API_TOKEN secret created with valid token □ LINKEDIN_ORG_ID secret created with numeric ID □ "Secret not found" errors resolved □ Summarize Analytics Insights step added □ Ask Assistant step configured with LinkedIn assistant □ Format Final Output step added □ Workflow published □ Test run completed successfully □ Fallback logic confirmed (works even if API fails) □ Documentation updated with token expiration date ```

---

## Related Documentation

- [LinkedIn Marketing API Documentation](https://learn.microsoft.com/en-us/linkedin/marketing/)
- [Cassidy Send API Request Guide](https://docs.cassidyai.com/en/articles/9208608-send-api-request)
- [Cassidy Secret Keys Guide](https://docs.cassidyai.com/en/articles/11780207-creating-secret-keys)
- Internal: `Playbook_Instructions.md` (for assistant configuration)
- Internal: `Strategy_Cassidy-AI-Platform-Overview.md` (for Cassidy architecture)
---

**When to update this playbook:**

- LinkedIn API endpoints change
- Cassidy secret management UI changes
- New OAuth scopes become available
- Token refresh process changes
- New use cases discovered (e.g., comment analytics, competitor analysis)
**Version History:**

- v1.0 (2025-11-23): Initial playbook based on LinkedIn-Analytics-Enhanced-Post-Generator workflow setup
**Last Updated:** November 23, 2025

**Purpose:** Step-by-step guide to integrate LinkedIn API into Cassidy workflows for analytics and post publishing

**Governs:** LinkedIn API setup, Cassidy workflow configuration, secret management

**Prerequisites:** LinkedIn Developer account, Cassidy organization access

## Overview

This playbook documents the proven process for integrating LinkedIn's Marketing API with Cassidy workflows to: 1. **Pull LinkedIn analytics** (share statistics, page metrics, engagement data) 2. **Use analytics insights** to inform AI-generated LinkedIn post content 3. **Publish posts directly** to LinkedIn (optional future enhancement)

**Based on:** LinkedIn-Analytics-Enhanced-Post-Generator workflow (November 2025)

---

## Part 1: LinkedIn Developer Setup

### Step 1: Create LinkedIn Developer App

1. **Go to LinkedIn Developer Portal**    - URL: https://www.linkedin.com/developers/apps    - Sign in with LinkedIn account that has admin access to your company page

2. **Create New App**    - Click "Create app"    - **App name**: `[Company Name] Marketing Analytics` (e.g., "XBTO Marketing Analytics")    - **LinkedIn Page**: Select your company's LinkedIn page    - **Privacy policy URL**: Your company's privacy policy    - **App logo**: Upload company logo (optional)    - **Legal agreement**: Accept terms    - Click "Create app"

3. **Verify App**    - LinkedIn will display a verification URL    - Add the verification meta tag to your company website OR    - Upload the verification HTML file to your website    - Click "Verify" once complete

### Step 2: Request API Access

1. **Go to "Products" Tab**    - In your app dashboard, click "Products"    - Look for:      - **"Marketing Developer Platform"** (for analytics and posting)      - OR **"Share on LinkedIn"** (for basic posting)      - OR **"Advertising API"** (for advanced analytics)

2. **Request Access**    - Click "Request access" next to the relevant product    - Fill out the application form:      - **Use case**: "Pull LinkedIn organization analytics to optimize content strategy and publish marketing content"      - **Intended audience**: "Internal marketing team"      - **Data usage**: "Analytics insights to inform content creation; automated post publishing with human review"    - Submit application    - **Wait for approval** (can take 1-7 days)

### Step 3: Configure OAuth Settings

1. **Go to "Auth" Tab**    - In your app dashboard, click "Auth"

2. **Add Redirect URLs**    - Scroll to "OAuth 2.0 settings"    - **Redirect URLs**: Add:      - `https://app.cassidyai.com/oauth/callback` (for Cassidy integration)      - `https://localhost:3000/callback` (for local testing, optional)    - Click "Update"

3. **Note Your Credentials**    - **Client ID**: Copy and save (you'll need this)    - **Client Secret**: Copy and save (you'll need this)    - Keep these secure - they're sensitive credentials

### Step 4: Set OAuth Scopes

1. **In "Auth" Tab, Scroll to "OAuth 2.0 scopes"**

2. **Required Scopes for Analytics:**    - `r_organization_social` - Read organization posts and statistics    - `r_organization_admin` - Read organization information

3. **Additional Scopes for Publishing:**    - `w_organization_social` - Write organization posts    - `rw_organization_admin` - Manage organization content

4. **Save Changes**

### Step 5: Generate Access Token

**Option A: For Testing (Expires in 60 days)**

1. Go to "Auth" tab 2. Scroll to "OAuth 2.0 tools" 3. Click "Create token" 4. Select all required scopes 5. Click "Request access token" 6. Copy the generated token (format: `AQV...` or similar) 7. **Save this token securely** - you'll add it to Cassidy

**Option B: For Production (Long-lived)**

1. Implement OAuth 2.0 flow in your application 2. User authorizes the app 3. Exchange authorization code for access token 4. Store refresh token to generate new access tokens 5. **For most use cases, Option A is sufficient for initial setup**

### Step 6: Get Organization ID

**Method 1: From LinkedIn URL** 1. Go to your company's LinkedIn page 2. Look at the URL: `https://www.linkedin.com/company/[COMPANY-SLUG]/` 3. The organization ID is NOT the slug - you need the numeric ID

**Method 2: Via API Call** 1. Use the access token from Step 5 2. Call LinkedIn API:    ```bash    curl -X GET 'https://api.linkedin.com/v2/organizations?q=vanityName&vanityName=[COMPANY-SLUG]' \      -H 'Authorization: Bearer [YOUR_ACCESS_TOKEN]' \      -H 'LinkedIn-Version: 202410'    ``` 3. Response will include:    ```json    {      "elements": [{        "id": 12345678,        "vanityName": "company-slug"      }]    }    ``` 4. **Save the numeric ID** (e.g., `12345678`)

**Method 3: From Developer Portal** 1. In your app's "Auth" tab 2. Look for "Organization Access" 3. Your organization ID should be listed

---

## Part 2: Cassidy Workflow Setup

### Step 1: Create Workflow

1. **Go to Cassidy**    - Navigate to "Workflows" in left sidebar    - Click "+ New Workflow" (or similar)

2. **Configure Trigger**    - **Trigger type**: Manual Trigger    - **Workflow inputs** (add 3):      - **Topic** (Text, required): "The subject for the LinkedIn post"      - **Archetype** (Dropdown, required): Options: Market Pulse, Education, Crypto Quant, Wire Promos, Events, Announcements, People & Perspective      - **Audience** (Dropdown, optional): Options: Institutional, Retail, General, Crypto OG

3. **Name the Workflow**    - Example: `LinkedIn-Analytics-Enhanced-Post-Generator`    - Click "Create" or "Save"

### Step 2: Add API Request Step (Pull LinkedIn Analytics)

1. **Click "+" Between Trigger and Next Step**

2. **Select "Send API Request"**

3. **Configure the Action:**    - **Action name**: `Pull LinkedIn Analytics`

4. **URL Field:**    ```    https://api.linkedin.com/v2/organizationalEntityShareStatistics?q=organizationalEntity&organizationalEntity=${secrets.LINKEDIN_ORG_ID}    ```    - **Note**: The `${secrets.LINKEDIN_ORG_ID}` syntax references the secret you'll create next

5. **Method:** `GET`

6. **Headers (click "+ Add Header" for each):**    - **Header 1:**      - Key: `Authorization`      - Value: `Bearer ${secrets.LINKEDIN_API_TOKEN}`    - **Header 2:**      - Key: `LinkedIn-Version`      - Value: `202410` (or latest version from LinkedIn docs)

7. **Leave Body Empty** (GET request)

### Step 3: Create Secrets

**CRITICAL: This is where the "Secret not found" errors get resolved.**

1. **In the Authorization Header Value Field:**    - Click INTO the value field where it shows `Bearer ${secrets.LINKEDIN_API_TOKEN}`    - Look for a **"+" button** that appears (usually to the right or inside the field)    - Click the "+" button

2. **A Dropdown Will Appear:**    - You'll see:      - "Insert a Secret Key" (with arrow →)      - "Create Secret Key"      - "Manage Secret Keys"      - Other options

3. **Create First Secret (API Token):**    - Click "Create Secret Key"    - **Modal will open** with two fields:      - **Secret Key Name**: `LINKEDIN_API_TOKEN`      - **Secret Key Value**: Paste the access token from Part 1, Step 5    - Click "Create Secret Key"

4. **Create Second Secret (Organization ID):**    - Click INTO the URL field where it shows `${secrets.LINKEDIN_ORG_ID}`    - Click the "+" button again    - Click "Create Secret Key"    - **Modal will open:**      - **Secret Key Name**: `LINKEDIN_ORG_ID`      - **Secret Key Value**: Paste the organization ID from Part 1, Step 6 (numeric ID only, e.g., `12345678`)    - Click "Create Secret Key"

5. **Verify Secrets:**    - The "Secret not found" errors should disappear    - The syntax `${secrets.LINKEDIN_API_TOKEN}` and `${secrets.LINKEDIN_ORG_ID}` should now be recognized

### Step 4: Add Analytics Summarization Step

1. **Click "+" After the API Request Step**

2. **Select "Generate Text" Action**

3. **Configure:**    - **Action name**: `Summarize Analytics Insights`    - **Prompt**:      ```      You are a LinkedIn analytics expert. Analyze this performance data and extract actionable insights for content creation:

     ${Pull LinkedIn Analytics}

     If the API call failed, provide general LinkedIn best practices based on typical high-performing content patterns.

     Extract insights in these categories:      1. Top-Performing Post Topics or Themes      2. Most Effective Hooks or Opening Styles      3. Best-Performing Hashtags      4. Optimal Post Length or Structure Patterns      5. Engagement Patterns (Questions, Data, Stories)

     Format as a bullet-point list of actionable insights.      ```    - **AI Model**: Default (or Claude 4.5 Sonnet if available)

### Step 5: Add Assistant Call Step (Draft Posts)

1. **Click "+" After the Summarize Step**

2. **Select "Ask Assistant" Action**

3. **Configure:**    - **Action name**: `Draft LinkedIn Posts`    - **Select Assistant**: Choose your LinkedIn Post Assistant (e.g., "Social Media – LinkedIn Assistant")    - **Prompt**:      ```      Draft 3 LinkedIn post variants on this topic: ${Manual Trigger.Topic}

     Use this archetype: ${Manual Trigger.Archetype}

     ${Manual Trigger.Audience ? `Target audience: ${Manual Trigger.Audience}` : ''}

     Informed by these analytics insights:      ${Summarize Analytics Insights}

     Follow all brand guidelines, tone standards, and compliance requirements from your knowledge base.      ```

### Step 6: Add Final Formatting Step

1. **Click "+" After the Draft Posts Step**

2. **Select "Generate Text" Action**

3. **Configure:**    - **Action name**: `Format Final Output`    - **Prompt**:      ```      Format these LinkedIn post drafts for easy review:

     ${Draft LinkedIn Posts}

     Structure the output clearly with:      - Analytics insights applied (summary)      - Each variant labeled (Option 1, Option 2, Option 3)      - Character counts for each variant      - Next steps for review/publishing

     Keep formatting clean and scannable.      ```    - **AI Model**: Default

### Step 7: Publish Workflow

1. **Click "Publish" (Top Right)**

2. **Name This Version** (optional):    - Example: `v1.0 - Initial Setup`

3. **Click "Publish"** (even if there are warnings about missing secrets - they're now created)

### Step 8: Test the Workflow

1. **Click "Test Workflow"**

2. **Enter Test Values:**    - **Topic**: `Bitcoin's positive outlook`    - **Archetype**: `Education`    - **Audience**: `Institutional`

3. **Click "Run Workflow"**

4. **Review Results:**    - **Step 1 (Pull LinkedIn Analytics)**: May fail if token/permissions aren't correct, but workflow should continue    - **Step 2 (Summarize Analytics Insights)**: Should generate insights (generic if API failed)    - **Step 3 (Draft LinkedIn Posts)**: Should produce 3 variants    - **Step 4 (Format Final Output)**: Should show formatted posts with character counts

5. **Troubleshoot if Needed:**    - **401 Unauthorized**: Check access token validity    - **403 Forbidden**: Check OAuth scopes and organization permissions    - **400 Bad Request**: Check URL format and organization ID

---

## Part 3: Advanced Configuration (Optional)

### Add Time Range to Analytics Query

**To pull analytics for a specific time period:**

1. Go back to "Pull LinkedIn Analytics" step 2. Update URL to:    ```    https://api.linkedin.com/v2/organizationalEntityShareStatistics?q=organizationalEntity&organizationalEntity=${secrets.LINKEDIN_ORG_ID}&timeIntervals=(timeRange:(start:1672531200000,end:1704067200000))    ``` 3. Replace timestamps with your desired range (Unix epoch milliseconds)

### Add Post Publishing Capability

**To publish posts directly to LinkedIn:**

1. **Create New Workflow Step** (after Format Final Output) 2. **Action**: Send API Request 3. **Action name**: `Publish to LinkedIn` 4. **URL**:    ```    https://api.linkedin.com/v2/ugcPosts    ``` 5. **Method**: `POST` 6. **Headers:**    - Key: `Authorization` / Value: `Bearer ${secrets.LINKEDIN_API_TOKEN}`    - Key: `LinkedIn-Version` / Value: `202410`    - Key: `Content-Type` / Value: `application/json` 7. **Body** (switch to raw JSON):    ```json    {      "author": "urn:li:organization:${secrets.LINKEDIN_ORG_ID}",      "lifecycleState": "PUBLISHED",      "specificContent": {        "com.linkedin.ugc.ShareContent": {          "shareCommentary": {            "text": "${Draft LinkedIn Posts}"          },          "shareMediaCategory": "NONE"        }      },      "visibility": {        "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"      }    }    ```

---

## Part 4: Maintenance & Troubleshooting

### Token Expiration

**LinkedIn access tokens expire after 60 days.**

**To refresh:** 1. Go to LinkedIn Developer Portal → Your App → Auth tab 2. Generate new access token 3. Go to Cassidy workflow → "Pull LinkedIn Analytics" step 4. Click "..." menu → "Manage Secret Keys" 5. Find `LINKEDIN_API_TOKEN` and update value 6. Test workflow to confirm

### API Rate Limits

**LinkedIn API limits:**

- 500 requests per day per app
- 100 requests per hour per user
**If you hit rate limits:**

- Add caching to workflow (store results, reuse for 1 hour)
- Reduce workflow frequency
- Request higher limits from LinkedIn
### Common Errors

| Error Code | Meaning | Solution | |------------|---------|----------| | `400 Bad Request` | URL or parameters incorrect | Verify organization ID format, check URL syntax | | `401 Unauthorized` | Invalid or expired token | Regenerate access token in LinkedIn Developer Portal | | `403 Forbidden` | Missing permissions | Check OAuth scopes, verify app has access to organization | | `404 Not Found` | Organization ID wrong | Verify organization ID via API call (Part 1, Step 6) | | `429 Too Many Requests` | Rate limit exceeded | Wait or implement caching | | `500 Server Error` | LinkedIn API issue | Retry later, check LinkedIn status page |

### Updating Secrets

**To update any secret:** 1. Go to workflow editor 2. Click on the step using the secret 3. Click "..." menu next to the step name 4. Select "Manage Secret Keys" 5. Find the secret and click "Edit" 6. Update value 7. Save

---

## Checklist: LinkedIn API Integration Complete

Before declaring integration complete, verify:

``` □ LinkedIn Developer App created and verified □ OAuth scopes configured (r_organization_social minimum) □ Access token generated and saved securely □ Organization ID obtained (numeric format) □ Cassidy workflow created with Manual Trigger □ Send API Request step configured with correct URL □ Authorization header includes Bearer ${secrets.LINKEDIN_API_TOKEN} □ LinkedIn-Version header included □ LINKEDIN_API_TOKEN secret created with valid token □ LINKEDIN_ORG_ID secret created with numeric ID □ "Secret not found" errors resolved □ Summarize Analytics Insights step added □ Ask Assistant step configured with LinkedIn assistant □ Format Final Output step added □ Workflow published □ Test run completed successfully □ Fallback logic confirmed (works even if API fails) □ Documentation updated with token expiration date ```

---

## Related Documentation

- [LinkedIn Marketing API Documentation](https://learn.microsoft.com/en-us/linkedin/marketing/)
- [Cassidy Send API Request Guide](https://docs.cassidyai.com/en/articles/9208608-send-api-request)
- [Cassidy Secret Keys Guide](https://docs.cassidyai.com/en/articles/11780207-creating-secret-keys)
- Internal: `Playbook_Instructions.md` (for assistant configuration)
- Internal: `Strategy_Cassidy-AI-Platform-Overview.md` (for Cassidy architecture)
---

**When to update this playbook:**

- LinkedIn API endpoints change
- Cassidy secret management UI changes
- New OAuth scopes become available
- Token refresh process changes
- New use cases discovered (e.g., comment analytics, competitor analysis)
**Version History:**

- v1.0 (2025-11-23): Initial playbook based on LinkedIn-Analytics-Enhanced-Post-Generator workflow setup
