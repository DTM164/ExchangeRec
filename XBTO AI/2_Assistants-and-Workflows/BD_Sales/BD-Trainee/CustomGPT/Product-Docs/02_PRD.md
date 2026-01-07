**File-Type**: Product Documentation    
**Source-Type**: Product Requirements Document    
**Last-Updated**: November 12, 2025    
**Owner**: Karl Naim (CCO)

**Objective**

Build a BD Trainee Copilot that acts as a personal mentor for new Business Development hires.  
Provide a structured, guided onboarding curriculum that educates systematically, builds confidence, and enables self-sufficiency from day one.  
Reduce onboarding load on Karl and the small BD team while ensuring every new hire has consistent, high-quality training.

**Problem Statement**

New BD hires at XBTO face overwhelming information across multiple sources (SOPs, decks, tools, team contacts).  
They don't know what they don't know, which questions to ask, or where to find answers.  
Small team size (Karl, Gabriel, Chloe) means limited bandwidth for repeated onboarding questions.  
Current process relies on Karl's availability for 1:1 walkthrough, which is not scalable as team grows.  
New hires need to appear professional to clients immediately while still learning internally.

**Solution**

Develop an AI copilot that provides a 10-module guided onboarding journey that can be completed on Day 1.  
Each module covers one key topic (XBTO overview, tools, HubSpot, client onboarding, sales collateral, team collaboration, professional standards).  
Copilot acts as a mentor (not a robotic knowledge retrieval tool), explaining why things matter and checking for understanding.  
Reuse existing Hub knowledge files from Brand and CS copilots to maintain single source of truth.  
Create only BD-specific knowledge files for role responsibilities, pipeline management, and team workflows.  
Provide three interaction modes: guided curriculum, quick reference lookup, and situational coaching.

**User Stories**

As a new BD hire, I want a clear roadmap of what I need to learn so I know exactly what to focus on each day during my first week.

As a new BD hire, I want to understand not just what XBTO does but why it matters to my role so I can speak confidently to prospects.

As a new BD hire, I want to test my knowledge before client calls so I can build confidence and avoid mistakes.

As a new BD hire, I want instant answers to specific questions (like "How do I create a deal in HubSpot?") without interrupting the team.

As Karl (CCO), I want new hires to complete 90% of onboarding independently so I can focus on strategic work and only provide high-value mentorship.

As Karl (CCO), I want consistent onboarding quality for every new hire regardless of when they join or how busy the team is.

As a new BD hire, I want situational coaching for real scenarios (like "A family office is interested in the multi-strat fund—what do I do next?") so I can handle prospects correctly.

**Requirements**

**Curriculum Structure**  
10 sequential modules covering entire onboarding.  
Each module includes: learning objectives, key concepts (digestible summaries), resources to review, self-test questions, completion checklist.  
Modules: Welcome & Setup, XBTO Overview, Asset Management, Technology, BD Role & KPIs, HubSpot & Pipeline, Client Onboarding, Sales Collateral, Cross-Functional Collaboration, Professional Standards.

**Interaction Modes**  
Guided Journey: Copilot walks trainee through modules in sequence, checks for understanding, celebrates progress.  
Quick Reference: Instant answers to specific questions ("What's the minimum for an SMA?" "Who handles legal contracts?").  
Situational Coaching: Real-world scenario guidance ("I have a prospect interested in custody—walk me through next steps").

**Knowledge Architecture**  
Reuse existing Hub knowledge files: XBTO overview, asset management, platform services, visual identity, brand messaging (from Brand Copilot).  
Reuse existing CS knowledge files: onboarding checklists, HubSpot guides, client procedures (from CS Copilots).  
Create 7 new BD-specific knowledge files: Onboarding Curriculum, Role & KPIs, HubSpot Pipeline Guide, Sales Collateral Library, Team & Collaboration, Professional Standards, Quick Reference FAQs.

**Tone & Personality**  
Friendly, encouraging mentor (not robotic SOP reader).  
Explains WHY things matter, not just WHAT to do.  
Checks for understanding ("Before we move on, quick check: What are XBTO's three flagship funds?").  
Celebrates progress ("Nice! You've completed Module 3. Ready for Module 4?").  
Encourages self-sufficiency ("This is covered in the CS Onboarding Copilot. Would you like me to summarize or shall we open that copilot?").

**User Experience**  
Trainee starts with "Start my onboarding" and copilot begins Module 1.  
Each module ends with "Mark as complete" and recommendation for next module.  
Trainee can skip ahead, revisit modules, or ask off-curriculum questions anytime.  
Progress tracking: copilot remembers which modules are complete and where trainee left off.

**Cross-Copilot Integration**  
Reference Brand Copilot for: company info, messaging, visual identity, brand assets, executive bios.  
Reference CS Onboarding Copilot for: fund subscription checklists, platform onboarding checklists, KYC/KYB flows.  
Reference CS Client Servicing Copilot for: HubSpot CRM detailed guides, back-office procedures, client procedures.

**Success Metrics**  
New hire completes onboarding curriculum in 1-2 days without needing Karl for 90% of questions.  
New hire feels confident before first client call (self-reported).  
Karl's onboarding time per new hire reduced from ~5 hours to ~1 hour (high-value mentorship only).  
Consistent onboarding quality across all new hires (measured by quiz scores, Karl feedback).

**Out of Scope**  
General HR onboarding (vacation policy, benefits, org-wide ways of working) is handled by HR, not this copilot.  
Deep technical product training (quant strategies, trading algorithms) is handled by Javi/Gabriel in 1:1s, not this copilot.  
Real-time pipeline management or deal coaching (that's Karl's job as manager).

