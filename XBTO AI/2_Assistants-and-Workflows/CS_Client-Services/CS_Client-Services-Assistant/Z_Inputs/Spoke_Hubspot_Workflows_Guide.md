# HubSpot: Workflows Guide

### Overview

Workflows are a powerful automation tool in HubSpot used to streamline processes and eliminate manual pain points. They can be triggered based on various conditions and are integrated with other systems like Typeform.

### Onboarding Flow for Entities

Entities do not receive a direct Sumsub link. Instead, their onboarding is handled by a dedicated HubSpot workflow.

> ● **Workflow Name:** Typeform 🇦🇪/🇧🇲 (Corporate Onboarding)
>
> ● **Process:** After an entity completes the initial Typeform, this workflow triggers and sends them a fillable form via email.
>
> ● **Logic:** The workflow has three main branches:
>
> 1\. **No Restrictions (BMA):** For clients in unrestricted jurisdictions.
>
> 2\. **No Restrictions (UAE):** For UAE residents, sending a UAE-specific form.
>
> 3\. **Prohibited:** Leads from prohibited jurisdictions are automatically disqualified.
>
> ● **Maintenance:** This workflow must be manually updated if the **Country Risk Rating** document changes.
