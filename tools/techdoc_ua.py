import asyncio, sys, pathlib
sys.path.insert(0,'.')
from mobile import header_m, render
from mono_cmp import monoize
from roundify import roundify
H = {
 'voice': {1:("Голосовий агент","Асистентка «Діана» (Happ)"),2:("Системний промпт","Промпт агентки v1"),3:("Інструмент init","get_lead_context"),
           4:("Після дзвінка","save_qualification"),6:("Воркфлоу n8n","4 воркфлоу"),
           7:("Тестування","Тести і дзвінки"),8:("Промпт v1 → v2","Оптимізація промпту"),9:("AI-промпти","Промпти AI в n8n"),10:("Результат","Формат post-call")},
 'sla':   {1:("AI-класифікатор","Системний промпт"),2:("Запобіжники","Після відповіді AI"),3:("Журнал тікетів","Google Sheets"),4:("Ескалація","Логіка ескалації")},
 'callqa':{1:("Воркфлоу n8n","Воркфлоу й налаштування"),2:("QA-промпт","Промпт AI-аналітика"),3:("Лист клієнту","Промпт листа"),4:("Журнал оцінок","Google Sheets")},
 'email': {1:("Бізнес","Бізнес і задача"),2:("Архітектура","Воркфлоу і P1–P4"),3:("AI-класифікатор","Системний промпт"),
           4:("Запобіжники","Захист у коді"),5:("AI-аналітик","Промпт аналітика в чаті"),6:("Тестування","Тести класифікації"),7:("Виправлення","Помилки та виправлення")},
}
jobs=[(f"tdu_{k}_s{i}", monoize(header_m(str(i),t,s),"ibm-plex-mono",True),1100,210) for k,d in H.items() for i,(t,s) in d.items()]
asyncio.run(render(jobs))
for n,*_ in jobs:
    src=pathlib.Path(f'out/m/{n}.png') if pathlib.Path(f'out/m/{n}.png').exists() else pathlib.Path(f'out/{n}.png')
    roundify(str(src), f'out/td/{n}.png')
from PIL import Image
names=[n for n,*_ in jobs]
c=Image.new('RGBA',(1100*2,220*((len(names)+1)//2)),(25,25,25,255))
for j,n in enumerate(names): c.alpha_composite(Image.open(f'out/td/{n}.png'),((j%2)*1100,(j//2)*220))
c.resize((c.width//3,c.height//3)).save('/tmp/tdu.png')
print(len(jobs))
