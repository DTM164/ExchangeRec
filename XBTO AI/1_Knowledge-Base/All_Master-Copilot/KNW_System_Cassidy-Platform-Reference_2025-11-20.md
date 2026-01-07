---
File-Type: Knowledge
Department: System
Topic: Master-Copilot
Description: Reference guide for Cassidy platform features and capabilities
Last-Updated: 2025-11-20
---

## 3. Workflows (Automation Engine)

**What Workflows Do:**

- Low-code automation engine with triggers and actions
- Automate multi-step processes (e.g., "Prep onboarding pack", "Generate competitor report")
- Connect assistants to external systems (HubSpot, Slack, Notion, etc.)
**Triggers Available:**

- **Manual:** Run workflow on demand
- **Scheduled:** Recurring automation (daily, weekly, etc.)
- **Slack Message:** Trigger on Slack message
- **Meeting Ended:** Trigger when meeting ends (summarize, update CRM)
- **Email:** New email received (Gmail, Outlook)
- **Calendar:** New or updated calendar event (Google, Outlook)
- **Webhook:** External system triggers workflow
- **Zapier:** Integrate with Zapier
- **HubSpot/Salesforce:** Record created or updated
- **Zendesk:** New or updated ticket
- **Teams:** Channel message or chat message
**Key Actions:**

- **Generate Text:** Use Cassidy Assistant to generate text
- **Search Knowledge Base:** Query knowledge base within workflow
- **Send Email/Slack:** Send notifications or messages
- **HubSpot/Salesforce:** Look up, create, or update records
- **Export:** Export as PDF, Word, Excel, CSV
- **Request Approval:** Pause workflow for human approval
- **Loop:** Iterate over data
- **Research Agent:** Multi-step research tasks
- **Run Code:** Execute custom code
- **Paths:** Conditional branching logic
**Best Practices:**

- **Document workflows:** Always document workflows invoked by assistants (name, owner, trigger)
- **Test failure modes:** Test what happens with missing variables, unauthorized integrations
- **Use structured output:** Configure specific data formats for workflow outputs
- **Set fallback values:** Configure default values for variables when data is missing
- **Hide actions:** Hide specific actions from workflow results (cleaner output)
**Workflow Governance:**

- Document which assistants call which workflows
- Use departmental service accounts for integrations (e.g., hr@, marketing@) so auth doesn't break if individual leaves
- Test workflows before connecting to assistants
**Common Workflow Examples:**

**Example 1: Onboarding Pack Generator** ``` Trigger: Manual (user clicks "Run workflow") Actions: 1. Generate Text (using Assistant) → "Create onboarding pack for [new_hire_name]" 2. Search Knowledge Base → Find relevant SOPs and policies 3. Export → Save as PDF 4. Send Email → Send to HR with PDF attachment 5. Update HubSpot → Create contact record for new hire ```

**Example 2: Daily Competitor Report** ``` Trigger: Scheduled (daily at 8 AM) Actions: 1. Web Search → "Latest news about [competitor_name]" 2. Generate Text (using Assistant) → "Summarize competitor news" 3. Send Slack → Post summary to #competitor-intel channel 4. Update HubSpot → Log activity in competitor account ```

**Example 3: Meeting Summary & CRM Update** ``` Trigger: Meeting Ended (from calendar integration) Actions: 1. Generate Text (using Assistant) → "Summarize meeting: [meeting_transcript]" 2. Extract Entities → Pull out action items, decisions, attendees 3. Update HubSpot → Create/update deal, log activity, assign tasks 4. Send Email → Send summary to attendees 5. Request Approval → If deal value > $100K, request manager approval ```

**Code/Configuration Patterns:**

**Workflow Variable Setup:** ``` Variables:

- new_hire_name (text input)
- department (dropdown: HR, BD, CS, MK)
- start_date (date picker)
- manager_email (text input)
Fallback Values:

- department: "HR" (default)
- start_date: Today's date
```

**Conditional Branching:** ``` IF department == "BD":   → Use BD onboarding template   → Attach BD knowledge collection   → Route to BD manager ELSE IF department == "CS":   → Use CS onboarding template   → Attach CS knowledge collection   → Route to CS manager ELSE:   → Use generic onboarding template   → Attach System collection only ```

**Source:** [Cassidy Workflows Documentation](https://docs.cassidyai.com/en/collections/9119782-workflows) | [Triggers & Actions](https://docs.cassidyai.com/en/collections/9119873-triggers-actions)

---

## 4. Use Cases (Patterns to Follow)

**Marketing:**

- Repurpose blog posts into social media content
- Draft on-brand content
- Write content based on internal documents
- Analyze landing pages
**Customer Support:**

- Respond to customer support inquiries
- Reply to customers in email app
- Prioritize critical Zendesk tickets to Slack
- Respond to Zendesk tickets automatically
**Strategy:**

- Analyze competitor offerings
- Auto-generate weekly competitor news reports
- Auto-generate daily industry reports
**Sales & Business Development:**

- Draft LinkedIn-enhanced cold sales emails
- Write personalized cold emails
- Respond to RFPs instantly
- Automatically score leads
- Automatically fill security questionnaires
**HR & Internal:**

- Answer employee HR questions with chatbot
- Answer questions in Slack automatically
- Train new employees on company SOPs
**Data Analysis:**

- Perform complex data analysis
- Gather insights on Excel and CSV files
**Source:** [Cassidy Use Cases](https://docs.cassidyai.com/en/collections/9119784-use-cases)

---

## 5. Integrations (Connect External Systems)

**Key Integrations for XBTO:**

- **Notion:** Sync knowledge base (recommended - keeps Cursor → Notion → Cassidy aligned)
- **Slack:** Deploy assistants, trigger workflows on messages
- **HubSpot:** Connect to CRM data, update records, trigger on record changes
- **Google Drive:** Access documents, sync files
- **Microsoft 365:** Access Outlook, Teams, SharePoint
- **Zendesk:** Respond to tickets, trigger on ticket updates
**Integration Best Practices:**

- **Use service accounts:** Use departmental service accounts (hr@, marketing@) for integrations
  - Prevents auth breakage if individual team member leaves

- **Scope permissions:** Each integration can be scoped per assistant/workflow
- **Document tokens/owners:** Document integration tokens and owners so revocation doesn't break production
- **Test permissions:** Verify permissions align with departmental access (HR assistants shouldn't see BD knowledge, etc.)
**Integration Setup Step-by-Step:**

**Notion Integration (Recommended for Knowledge Base):** 1. **Navigate to Integrations:** Settings → Integrations → Notion 2. **Connect Account:** Click "Connect Notion" → Authorize Cassidy access 3. **Select Workspace:** Choose XBTO workspace 4. **Map Collections:**    - System collection → Notion "All_System" folder    - MK Marketing collection → Notion "MK_Marketing" folder    - BU Business collection → Notion "BU_Business" folder 5. **Set Sync Frequency:** Real-time (recommended) or scheduled 6. **Verify Sync:** Check Cassidy Knowledge Base → Collections → Verify files appear 7. **Test:** Upload test file to Notion → Verify appears in Cassidy within 1-2 minutes

**Slack Integration (For Team Deployment):** 1. **Navigate to Integrations:** Settings → Integrations → Slack 2. **Install App:** Click "Add to Slack" → Authorize permissions 3. **Select Workspace:** Choose XBTO Slack workspace 4. **Configure Channels:** Select which channels assistants can access 5. **Set Permissions:** Team-wide (all channels) or specific channels only 6. **Deploy Assistant:** Assistant settings → External Deployments → Slack → Select channels 7. **Test:** Send message to assistant in Slack → Verify response

**HubSpot Integration (For CRM Automation):** 1. **Navigate to Integrations:** Settings → Integrations → HubSpot 2. **Connect Account:** Click "Connect HubSpot" → Authorize OAuth 3. **Select Properties:** Choose which HubSpot properties to sync (contacts, deals, companies) 4. **Set Permissions:** Read-only vs read-write (workflows can update records) 5. **Configure Workflows:** Use HubSpot actions in workflows (lookup contact, create deal, update company) 6. **Test:** Run test workflow → Verify HubSpot record created/updated

**Google Drive Integration (For Document Access):** 1. **Navigate to Integrations:** Settings → Integrations → Google Drive 2. **Connect Account:** Click "Connect Google" → Authorize access 3. **Select Folders:** Choose which Drive folders to sync to knowledge base 4. **Set Sync Frequency:** Real-time or scheduled (daily, weekly) 5. **Verify Sync:** Check Knowledge Base → Collections → Verify Drive files appear 6. **Test:** Upload test document to Drive → Verify appears in Cassidy

**Best Practices for All Integrations:**

- **Use Service Accounts:** Create departmental service accounts (hr@, marketing@) for integrations
- **Document Credentials:** Log integration tokens and owners in registry
- **Test Permissions:** Verify integration works with test user account
- **Monitor Status:** Check integration health dashboard regularly
- **Set Alerts:** Configure notifications if integration fails
**Source:** [Cassidy Integrations](https://docs.cassidyai.com/en/collections/9119802-integrations)

---

## 6. Security & Data Policy

**Key Security Features:**

- **SOC 2 Type II compliant:** Independent third-party audit validates security standards
- **Collection-level permissions:** Control access at knowledge base collection level
- **Assistant permissions:** Role-based access control for assistants (teamwide vs. private)
- **Workflow permissions:** Control who can create, edit, and run workflows
- **Secret storage:** Securely store API keys and passwords in workflows
**Data Protection:**

- Comprehensive approach ensures safeguarding of all data
- Upholds confidentiality and integrity
- Contact [email protected] for security inquiries
**Best Practices:**

- **Align permissions:** Mirror Notion access controls in Cassidy (Hub knowledge vs. departmental)
- **Use service accounts:** Avoid personal accounts for integrations
- **Document access:** Document which assistants have access to which collections
- **Regular audits:** Review permissions periodically
**Source:** [Cassidy Data & Security Policy](https://docs.cassidyai.com/en/articles/8791736-cassidy-data-security-policy)

---

## 7. Platform Comparison: Cassidy vs CustomGPT/Gemini

**Knowledge Management:**

- **Cassidy:** RAG system, automatic indexing, semantic search, no file limits, collections-based
- **CustomGPT/Gemini:** File uploads, 10-20 file limits, requires Master Retrieval files for routing
**Instructions:**

- **Cassidy:** ≤24,000 tokens, supports inline knowledge base references with "#", Q&A feature for automatic search
- **CustomGPT/Gemini:** ≤8,000 characters, no inline references, must upload all knowledge files
**Deployment:**

- **Cassidy:** Native Slack/Teams/Embed/API deployment, workflows for automation
- **CustomGPT/Gemini:** Platform-specific deployment, limited automation
**Workflows:**

- **Cassidy:** Native workflow engine with 50+ actions, triggers, integrations
- **CustomGPT/Gemini:** Limited to OpenAPI schemas, no native workflow engine
**When to Use Cassidy:**

- Internal team use (RAG knowledge base advantage)
- Need automation/workflows
- Need Slack/Teams integration
- Large knowledge bases (>20 files)
- Need scheduled/recurring tasks
**When to Use CustomGPT/Gemini:**

- External client-facing (simpler deployment)
- Small knowledge bases (≤10 files)
- No automation needed
- Cost-sensitive (Cassidy may be more expensive)
---

## 8. Common AI Query Scenarios (For Cursor Retrieval)

**Scenario 1: "I'm building a new Cassidy assistant, what do I need to know?"** → Reference: Section 2 (Assistants), Section 9 (XBTO-Specific Best Practices). Key: System collection required, Q&A enabled, temperature based on use case, version numbering (_v1, not _Live).

**Scenario 2: "How do I connect Cassidy to Notion?"** → Reference: Section 5 (Integrations - Notion). Key: Use Notion integration to sync knowledge, keeps Cursor → Notion → Cassidy aligned, collection-level permissions.

**Scenario 3: "Should I use workflows or assistant tools?"** → Reference: Section 3 (Workflows), Section 2 (Tools). Key: Workflows for multi-step automation, tools for simple lookups. Decision tree in Section 11.

**Scenario 4: "What's the difference between Cassidy RAG and CustomGPT file uploads?"** → Reference: Section 7 (Platform Comparison). Key: Cassidy = automatic indexing, no limits, no Master Retrieval needed. CustomGPT = file uploads, 10-20 limit, Master Retrieval required.

**Scenario 5: "How do I configure assistant for compliance vs creative tasks?"** → Reference: Section 2 (Advanced Model Settings - Temperature). Key: Compliance = 0.2-0.4, Creative = 0.7-0.9, General = 0.5-0.6.

**Scenario 6: "I need to automate onboarding - how?"** → Reference: Section 3 (Workflows), Section 4 (Use Cases - HR). Key: Create workflow with triggers (manual or scheduled), actions (generate text, send email, update HubSpot), call from assistant.

**Scenario 7: "How do I deploy assistant to Slack?"** → Reference: Section 2 (External Deployments), Section 5 (Integrations - Slack). Key: Use External Deployments feature, configure permissions, update registry.

**Scenario 8: "What permissions do I need to set?"** → Reference: Section 6 (Security), Section 1 (Knowledge Base - Permissions). Key: Collection-level permissions mirror Notion access, use service accounts for integrations.

**Scenario 9: "How do I troubleshoot assistant not finding knowledge?"** → Reference: Section 10 (Common Gotchas). Key: Check Q&A enabled, verify collection permissions, check for duplicate files, verify Notion sync.

**Scenario 10: "What's the file naming convention for Instructions files?"** → Reference: Section 9 (XBTO-Specific - File Structure). Key: `Instructions_Cassidy_[Copilot-Name]_v1.md` (version numbers, NOT `_Live` or `_FINAL`).

---

## 9. XBTO-Specific Best Practices

**Knowledge Base:**

- **Sync from Notion:** Use Notion integration to sync knowledge (keeps Cursor → Notion → Cassidy aligned)
- **Atomic files:** Keep KNW_ and REF_ files atomic for optimal semantic search
- **Collection structure:** Mirror Notion hierarchy (System, Department collections)
- **Permissions:** Align with Notion access (Hub knowledge vs. departmental)
**Assistant Configuration:**

- **System collection:** Always attach System collection with `KNW_System_Communication-and-Behavior-Standards.md`
- **Q&A enabled:** Enable Q&A for most copilots (automatic knowledge search)
- **Temperature:** Lower (0.2-0.4) for compliance/HR/CS, higher (0.7-0.9) for marketing
- **Model selection:** Claude 4.5 Sonnet for creative+compliance, GPT-5.1 for complex reasoning
**Workflows:**

- **Document workflows:** Always document which assistants call which workflows
- **Service accounts:** Use departmental service accounts for integrations
- **Test failure modes:** Test what happens with missing variables, unauthorized access
**Deployment:**

- **Internal:** Cassidy chat interface (default)
- **Team-wide:** Deploy to Slack/Teams for departmental access
- **Registry:** Update `README_Cassidy-Agent-Registry.md` with deployment metadata
**File Structure:**

- **Location:** `XBTO AI/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Cassidy/`
- **Instructions:** `Instructions_Cassidy_[Copilot-Name]_v1.md` (version numbers: _v1, _v2, _v3 - NEVER use `_Live` or `_FINAL`)
- **Working Files:** `Working-Files/` for drafts and analysis
- **Version Control:** Highest version number = active file, old versions go to `Working-Files/`
---

## 10. Common Gotchas & Troubleshooting

### Error Messages & Solutions

**Error: "Assistant not finding knowledge"**

- **Check 1:** Q&A feature enabled? (Settings → Q&A toggle)
- **Check 2:** Knowledge collections attached? (Settings → Knowledge Base)
- **Check 3:** Collection permissions correct? (Verify user has access)
- **Check 4:** Notion sync working? (Check integration status)
- **Solution:** Enable Q&A, verify collections attached, check permissions, re-sync from Notion
**Error: "Token limit exceeded"**

- **Check 1:** Instructions file too long? (Should be ≤24K tokens for Cassidy)
- **Check 2:** Inline references (#) in instructions? (Each inline file counts toward tokens)
- **Solution:** Reduce instructions length, remove inline references (use Q&A instead), increase Max Prompt Tokens if needed
**Error: "Workflow not executing"**

- **Check 1:** Workflow permissions correct? (User must have access)
- **Check 2:** Variables defined? (Check for missing variables)
- **Check 3:** Integration auth valid? (Service account still active?)
- **Solution:** Verify permissions, set fallback values for variables, check service account status
**Error: "Assistant giving inconsistent responses"**

- **Check 1:** Temperature too high? (Lower to 0.2-0.4 for consistency)
- **Check 2:** Instructions ambiguous? (Clarify response protocol)
- **Check 3:** Multiple knowledge sources conflicting? (Check for duplicate files)
- **Solution:** Lower temperature, clarify instructions, remove duplicate knowledge files
**Error: "Slack/Teams deployment not working"**

- **Check 1:** Assistant permissions set? (Team-wide vs private)
- **Check 2:** Integration configured? (Slack/Teams app installed?)
- **Check 3:** Deployment enabled? (Settings → External Deployments)
- **Solution:** Verify permissions, reinstall integration, enable deployment
**Error: "Knowledge base not syncing from Notion"**

- **Check 1:** Notion integration connected? (Settings → Integrations)
- **Check 2:** Collection mapped correctly? (Verify Notion page → Cassidy collection)
- **Check 3:** Permissions in Notion? (Cassidy service account has access)
- **Solution:** Reconnect integration, verify collection mapping, check Notion permissions
### Troubleshooting Flowcharts

**Assistant not responding correctly?** ``` 1. Check Q&A enabled?    → NO: Enable Q&A    → YES: Continue

2. Check knowledge collections attached?    → NO: Attach collections    → YES: Continue

3. Check instructions clear?    → NO: Clarify instructions    → YES: Continue

4. Check temperature appropriate?    → Too high: Lower to 0.2-0.4    → Too low: Raise to 0.5-0.6    → Appropriate: Check knowledge files

5. Check for duplicate knowledge files?    → YES: Remove duplicates    → NO: Check permissions

6. Check collection permissions?    → Incorrect: Fix permissions    → Correct: Contact support ```

**Workflow not working?** ``` 1. Check workflow exists and is accessible?    → NO: Create/verify workflow    → YES: Continue

2. Check variables defined?    → Missing: Add fallback values    → Defined: Continue

3. Check integration auth?    → Invalid: Re-authenticate    → Valid: Continue

4. Check workflow permissions?    → Incorrect: Fix permissions    → Correct: Test workflow manually

5. Test workflow manually?    → Fails: Check workflow logic    → Works: Check assistant configuration ```

**Knowledge Base Issues:**

- **Duplicate files:** Delete duplicates in Notion before syncing to prevent conflicting references
- **Large files:** Keep files under 2,000-character blocks to avoid API truncation
- **Permissions:** Verify collection permissions match Notion access
**Assistant Configuration Issues:**

- **Inline references:** Inline knowledge base items in instructions count toward token limit (use sparingly)
- **Q&A vs inline:** Q&A searches for snippets, inline adds entire file to every message
- **Temperature:** Too high = inconsistent responses, too low = robotic responses
**Workflow Issues:**

- **Missing variables:** Always set fallback values for workflow variables
- **Integration auth:** Use service accounts to prevent breakage when team members leave
- **Documentation:** Document workflow triggers and owners for maintenance
**Deployment Issues:**

- **Permissions:** Verify assistant permissions before deploying to Slack/Teams
- **Registry:** Always update registry with deployment metadata
---

## 11. Quick Decision Trees

**Should I use Cassidy or CustomGPT/Gemini?**

- Need RAG knowledge base? → Cassidy
- Need workflows/automation? → Cassidy
- Need Slack/Teams integration? → Cassidy
- External client-facing only? → CustomGPT/Gemini
- Small knowledge base (≤10 files)? → Either (consider cost)
**Should I enable Q&A or use inline references?**

- Most knowledge access? → Q&A enabled (searches for relevant snippets)
- Need specific file always available? → Inline reference (but counts toward tokens)
- Best practice: Q&A enabled + inline only for critical system files
**Should I use workflows or assistant tools?**

- Need multi-step automation? → Workflows
- Need scheduled/recurring tasks? → Workflows
- Need simple data lookup? → Assistant tools (HubSpot, web search)
- Need one-off actions? → Assistant tools
**What temperature should I use?**

- Compliance, HR, CS (strict adherence)? → 0.2-0.4
- Marketing, content (creative)? → 0.7-0.9
- General use? → 0.5-0.6
---

## Source Links

**Primary Documentation:**

- [Cassidy Help Center](https://docs.cassidyai.com/en/)
- [Knowledge Base](https://docs.cassidyai.com/en/collections/9119769-knowledge-base)
- [Assistants](https://docs.cassidyai.com/en/collections/9119773-assistants)
- [Workflows](https://docs.cassidyai.com/en/collections/9119782-workflows)
- [Integrations](https://docs.cassidyai.com/en/collections/9119802-integrations)
- [Use Cases](https://docs.cassidyai.com/en/collections/9119784-use-cases)
- [Tools](https://docs.cassidyai.com/en/collections/13751058-tools)
- [External Deployments](https://docs.cassidyai.com/en/collections/13751059-external-deployments)
- [API Documentation](https://app.cassidyai.com/api-docs)
- [Security Policy](https://docs.cassidyai.com/en/articles/8791736-cassidy-data-security-policy)
---

**Last Updated:** 2025-11-29 **Maintained By:** MC **Review Frequency:** Quarterly (or when platform features change)

**File-Type**: Knowledge

**Department**: All_System

**Topic**: Cassidy AI Platform Reference

**Description**: Comprehensive reference guide for Cassidy AI platform features, capabilities, and best practices for building XBTO copilots

## Quick Reference: When to Use What (AI Query Patterns)

**Common AI Queries & Answers:**

**"How do I set up knowledge base in Cassidy?"** → Use RAG collections (not file uploads). Sync from Notion via integration. Organize into collections (System, Department). No Master Retrieval file needed (unlike CustomGPT/Gemini).

**"Should I enable Q&A or use inline references?"** → Enable Q&A for most copilots (searches for relevant snippets). Use inline references (#) only for critical system files that must always be available (counts toward token limit).

**"What temperature should I use?"** → Compliance/HR/CS: 0.2-0.4 (strict adherence). Marketing/Content: 0.7-0.9 (creative). General: 0.5-0.6.

**"How do I automate multi-step processes?"** → Use workflows with triggers (manual, scheduled, Slack, meeting ended). Actions: generate text, search KB, send email/Slack, HubSpot updates, export files.

**"How do I deploy to Slack/Teams?"** → Use External Deployments feature. Configure permissions. Update registry with deployment metadata.

**"What's the difference between Cassidy and CustomGPT for knowledge?"** → Cassidy: RAG system, automatic indexing, no file limits, semantic search. CustomGPT: File uploads, 10-20 file limit, requires Master Retrieval files.

**Knowledge Base Decision:**

- **RAG (Cassidy default):** Use for all knowledge - automatically indexed, semantic search, no file limits
- **Answer Hubs:** Use for curated FAQ-style responses (e.g., "What is XBTO's vacation policy?")
- **Standard Collections:** Use for general knowledge files (KNW_, REF_)
**Assistant Configuration Decision:**

- **Q&A enabled:** Assistant searches knowledge base automatically (recommended for most copilots)
- **Q&A disabled:** Assistant only uses content explicitly referenced in instructions
- **Advanced settings:** Use for fine-tuning temperature, token limits, or inline document references
**Workflow Decision:**

- **Need automation:** Use workflows for multi-step processes (e.g., "Prep onboarding pack")
- **Need integration:** Use workflows to connect to HubSpot, Slack, Notion, etc.
- **Need scheduled tasks:** Use scheduled triggers for recurring automation
**Deployment Decision:**

- **Internal team:** Cassidy chat interface (default)
- **Slack/Teams:** Deploy assistant to Slack/Teams for team-wide access
- **External:** Embed or API for client-facing applications
---

## Quick Start: Building Your First Cassidy Assistant (5-Minute Guide)

**Step 1: Create Assistant** 1. Navigate to Assistants page in Cassidy dashboard 2. Click "Create Assistant" 3. Name: `Assistant_[Dept]_[UseCase]_Cassidy_v1` (use version numbers, not `_Live`)

**Step 2: Configure Knowledge Base** 1. Attach System collection (contains `KNW_System_Communication-and-Behavior-Standards.md`) 2. Attach Department collection (e.g., MK Marketing, BU Business) 3. Verify collections sync from Notion (not manual upload)

**Step 3: Write Instructions** 1. Start with System Dependencies header: `**System Dependencies:** Inherit KNW_System_Communication-and-Behavior-Standards.md` 2. Add Role, Core Philosophy, Knowledge Base Structure, Response Protocol 3. Keep under 24,000 tokens (check in Cassidy UI) 4. Enable Q&A feature (recommended for most copilots)

**Step 4: Configure Settings** 1. **Model:** Claude 4.5 Sonnet (creative+compliance) or GPT-5.1 (complex reasoning) 2. **Temperature:** 0.2-0.4 (compliance/HR/CS) or 0.7-0.9 (marketing/creative) 3. **Tools:** Enable Data Analysis, Web Search, Image Generation as needed 4. **Q&A:** Enable (searches knowledge base automatically)

**Step 5: Test & Deploy** 1. Test in Cassidy chat with sample queries 2. Verify citations point to correct knowledge files 3. Deploy to Slack/Teams if team-wide access needed 4. Update registry with deployment metadata

**See:** Section 2 (Assistants) and Section 9 (XBTO-Specific Best Practices) for detailed guidance.

---

## 1. Knowledge Base (RAG System)

**Key Difference from CustomGPT/Gemini:**

- **Cassidy:** RAG (Retrieval-Augmented Generation) - knowledge automatically indexed, semantic search, no file upload limits
- **CustomGPT/Gemini:** File uploads with limits (10-20 files), requires Master Retrieval files
**How It Works:**

- Knowledge organized into **collections** (folders)
- Collections mirror Notion hierarchy (sync via integration recommended)
- **Semantic search** powers answer relevance (no need for Master Retrieval files)
- Files stay **atomic** (KNW_ and REF_ naming) for optimal search
**Best Practices:**

- **Sync from Notion:** Use integration rather than manual upload to keep Cursor → Notion → Cassidy aligned
- **Permissions:** Collection-level permissions mirror Notion access (Hub vs departmental)
- **File size:** Keep files under 2,000-character blocks to avoid API truncation
- **Duplicates:** Delete duplicates in Notion before syncing to prevent conflicting references
**Supported Formats:**

- Markdown, Office docs, PDFs, meeting transcripts, websites
- Third-party connectors: Drive, SharePoint, Slack, ServiceNow, Gong, Jira, Box, etc.
**Document Verification:**

- Use Cassidy's "document verification" workflow before going live
- Ensures accuracy and relevance of knowledge base documents
**Answer Hubs:**

- Create curated FAQ-style knowledge bases for assistants
- Use when you need specific, curated responses (vs. general knowledge search)
**Source:** [Cassidy Knowledge Base Documentation](https://docs.cassidyai.com/en/collections/9119769-knowledge-base)

---

## 2. Assistants (Core Building Block)

**What Each Assistant Includes:**

- Instructions (behavior rules)
- Model settings (base model, temperature, token limits)
- Attached knowledge collections
- Optional workflows
- Tools (data analysis, web search, image generation, HubSpot connector, etc.)
**Naming Convention:**

- Use folder-based organization with role-based permissions (teamwide vs. private)
- Recommended: `Assistant_[Dept/UseCase]_Cassidy_v1` (use version numbers, not `_Live`)
**Advanced Model Settings:**

- **Max Prompt Tokens:** Controls input/output length and memory (shared for prompt + completion)
  - Higher tokens = longer conversations, better memory of earlier messages   - Set based on base model token limits

- **Temperature:** Controls randomness (0-1 scale)
  - **Lower (0.2-0.4):** Non-creative tasks, strict adherence to instructions (recommended for compliance, HR, CS)   - **Higher (0.7-0.9):** Creative tasks, dynamic results (marketing, content generation)

- **Referencing items in instructions:** Use "#" to inline knowledge base items directly in instructions
  - **Important:** Inline items count toward token limit (entire file added to every message)   - Use sparingly - better to use Q&A feature for most knowledge access

**Q&A Feature:**

- **Enabled (recommended):** Assistant automatically searches knowledge base with every request
  - Searches for relevant snippets based on question   - Still searches even if items referenced in instructions

- **Disabled:** Assistant only accesses content explicitly referenced in instructions
  - Use only if you want strict control over knowledge access

**Tools Available:**

- **Data Analysis:** Analyze Excel, CSV files, interpret data
- **Web Search:** Search internet for information
- **Image Generation:** Generate images based on requests
- **Call Workflow:** Execute workflows directly within assistant conversations
- **HubSpot Tool:** Connect to HubSpot data within conversations
**Deployment Options:**

- **Cassidy Chat:** Default internal interface
- **Slack:** Integrate assistants into Slack
- **Microsoft Teams:** Integrate into Teams
- **Google Chat:** Integrate into Google Chat workspace
- **Embed:** Embed on website
- **API:** Integrate into applications
**Source:** [Cassidy Assistants Documentation](https://docs.cassidyai.com/en/collections/9119773-assistants) | [Advanced Model Settings](https://docs.cassidyai.com/en/articles/10328157-configuring-advanced-model-settings) | [Tools](https://docs.cassidyai.com/en/collections/13751058-tools) | [External Deployments](https://docs.cassidyai.com/en/collections/13751059-external-deployments)

---

## 3. Workflows (Automation Engine)

**What Workflows Do:**

- Low-code automation engine with triggers and actions
- Automate multi-step processes (e.g., "Prep onboarding pack", "Generate competitor report")
- Connect assistants to external systems (HubSpot, Slack, Notion, etc.)
**Triggers Available:**

- **Manual:** Run workflow on demand
- **Scheduled:** Recurring automation (daily, weekly, etc.)
- **Slack Message:** Trigger on Slack message
- **Meeting Ended:** Trigger when meeting ends (summarize, update CRM)
- **Email:** New email received (Gmail, Outlook)
- **Calendar:** New or updated calendar event (Google, Outlook)
- **Webhook:** External system triggers workflow
- **Zapier:** Integrate with Zapier
- **HubSpot/Salesforce:** Record created or updated
- **Zendesk:** New or updated ticket
- **Teams:** Channel message or chat message
**Key Actions:**

- **Generate Text:** Use Cassidy Assistant to generate text
- **Search Knowledge Base:** Query knowledge base within workflow
- **Send Email/Slack:** Send notifications or messages
- **HubSpot/Salesforce:** Look up, create, or update records
- **Export:** Export as PDF, Word, Excel, CSV
- **Request Approval:** Pause workflow for human approval
- **Loop:** Iterate over data
- **Research Agent:** Multi-step research tasks
- **Run Code:** Execute custom code
- **Paths:** Conditional branching logic
**Best Practices:**

- **Document workflows:** Always document workflows invoked by assistants (name, owner, trigger)
- **Test failure modes:** Test what happens with missing variables, unauthorized integrations
- **Use structured output:** Configure specific data formats for workflow outputs
- **Set fallback values:** Configure default values for variables when data is missing
- **Hide actions:** Hide specific actions from workflow results (cleaner output)
**Workflow Governance:**

- Document which assistants call which workflows
- Use departmental service accounts for integrations (e.g., hr@, marketing@) so auth doesn't break if individual leaves
- Test workflows before connecting to assistants
**Common Workflow Examples:**

**Example 1: Onboarding Pack Generator** ``` Trigger: Manual (user clicks "Run workflow") Actions: 1. Generate Text (using Assistant) → "Create onboarding pack for [new_hire_name]" 2. Search Knowledge Base → Find relevant SOPs and policies 3. Export → Save as PDF 4. Send Email → Send to HR with PDF attachment 5. Update HubSpot → Create contact record for new hire ```

**Example 2: Daily Competitor Report** ``` Trigger: Scheduled (daily at 8 AM) Actions: 1. Web Search → "Latest news about [competitor_name]" 2. Generate Text (using Assistant) → "Summarize competitor news" 3. Send Slack → Post summary to #competitor-intel channel 4. Update HubSpot → Log activity in competitor account ```

**Example 3: Meeting Summary & CRM Update** ``` Trigger: Meeting Ended (from calendar integration) Actions: 1. Generate Text (using Assistant) → "Summarize meeting: [meeting_transcript]" 2. Extract Entities → Pull out action items, decisions, attendees 3. Update HubSpot → Create/update deal, log activity, assign tasks 4. Send Email → Send summary to attendees 5. Request Approval → If deal value > $100K, request manager approval ```

**Code/Configuration Patterns:**

**Workflow Variable Setup:** ``` Variables:

- new_hire_name (text input)
- department (dropdown: HR, BD, CS, MK)
- start_date (date picker)
- manager_email (text input)
Fallback Values:

- department: "HR" (default)
- start_date: Today's date
```

**Conditional Branching:** ``` IF department == "BD":   → Use BD onboarding template   → Attach BD knowledge collection   → Route to BD manager ELSE IF department == "CS":   → Use CS onboarding template   → Attach CS knowledge collection   → Route to CS manager ELSE:   → Use generic onboarding template   → Attach System collection only ```

**Source:** [Cassidy Workflows Documentation](https://docs.cassidyai.com/en/collections/9119782-workflows) | [Triggers & Actions](https://docs.cassidyai.com/en/collections/9119873-triggers-actions)

---

## 4. Use Cases (Patterns to Follow)

**Marketing:**

- Repurpose blog posts into social media content
- Draft on-brand content
- Write content based on internal documents
- Analyze landing pages
**Customer Support:**

- Respond to customer support inquiries
- Reply to customers in email app
- Prioritize critical Zendesk tickets to Slack
- Respond to Zendesk tickets automatically
**Strategy:**

- Analyze competitor offerings
- Auto-generate weekly competitor news reports
- Auto-generate daily industry reports
**Sales & Business Development:**

- Draft LinkedIn-enhanced cold sales emails
- Write personalized cold emails
- Respond to RFPs instantly
- Automatically score leads
- Automatically fill security questionnaires
**HR & Internal:**

- Answer employee HR questions with chatbot
- Answer questions in Slack automatically
- Train new employees on company SOPs
**Data Analysis:**

- Perform complex data analysis
- Gather insights on Excel and CSV files
**Source:** [Cassidy Use Cases](https://docs.cassidyai.com/en/collections/9119784-use-cases)

---

## 5. Integrations (Connect External Systems)

**Key Integrations for XBTO:**

- **Notion:** Sync knowledge base (recommended - keeps Cursor → Notion → Cassidy aligned)
- **Slack:** Deploy assistants, trigger workflows on messages
- **HubSpot:** Connect to CRM data, update records, trigger on record changes
- **Google Drive:** Access documents, sync files
- **Microsoft 365:** Access Outlook, Teams, SharePoint
- **Zendesk:** Respond to tickets, trigger on ticket updates
**Integration Best Practices:**

- **Use service accounts:** Use departmental service accounts (hr@, marketing@) for integrations
  - Prevents auth breakage if individual team member leaves

- **Scope permissions:** Each integration can be scoped per assistant/workflow
- **Document tokens/owners:** Document integration tokens and owners so revocation doesn't break production
- **Test permissions:** Verify permissions align with departmental access (HR assistants shouldn't see BD knowledge, etc.)
**Integration Setup Step-by-Step:**

**Notion Integration (Recommended for Knowledge Base):** 1. **Navigate to Integrations:** Settings → Integrations → Notion 2. **Connect Account:** Click "Connect Notion" → Authorize Cassidy access 3. **Select Workspace:** Choose XBTO workspace 4. **Map Collections:**    - System collection → Notion "All_System" folder    - MK Marketing collection → Notion "MK_Marketing" folder    - BU Business collection → Notion "BU_Business" folder 5. **Set Sync Frequency:** Real-time (recommended) or scheduled 6. **Verify Sync:** Check Cassidy Knowledge Base → Collections → Verify files appear 7. **Test:** Upload test file to Notion → Verify appears in Cassidy within 1-2 minutes

**Slack Integration (For Team Deployment):** 1. **Navigate to Integrations:** Settings → Integrations → Slack 2. **Install App:** Click "Add to Slack" → Authorize permissions 3. **Select Workspace:** Choose XBTO Slack workspace 4. **Configure Channels:** Select which channels assistants can access 5. **Set Permissions:** Team-wide (all channels) or specific channels only 6. **Deploy Assistant:** Assistant settings → External Deployments → Slack → Select channels 7. **Test:** Send message to assistant in Slack → Verify response

**HubSpot Integration (For CRM Automation):** 1. **Navigate to Integrations:** Settings → Integrations → HubSpot 2. **Connect Account:** Click "Connect HubSpot" → Authorize OAuth 3. **Select Properties:** Choose which HubSpot properties to sync (contacts, deals, companies) 4. **Set Permissions:** Read-only vs read-write (workflows can update records) 5. **Configure Workflows:** Use HubSpot actions in workflows (lookup contact, create deal, update company) 6. **Test:** Run test workflow → Verify HubSpot record created/updated

**Google Drive Integration (For Document Access):** 1. **Navigate to Integrations:** Settings → Integrations → Google Drive 2. **Connect Account:** Click "Connect Google" → Authorize access 3. **Select Folders:** Choose which Drive folders to sync to knowledge base 4. **Set Sync Frequency:** Real-time or scheduled (daily, weekly) 5. **Verify Sync:** Check Knowledge Base → Collections → Verify Drive files appear 6. **Test:** Upload test document to Drive → Verify appears in Cassidy

**Best Practices for All Integrations:**

- **Use Service Accounts:** Create departmental service accounts (hr@, marketing@) for integrations
- **Document Credentials:** Log integration tokens and owners in registry
- **Test Permissions:** Verify integration works with test user account
- **Monitor Status:** Check integration health dashboard regularly
- **Set Alerts:** Configure notifications if integration fails
**Source:** [Cassidy Integrations](https://docs.cassidyai.com/en/collections/9119802-integrations)

---

## 6. Security & Data Policy

**Key Security Features:**

- **SOC 2 Type II compliant:** Independent third-party audit validates security standards
- **Collection-level permissions:** Control access at knowledge base collection level
- **Assistant permissions:** Role-based access control for assistants (teamwide vs. private)
- **Workflow permissions:** Control who can create, edit, and run workflows
- **Secret storage:** Securely store API keys and passwords in workflows
**Data Protection:**

- Comprehensive approach ensures safeguarding of all data
- Upholds confidentiality and integrity
- Contact [email protected] for security inquiries
**Best Practices:**

- **Align permissions:** Mirror Notion access controls in Cassidy (Hub knowledge vs. departmental)
- **Use service accounts:** Avoid personal accounts for integrations
- **Document access:** Document which assistants have access to which collections
- **Regular audits:** Review permissions periodically
**Source:** [Cassidy Data & Security Policy](https://docs.cassidyai.com/en/articles/8791736-cassidy-data-security-policy)

---

## 7. Platform Comparison: Cassidy vs CustomGPT/Gemini

**Knowledge Management:**

- **Cassidy:** RAG system, automatic indexing, semantic search, no file limits, collections-based
- **CustomGPT/Gemini:** File uploads, 10-20 file limits, requires Master Retrieval files for routing
**Instructions:**

- **Cassidy:** ≤24,000 tokens, supports inline knowledge base references with "#", Q&A feature for automatic search
- **CustomGPT/Gemini:** ≤8,000 characters, no inline references, must upload all knowledge files
**Deployment:**

- **Cassidy:** Native Slack/Teams/Embed/API deployment, workflows for automation
- **CustomGPT/Gemini:** Platform-specific deployment, limited automation
**Workflows:**

- **Cassidy:** Native workflow engine with 50+ actions, triggers, integrations
- **CustomGPT/Gemini:** Limited to OpenAPI schemas, no native workflow engine
**When to Use Cassidy:**

- Internal team use (RAG knowledge base advantage)
- Need automation/workflows
- Need Slack/Teams integration
- Large knowledge bases (>20 files)
- Need scheduled/recurring tasks
**When to Use CustomGPT/Gemini:**

- External client-facing (simpler deployment)
- Small knowledge bases (≤10 files)
- No automation needed
- Cost-sensitive (Cassidy may be more expensive)
---

## 8. Common AI Query Scenarios (For Cursor Retrieval)

**Scenario 1: "I'm building a new Cassidy assistant, what do I need to know?"** → Reference: Section 2 (Assistants), Section 9 (XBTO-Specific Best Practices). Key: System collection required, Q&A enabled, temperature based on use case, version numbering (_v1, not _Live).

**Scenario 2: "How do I connect Cassidy to Notion?"** → Reference: Section 5 (Integrations - Notion). Key: Use Notion integration to sync knowledge, keeps Cursor → Notion → Cassidy aligned, collection-level permissions.

**Scenario 3: "Should I use workflows or assistant tools?"** → Reference: Section 3 (Workflows), Section 2 (Tools). Key: Workflows for multi-step automation, tools for simple lookups. Decision tree in Section 11.

**Scenario 4: "What's the difference between Cassidy RAG and CustomGPT file uploads?"** → Reference: Section 7 (Platform Comparison). Key: Cassidy = automatic indexing, no limits, no Master Retrieval needed. CustomGPT = file uploads, 10-20 limit, Master Retrieval required.

**Scenario 5: "How do I configure assistant for compliance vs creative tasks?"** → Reference: Section 2 (Advanced Model Settings - Temperature). Key: Compliance = 0.2-0.4, Creative = 0.7-0.9, General = 0.5-0.6.

**Scenario 6: "I need to automate onboarding - how?"** → Reference: Section 3 (Workflows), Section 4 (Use Cases - HR). Key: Create workflow with triggers (manual or scheduled), actions (generate text, send email, update HubSpot), call from assistant.

**Scenario 7: "How do I deploy assistant to Slack?"** → Reference: Section 2 (External Deployments), Section 5 (Integrations - Slack). Key: Use External Deployments feature, configure permissions, update registry.

**Scenario 8: "What permissions do I need to set?"** → Reference: Section 6 (Security), Section 1 (Knowledge Base - Permissions). Key: Collection-level permissions mirror Notion access, use service accounts for integrations.

**Scenario 9: "How do I troubleshoot assistant not finding knowledge?"** → Reference: Section 10 (Common Gotchas). Key: Check Q&A enabled, verify collection permissions, check for duplicate files, verify Notion sync.

**Scenario 10: "What's the file naming convention for Instructions files?"** → Reference: Section 9 (XBTO-Specific - File Structure). Key: `Instructions_Cassidy_[Copilot-Name]_v1.md` (version numbers, NOT `_Live` or `_FINAL`).

---

## 9. XBTO-Specific Best Practices

**Knowledge Base:**

- **Sync from Notion:** Use Notion integration to sync knowledge (keeps Cursor → Notion → Cassidy aligned)
- **Atomic files:** Keep KNW_ and REF_ files atomic for optimal semantic search
- **Collection structure:** Mirror Notion hierarchy (System, Department collections)
- **Permissions:** Align with Notion access (Hub knowledge vs. departmental)
**Assistant Configuration:**

- **System collection:** Always attach System collection with `KNW_System_Communication-and-Behavior-Standards.md`
- **Q&A enabled:** Enable Q&A for most copilots (automatic knowledge search)
- **Temperature:** Lower (0.2-0.4) for compliance/HR/CS, higher (0.7-0.9) for marketing
- **Model selection:** Claude 4.5 Sonnet for creative+compliance, GPT-5.1 for complex reasoning
**Workflows:**

- **Document workflows:** Always document which assistants call which workflows
- **Service accounts:** Use departmental service accounts for integrations
- **Test failure modes:** Test what happens with missing variables, unauthorized access
**Deployment:**

- **Internal:** Cassidy chat interface (default)
- **Team-wide:** Deploy to Slack/Teams for departmental access
- **Registry:** Update `README_Cassidy-Agent-Registry.md` with deployment metadata
**File Structure:**

- **Location:** `XBTO AI/2_Assistants-and-Agents/[Dept]/[Copilot-Name]/Cassidy/`
- **Instructions:** `Instructions_Cassidy_[Copilot-Name]_v1.md` (version numbers: _v1, _v2, _v3 - NEVER use `_Live` or `_FINAL`)
- **Working Files:** `Working-Files/` for drafts and analysis
- **Version Control:** Highest version number = active file, old versions go to `Working-Files/`
---

## 10. Common Gotchas & Troubleshooting

### Error Messages & Solutions

**Error: "Assistant not finding knowledge"**

- **Check 1:** Q&A feature enabled? (Settings → Q&A toggle)
- **Check 2:** Knowledge collections attached? (Settings → Knowledge Base)
- **Check 3:** Collection permissions correct? (Verify user has access)
- **Check 4:** Notion sync working? (Check integration status)
- **Solution:** Enable Q&A, verify collections attached, check permissions, re-sync from Notion
**Error: "Token limit exceeded"**

- **Check 1:** Instructions file too long? (Should be ≤24K tokens for Cassidy)
- **Check 2:** Inline references (#) in instructions? (Each inline file counts toward tokens)
- **Solution:** Reduce instructions length, remove inline references (use Q&A instead), increase Max Prompt Tokens if needed
**Error: "Workflow not executing"**

- **Check 1:** Workflow permissions correct? (User must have access)
- **Check 2:** Variables defined? (Check for missing variables)
- **Check 3:** Integration auth valid? (Service account still active?)
- **Solution:** Verify permissions, set fallback values for variables, check service account status
**Error: "Assistant giving inconsistent responses"**

- **Check 1:** Temperature too high? (Lower to 0.2-0.4 for consistency)
- **Check 2:** Instructions ambiguous? (Clarify response protocol)
- **Check 3:** Multiple knowledge sources conflicting? (Check for duplicate files)
- **Solution:** Lower temperature, clarify instructions, remove duplicate knowledge files
**Error: "Slack/Teams deployment not working"**

- **Check 1:** Assistant permissions set? (Team-wide vs private)
- **Check 2:** Integration configured? (Slack/Teams app installed?)
- **Check 3:** Deployment enabled? (Settings → External Deployments)
- **Solution:** Verify permissions, reinstall integration, enable deployment
**Error: "Knowledge base not syncing from Notion"**

- **Check 1:** Notion integration connected? (Settings → Integrations)
- **Check 2:** Collection mapped correctly? (Verify Notion page → Cassidy collection)
- **Check 3:** Permissions in Notion? (Cassidy service account has access)
- **Solution:** Reconnect integration, verify collection mapping, check Notion permissions
### Troubleshooting Flowcharts

**Assistant not responding correctly?** ``` 1. Check Q&A enabled?    → NO: Enable Q&A    → YES: Continue

2. Check knowledge collections attached?    → NO: Attach collections    → YES: Continue

3. Check instructions clear?    → NO: Clarify instructions    → YES: Continue

4. Check temperature appropriate?    → Too high: Lower to 0.2-0.4    → Too low: Raise to 0.5-0.6    → Appropriate: Check knowledge files

5. Check for duplicate knowledge files?    → YES: Remove duplicates    → NO: Check permissions

6. Check collection permissions?    → Incorrect: Fix permissions    → Correct: Contact support ```

**Workflow not working?** ``` 1. Check workflow exists and is accessible?    → NO: Create/verify workflow    → YES: Continue

2. Check variables defined?    → Missing: Add fallback values    → Defined: Continue

3. Check integration auth?    → Invalid: Re-authenticate    → Valid: Continue

4. Check workflow permissions?    → Incorrect: Fix permissions    → Correct: Test workflow manually

5. Test workflow manually?    → Fails: Check workflow logic    → Works: Check assistant configuration ```

**Knowledge Base Issues:**

- **Duplicate files:** Delete duplicates in Notion before syncing to prevent conflicting references
- **Large files:** Keep files under 2,000-character blocks to avoid API truncation
- **Permissions:** Verify collection permissions match Notion access
**Assistant Configuration Issues:**

- **Inline references:** Inline knowledge base items in instructions count toward token limit (use sparingly)
- **Q&A vs inline:** Q&A searches for snippets, inline adds entire file to every message
- **Temperature:** Too high = inconsistent responses, too low = robotic responses
**Workflow Issues:**

- **Missing variables:** Always set fallback values for workflow variables
- **Integration auth:** Use service accounts to prevent breakage when team members leave
- **Documentation:** Document workflow triggers and owners for maintenance
**Deployment Issues:**

- **Permissions:** Verify assistant permissions before deploying to Slack/Teams
- **Registry:** Always update registry with deployment metadata
---

## 11. Quick Decision Trees

**Should I use Cassidy or CustomGPT/Gemini?**

- Need RAG knowledge base? → Cassidy
- Need workflows/automation? → Cassidy
- Need Slack/Teams integration? → Cassidy
- External client-facing only? → CustomGPT/Gemini
- Small knowledge base (≤10 files)? → Either (consider cost)
**Should I enable Q&A or use inline references?**

- Most knowledge access? → Q&A enabled (searches for relevant snippets)
- Need specific file always available? → Inline reference (but counts toward tokens)
- Best practice: Q&A enabled + inline only for critical system files
**Should I use workflows or assistant tools?**

- Need multi-step automation? → Workflows
- Need scheduled/recurring tasks? → Workflows
- Need simple data lookup? → Assistant tools (HubSpot, web search)
- Need one-off actions? → Assistant tools
**What temperature should I use?**

- Compliance, HR, CS (strict adherence)? → 0.2-0.4
- Marketing, content (creative)? → 0.7-0.9
- General use? → 0.5-0.6
---

## Source Links

**Primary Documentation:**

- [Cassidy Help Center](https://docs.cassidyai.com/en/)
- [Knowledge Base](https://docs.cassidyai.com/en/collections/9119769-knowledge-base)
- [Assistants](https://docs.cassidyai.com/en/collections/9119773-assistants)
- [Workflows](https://docs.cassidyai.com/en/collections/9119782-workflows)
- [Integrations](https://docs.cassidyai.com/en/collections/9119802-integrations)
- [Use Cases](https://docs.cassidyai.com/en/collections/9119784-use-cases)
- [Tools](https://docs.cassidyai.com/en/collections/13751058-tools)
- [External Deployments](https://docs.cassidyai.com/en/collections/13751059-external-deployments)
- [API Documentation](https://app.cassidyai.com/api-docs)
- [Security Policy](https://docs.cassidyai.com/en/articles/8791736-cassidy-data-security-policy)
---

**Last Updated:** 2025-11-29 **Maintained By:** MC **Review Frequency:** Quarterly (or when platform features change)

