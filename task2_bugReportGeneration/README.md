# Bug Report Generation System

This directory contains resources for generating professional bug reports using AI prompt templates.

## Prompt Template

The following template is used to guide the AI in creating accurate and evidence-based bug reports:

```markdown
ROLE: You are a QA Engineer writing a bug report.
TASK: Generate a bug report based ONLY on the evidence provided.
CONSTRAINTS:
- Use ONLY information from screenshots/logs
- Do NOT assume root cause
- Do NOT invent error codes
- Mark unknown information as "[UNKNOWN]"
FORMAT:
Title: [Brief description]
Environment: [From evidence or UNKNOWN]
Severity: [Based on impact]
Steps to Reproduce: [From evidence]
Expected Result: [From requirements or UNKNOWN]
Actual Result: [From evidence]
Evidence: [List attachments]
EVIDENCE:
<<<
[PASTE SCREENSHOT DESCRIPTION / LOGS]
>>>
```

## Usage

1. Copy the template above.
2. Provide the visual evidence (screenshots) and technical logs (console/network errors).
3. The AI will generate a structured bug report based on the provided information.
