import asyncio, sys, pathlib
sys.path.insert(0,'.')
from mobile import header_m, render
from mono_cmp import monoize
from roundify import roundify
H = {
 'voice': [("Voice agent","Diana assistant (Happ)"),("System Prompt","Agent prompt v1"),("Init tool","get_lead_context"),
           ("Post-call tool","save_qualification"),("Zoho CRM","Lead fields & trigger"),("n8n Workflows","4 workflows"),
           ("Testing","Tests and calls"),("Prompt v1 → v2","Prompt optimization"),("AI Prompts","AI prompts in n8n"),("Output","Post-call format")],
 'sla':   [("AI Classifier","System prompt"),("Guardrails","Post-AI safeguards"),("Ticket Log","Google Sheets log"),("Escalation","Escalation logic")],
 'callqa':[("n8n Workflows","Workflows & settings"),("QA Prompt","AI QA analyst prompt"),("Email Prompt","Client email"),
           ("Score Log","Scores log"),("Telegram","Alerts & approvals")],
 'email': [("Business","Business & goal"),("Architecture","Workflows & P1–P4"),("AI Classifier","System prompt"),
           ("Guardrails","Code safeguards"),("AI Analyst","Chat analyst prompt"),("Testing","Classification tests"),("Fixes","Errors & fixes")],
}
jobs=[(f"tde_{k}_s{i}", monoize(header_m(str(i),en,sub),"ibm-plex-mono",True),1100,210) for k,s in H.items() for i,(en,sub) in enumerate(s,1)]
asyncio.run(render(jobs))
for n,*_ in jobs:
    src=pathlib.Path(f'out/m/{n}.png') if pathlib.Path(f'out/m/{n}.png').exists() else pathlib.Path(f'out/{n}.png')
    roundify(str(src), f'out/td/{n}.png')
print(len(jobs))
