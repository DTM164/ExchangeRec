---
File-Type: Checklist
Source-Type: Other
Last-Updated: 2025-11-09
Owner: Individual Productivity
---

# **Personalization Coach Copilot — Deployment Readiness Checklist**

## **Pre-Deployment Verification**

### **Instructions File**
- [ ] Instructions file includes system dependencies header
- [ ] System tone override section at top
- [ ] All three baselines (Custom Instructions, More About You, Occupation) included
- [ ] Workflow steps clearly defined
- [ ] Decision rules specified

### **Knowledge Files**
- [ ] System-level files ready for upload:
  - [ ] `98_System-Level/CustomGPT-Level_System-Requirements_Global.md`
  - [ ] `98_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`

### **Instructions Content**
- [ ] Copy contents of `Personalization-Coach-Copilot_Instructions.md`
- [ ] Paste into ChatGPT Instructions field

---

## **ChatGPT Deployment Steps**

1. **Upload System-Level Files** (2 files):
   - [ ] `98_System-Level/CustomGPT-Level_System-Requirements_Global.md`
   - [ ] `98_System-Level/CustomGPT-Level_Tone-of-Voice_and_System-Requirements.md`

2. **Instructions**:
   - [ ] Copy contents of `Personalization-Coach-Copilot_Instructions.md`
   - [ ] Paste into ChatGPT Instructions field

3. **Conversation Starter**:
   - [ ] Set: "Personalize my ChatGPT account using XBTO's official tone, voice, and style. Start with **Custom Instructions**, show me the current baseline, and ask what I'd change or add to make it fit me."

---

## **Post-Deployment Testing**

- [ ] Test workflow: Custom Instructions → More About You → Occupation
- [ ] Verify baseline text displays correctly
- [ ] Confirm edits apply immediately without confirmation prompts
- [ ] Test final output format (all three sections together)
- [ ] Verify tone matches XBTO brand guidelines

---

## **Notes**

- This copilot requires **no knowledge files** beyond system-level requirements
- All baselines are embedded in instructions
- Workflow is fully automated (no manual intervention needed)

