import sys, types
pw=types.ModuleType('playwright'); pwa=types.ModuleType('playwright.async_api'); pwa.async_playwright=None
sys.modules['playwright']=pw; sys.modules['playwright.async_api']=pwa
sys.path.insert(0,'/home/claude/notion-art')
import mobile
from mono_cmp import monoize
J={'x_cover_support_merged':["📨 Email AI","Gmail","n8n","Google Sheets","Telegram"],
   'td_support_merged_cover':["🛠 Tech Docs","AI Classifier","P1–P4","Guardrails","SLA","Escalation","AI Analyst"]}
for n,t in J.items():
    open(f'/home/claude/notion-art/out/m/{n}.html','w').write(monoize(mobile.cover_m(t),"ibm-plex-mono",True))
