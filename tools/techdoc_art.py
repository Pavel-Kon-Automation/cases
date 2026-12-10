import asyncio, sys
sys.path.insert(0,'.')
from mobile import header_m, cover_m, render
from mono_cmp import monoize
from roundify import roundify
H = {
 'voice': [("Voice agent","Асистентка «Діана» (Happ)"),("System Prompt","Промпт агентки v1"),("Init tool","get_lead_context"),
           ("Post-call tool","save_qualification"),("Zoho CRM","Поля ліда і тригер"),("n8n Workflows","4 воркфлоу"),
           ("Testing","Тести і дзвінки"),("Prompt v1 → v2","Оптимізація промпту"),("AI Prompts","Промпти AI в n8n"),("Output","Формат post-call")],
 'sla':   [("AI Classifier","Системний промпт"),("Guardrails","Запобіжники після AI"),("Ticket Log","Журнал у Google Sheets"),("Escalation","Логіка ескалації")],
 'callqa':[("n8n Workflows","Воркфлоу й налаштування"),("QA Prompt","Промпт AI-аналітика"),("Email Prompt","Лист клієнту"),
           ("Score Log","Журнал оцінок"),("Telegram","Алерти й погодження")],
 'email': [("Business","Бізнес і задача"),("Architecture","Воркфлоу і P1–P4"),("AI Classifier","Системний промпт"),
           ("Guardrails","Запобіжники в коді"),("AI Analyst","Промпт аналітика в чаті"),("Testing","Тести класифікації"),("Fixes","Помилки та виправлення")],
}
COV = {'voice':["🛠 Tech Docs","Happ.tools","System Prompt","Zoho CRM","n8n"],
       'sla':["🛠 Tech Docs","AI Classifier","Chain of Thought","SLA","Escalation"],
       'callqa':["🛠 Tech Docs","Deepgram","QA Prompt","Google Sheets","Telegram"],
       'email':["🛠 Tech Docs","AI Classifier","P1–P4","Guardrails","AI Analyst"]}
jobs=[]
for k,secs in H.items():
    for i,(en,sub) in enumerate(secs,1):
        jobs.append((f"td_{k}_s{i}", header_m(str(i),en,sub),1100,210))
    jobs.append((f"td_{k}_cover", cover_m(COV[k]),1800,360))
jobs=[(n,monoize(h,"ibm-plex-mono",True),w,hh) for n,h,w,hh in jobs]
asyncio.run(render(jobs))
import pathlib
pathlib.Path('out/td').mkdir(exist_ok=True)
for n,_,_,_ in jobs:
    if 'cover' in n: pathlib.Path(f'out/td/{n}.png').write_bytes(pathlib.Path(f'out/m/{n}.png').read_bytes() if pathlib.Path(f'out/m/{n}.png').exists() else pathlib.Path(f'out/{n}.png').read_bytes())
    else: roundify(f'out/m/{n}.png' if pathlib.Path(f'out/m/{n}.png').exists() else f'out/{n}.png', f'out/td/{n}.png')
print(len(jobs))
