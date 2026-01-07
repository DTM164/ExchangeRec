---
Type: ANALYSIS
Purpose: E-signature API comparison for Cassidy/Cursor integration
Date: 2025-12-16
Status: For Review
---

# ⬥ E-Signature API Comparison

**Purpose:** Evaluate e-signature tools with APIs for integration into Cassidy and Cursor workflows

**Date:** December 16, 2025

---

# ⬥ Executive Summary

**Best API for Integration:** BoldSign ($0.75/envelope) or Dropbox Sign (HelloSign)

**For XBTO:** Already using Dropbox Sign and DocuSign. Recommend standardizing on **Dropbox Sign API** for cost savings.

**For harper:** Can use **Dropbox Sign free tier** (3 signatures/month) for initial testing, then upgrade to Essentials ($15/month) if needed.

**Cost Comparison:**
- BoldSign: $0.75/envelope (most cost-effective)
- Dropbox Sign: ~$1.50-2.00/envelope (estimated, based on plan pricing)
- DocuSign: $4.80/envelope (most expensive)

---

# ⬥ API Comparison

## 1. DocuSign

**API Capabilities:**
- Comprehensive REST API with extensive documentation
- 900+ pre-built integrations
- Embedded signing capabilities
- Webhook support for real-time updates
- Template management
- Bulk sending

**Integration with Cassidy/Cursor:**
- Via Zapier (no native integration)
- API can be integrated directly into Python scripts

**Pricing:**
- Developer plan: Free for sandbox testing
- Production: $4.80 per envelope (estimated based on plan pricing)
- Standard plan: $45/user/month (10 envelopes/month included)
- Business Pro: $65/user/month (unlimited envelopes)

**Pros:**
- Most comprehensive feature set
- Industry standard (high trust)
- Best security/compliance (SOC 2, GDPR, 99.9% uptime)

**Cons:**
- Most expensive option
- Complex API (steeper learning curve)

---

## 2. Dropbox Sign (HelloSign)

**API Capabilities:**
- Developer-friendly REST API
- Embedded signing
- Template management
- Webhook support
- Simple authentication
- Well-documented

**Integration with Cassidy/Cursor:**
- Via Zapier
- Direct API integration (Python SDK available)
- Simpler setup than DocuSign

**Pricing:**
- **Free tier:** 3 signature requests/month (1 sender)
- **Essentials:** $15/month (unlimited signatures, 1 sender, templates included)
- **Standard:** $25/month (unlimited signatures, multiple senders)
- **Premium:** $40/month (advanced features, API access)

**API Cost:** Estimated $1.50-2.00 per envelope (based on plan pricing)

**Pros:**
- Clean, simple API (easiest to integrate)
- Good free tier for testing
- Already in use at XBTO (familiarity)
- More affordable than DocuSign

**Cons:**
- Less comprehensive than DocuSign
- Free tier limited (3 signatures/month)

---

## 3. BoldSign

**API Capabilities:**
- Modern REST API
- Embedded signing
- Webhook support
- Unlimited templates (all plans)
- Document generation
- Advanced fields

**Integration with Cassidy/Cursor:**
- Direct API integration
- Good documentation
- No Zapier integration (direct API only)

**Pricing:**
- **Pay-as-you-go:** $0.75 per signature request (most cost-effective)
- **Professional:** $20/month (100 signature requests included)
- **Business:** $40/month (300 signature requests included)

**Pros:**
- Most cost-effective ($0.75/envelope)
- Unlimited templates on all plans
- Modern API design
- No user seat charges

**Cons:**
- Less well-known brand
- Fewer pre-built integrations
- No Zapier integration

---

## 4. PandaDoc

**API Capabilities:**
- Comprehensive API
- Embedded signing
- Document generation
- Template management
- Payment collection integration

**Integration with Cassidy/Cursor:**
- Via Zapier
- Direct API integration
- Good documentation

**Pricing:**
- Essentials: $19/user/month
- Business: $49/user/month
- API cost: ~$2-3 per envelope (estimated)

**Pros:**
- Good balance of features and cost
- Strong document generation capabilities
- Payment collection built-in

**Cons:**
- More expensive than BoldSign/Dropbox Sign
- Less focused on pure e-signature (more document management)

---

# ⬥ Recommendations

## For XBTO

**Current Setup:** Using both Dropbox Sign and DocuSign

**Recommendation:** **Standardize on Dropbox Sign API**

**Why:**
- Already in use (no new vendor onboarding)
- More cost-effective than DocuSign ($1.50-2.00 vs. $4.80 per envelope)
- Simpler API integration
- Sufficient features for most use cases

**When to use DocuSign:**
- High-compliance scenarios requiring DocuSign's reputation
- Existing client workflows requiring DocuSign
- Complex enterprise workflows

**Implementation:**
- Use Dropbox Sign API for internal documents
- Reserve DocuSign for high-value client contracts

**Estimated Savings:** If processing 100 envelopes/month:
- Dropbox Sign: ~$150-200/month
- DocuSign: ~$480/month
- **Savings: $280-330/month**

---

## For harper

**Recommendation:** **Start with Dropbox Sign free tier, upgrade to Essentials if needed**

**Free Tier (3 signatures/month):**
- Sufficient for initial testing
- Includes audit trail, status notifications
- No templates (must create each document manually)

**Essentials Plan ($15/month):**
- Upgrade when needing 4+ signatures/month
- Includes templates (saves time)
- Unlimited signatures
- API access

**Alternative:** **BoldSign pay-as-you-go**
- If volume is unpredictable
- $0.75 per envelope (no monthly fee)
- Unlimited templates included

**Why not DocuSign for harper:**
- Too expensive for small volume
- Overkill for harper's needs
- $45/month minimum vs. $15/month (Dropbox Sign) or $0.75/envelope (BoldSign)

---

## Integration Approach

### Direct API Integration (Python)

**Recommended for Cursor workflows:**

```python
# Example: Dropbox Sign API integration
from hellosign_sdk import HSClient

client = HSClient(api_key='your_api_key')

# Send document for signature
response = client.send_signature_request(
    test_mode=False,
    files=['document.pdf'],
    title='Document for Signature',
    subject='Please sign this document',
    message='Please review and sign',
    signers=[
        {'email_address': 'recipient@example.com', 'name': 'Recipient Name'}
    ]
)
```

**Benefits:**
- Full control over workflow
- No Zapier dependency
- Can integrate directly into document_signing.py script

---

### Zapier Integration (No-Code)

**Recommended for Cassidy workflows:**

**Trigger:** Document created in Cassidy/Google Drive
**Action:** Send via Dropbox Sign/DocuSign for signature

**Benefits:**
- No coding required
- Easy to set up
- Cassidy can trigger directly

---

# ⬥ Implementation Roadmap

## Phase 1: Testing (Week 1)

**For XBTO:**
1. Set up Dropbox Sign API credentials
2. Test API integration in Python (document_signing.py)
3. Compare with existing DocuSign workflow

**For harper:**
1. Sign up for Dropbox Sign free tier
2. Test basic signature workflow
3. Evaluate if 3 signatures/month is sufficient

## Phase 2: Integration (Week 2-3)

**For XBTO:**
1. Integrate Dropbox Sign API into Cursor workflows
2. Update document_signing.py script
3. Create internal policy (Dropbox Sign for internal, DocuSign for high-value clients)

**For harper:**
1. Integrate Dropbox Sign API into Cursor
2. Set up Zapier connection for Cassidy (if needed)
3. Upgrade to Essentials plan if volume exceeds free tier

## Phase 3: Optimization (Week 4+)

**For XBTO:**
1. Monitor usage and cost savings
2. Migrate low-priority DocuSign workflows to Dropbox Sign
3. Track cost savings

**For harper:**
1. Evaluate volume and cost
2. Consider BoldSign if volume is unpredictable (pay-as-you-go)

---

# ⬥ Key Decision Points

**Choose Dropbox Sign if:**
- ✅ Need reliable, well-known provider
- ✅ Want simple API integration
- ✅ Already familiar with HelloSign/Dropbox Sign
- ✅ Need good balance of features and cost

**Choose BoldSign if:**
- ✅ Cost is primary concern
- ✅ Volume is unpredictable (pay-as-you-go)
- ✅ Need unlimited templates
- ✅ Willing to try newer provider

**Choose DocuSign if:**
- ✅ Need maximum compliance/security reputation
- ✅ Client specifically requires DocuSign
- ✅ Need 900+ pre-built integrations
- ✅ Budget is not primary concern

---

# ⬥ Next Steps

1. **Test Dropbox Sign API:** Set up free tier and test basic workflow in Cursor
2. **Compare with DocuSign:** Run parallel test with existing XBTO DocuSign workflow
3. **Measure cost savings:** Calculate potential savings by migrating to Dropbox Sign
4. **Implement integration:** Update document_signing.py with Dropbox Sign API
5. **Deploy for harper:** Set up free tier for harper, upgrade if needed

---

**Prepared by:** Michael Chauliac  
**Date:** December 16, 2025


