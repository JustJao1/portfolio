from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from pathlib import Path
from xml.sax.saxutils import escape
import subprocess

font_dir = Path('/usr/share/fonts/truetype/lato')
if not all((font_dir / f'Lato-{weight}.ttf').is_file() for weight in ('Regular','Bold','Heavy')):
    subprocess.run(['sudo','apt-get','update'],check=True)
    subprocess.run(['sudo','apt-get','install','-y','fonts-lato'],check=True)
for n,f in [('Lato','Lato-Regular.ttf'),('LatoBold','Lato-Bold.ttf'),('LatoHeavy','Lato-Heavy.ttf')]:
    pdfmetrics.registerFont(TTFont(n,str(font_dir/f)))
pdfmetrics.registerFontFamily('Lato',normal='Lato',bold='LatoBold')
D={
'PT': dict(title='Desenvolvedor de Software Júnior | Full Stack, Backend e Automação',location='São Carlos, SP, Brasil | Remoto; presencial em São Carlos e Campinas',phone='(16) 99169-0935',summary='Desenvolvedor de software júnior com experiência prática em aplicações web, SaaS, APIs REST e automação. Desenvolvo interfaces e serviços de backend, com autenticação, controle de acesso, pagamentos e bancos de dados. Atuo com testes, depuração, publicação e manutenção de aplicações. Utilizo IA como apoio à implementação, revisão de código e testes.',heads=['Resumo profissional','Competências técnicas','Experiência em projetos independentes','Formação acadêmica','Idiomas'],skills=[('Linguagens','TypeScript, JavaScript, Python'),('Backend e dados','Node.js, REST APIs, SQL, PostgreSQL, Supabase, SQLite, Cloudflare Workers'),('Frontend','React, Next.js, HTML, CSS, Tailwind CSS'),('Qualidade e entrega','Testes unitários, de integração e funcionais, Playwright, unittest, debugging, logs, Git, GitHub Actions, CI/CD, Docker Compose, Vercel'),('Outras ferramentas','Android, Gradle, Luau, automação de navegador, Excel, documentação técnica')],projects=[('Meu Ritmo e Meu Ritmo App','SaaS e Android · 2026 · <link href="https://meuritmo.net" color="#1B6570">meuritmo.net</link>',['Desenvolvi e publiquei uma plataforma de organização e finanças; implementei autenticação, permissões, Pix via Asaas e persistência de dados com React, TypeScript, Next.js, Supabase e Cloudflare.','Criei módulos de agenda, lembretes, receitas, despesas, orçamentos, espaços compartilhados, exportação de dados e administração.','Publiquei versões do APK Android com notas offline e alarmes nativos; investiguei falhas de interface e notificações, corrigi bugs e mantive atualizações.','CI documentada: <b>392 testes Node.js e 12 testes Playwright aprovados.</b>']),('Imovance e API Studio','Python, APIs e QA · 2026',['Implementei protótipos de gestão imobiliária e requisições REST com validação JSON: <b>15 e 12 testes aprovados</b>, respectivamente, e <b>91% de cobertura</b> no escopo medido do Imovance.']),('Traincore, Doc Intelligence e FlowEngine','Web e automação · 2026',['Traincore (beta): planejamento de treinos, biblioteca de exercícios, cronômetro e integração com IA.','Doc Intelligence e FlowEngine: extração de dados de PDF/XLSX e execução de fluxos JSON condicionais.']),('Pulse Monitor, Freight Connect e LinkPilot','Protótipos · 2026',['Pulse Monitor e Freight Connect: monitoramento HTTP, incidentes, busca de cargas e estimativas de custos.','LinkPilot: protótipo Windows para busca de ofertas de afiliados, agendamento e logs de erros; automação de publicação ainda não validada de ponta a ponta.','Criei bots, automações de navegador e planilhas para uma empresa privada e experimentos em Roblox Studio com Luau.'])],edu=['<b>PUC-Campinas</b> | Bacharelado em Engenharia de Software | Aprovado; ingresso previsto em 2027','Ensino médio | 3º ano; conclusão prevista em 2026'],lang='Português: nativo | Inglês: intermediário (leitura e escrita mais desenvolvidas que conversação)',evidence='Evidências técnicas e resultados de CI'),
'EN': dict(title='Junior Software Developer | Full Stack, Backend & Automation',location='São Carlos, SP, Brazil | Remote; on-site in São Carlos and Campinas',phone='+55 16 99169-0935',summary='Junior software developer with hands-on experience building web applications, SaaS products, REST APIs and automation tools. I develop user interfaces and backend services, including authentication, access control, payment integrations and database-backed features. I work on testing, debugging, deployment and maintenance, using AI-assisted tools for implementation, code review and testing.',heads=['Professional Summary','Technical Skills','Independent Project Experience','Education','Languages'],skills=[('Languages','TypeScript, JavaScript, Python'),('Backend & data','Node.js, REST APIs, SQL, PostgreSQL, Supabase, SQLite, Cloudflare Workers'),('Frontend','React, Next.js, HTML, CSS, Tailwind CSS'),('Quality & delivery','Unit, integration and functional testing, Playwright, unittest, debugging, logs, Git, GitHub Actions, CI/CD, Docker Compose, Vercel'),('Other tools','Android, Gradle, Luau, browser automation, Excel, technical documentation')],projects=[('Meu Ritmo & Meu Ritmo App','SaaS and Android · 2026 · <link href="https://meuritmo.net" color="#1B6570">meuritmo.net</link>',['Built and released a personal planning and finance platform; implemented authentication, access control, Asaas Pix payments and data persistence using React, TypeScript, Next.js, Supabase and Cloudflare.','Built scheduling, reminders, income and expense tracking, budgets, shared workspaces, data export and administration features.','Released Android APK versions with offline notes and native alarms; investigated UI and notification issues, fixed bugs and maintained updates.','Documented CI results: <b>392 Node.js tests and 12 Playwright tests passed.</b>']),('Imovance & API Studio','Python, APIs and QA · 2026',['Built property management and REST request prototypes with JSON validation: <b>15 and 12 tests passed</b>, respectively, with <b>91% coverage</b> in the measured Imovance scope.']),('Traincore, Doc Intelligence & FlowEngine','Web and automation · 2026',['Traincore (beta): workout planning, exercise library, rest timer and AI integration.','Doc Intelligence and FlowEngine: PDF/XLSX data extraction and conditional JSON workflow execution.']),('Pulse Monitor, Freight Connect & LinkPilot','Prototypes · 2026',['Pulse Monitor and Freight Connect: HTTP monitoring, incident tracking, freight search and cost estimation.','LinkPilot: Windows prototype for affiliate offer discovery, scheduling and error logging; publishing automation has not been validated end to end.','Created bots, browser and spreadsheet automations for a private business, and Roblox Studio experiments using Luau.'])],edu=['<b>PUC-Campinas</b> | Bachelor’s in Software Engineering | Admitted; expected entry in 2027','High school | Final year; expected completion in 2026'],lang='Portuguese: native | English: intermediate (reading and writing stronger than speaking)',evidence='Technical evidence and CI results')}
W,H=A4
ink='#222F39'; teal='#174A55'; muted='#40515A'; rule='#C9D9DC'; gold='#B9995E'
def build(lang, d, size=10.5, leading=14, secgap=10, pgap=7):
    out=Path(__file__).resolve().parent.parent/('Joao_Victor_Curriculo_PT.pdf' if lang=='PT' else 'Joao_Victor_Resume_EN.pdf')
    c=canvas.Canvas(str(out),pagesize=A4,invariant=1); c.setTitle('João Victor da Silva | '+('Currículo' if lang=='PT' else 'Resume')); c.setAuthor('João Victor da Silva')
    m=34; width=W-2*m; y=H-30
    def par(s, font='Lato', fs=size, ld=leading, color=ink, indent=0, gap=0):
        nonlocal y
        p=Paragraph(s,ParagraphStyle('x',fontName=font,fontSize=fs,leading=ld,textColor=HexColor(color),splitLongWords=0,spaceAfter=0))
        _,h=p.wrap(width-indent,1000);p.drawOn(c,m+indent,y-h);y-=h+gap
    def section(s):
        nonlocal y
        y-=secgap
        par(escape(s),'LatoHeavy',12.2,15,teal)
        y-=2; c.setStrokeColor(HexColor(rule));c.setLineWidth(.7);c.line(m,y,W-m,y);y-=5
    c.setFillColor(HexColor(teal));c.rect(m,y-3,width,3,fill=1,stroke=0);c.setFillColor(HexColor(gold));c.rect(m,y-3,45,3,fill=1,stroke=0);y-=11
    par('João Victor da Silva','LatoHeavy',25,29,teal,gap=2)
    par(escape(d['title']),'LatoBold',11.6,14.5,teal,gap=5)
    par(escape(d['location']),'Lato',10.2,13,muted)
    par('<link href="mailto:silva.joao.232334@gmail.com" color="#1B6570">silva.joao.232334@gmail.com</link>  |  '+escape(d['phone'])+'  |  <link href="https://github.com/JustJao1" color="#1B6570">github.com/JustJao1</link>  |  <link href="https://justjao1.vercel.app" color="#1B6570">justjao1.vercel.app</link>',fs=10.2,ld=13,color=muted)
    section(d['heads'][0]);par(escape(d['summary']))
    section(d['heads'][1])
    for k,v in d['skills']: par('<b>'+escape(k)+':</b> '+escape(v),gap=1.0)
    section(d['heads'][2])
    for i,(name,meta,bullets) in enumerate(d['projects']):
        if i:y-=pgap
        par('<b>'+escape(name)+'</b> <font color="#40515A" size="9.6"> | '+meta+'</font>',fs=11.1,ld=14,color=teal,gap=2)
        for b in bullets:
            c.setFillColor(HexColor(teal));c.circle(m+2,y-7,1.15,fill=1,stroke=0);par(b,indent=9,gap=2.1)
    section(d['heads'][3])
    for e in d['edu']:par(e,gap=1)
    section(d['heads'][4]);par(escape(d['lang']),gap=2)
    par(escape(d['evidence'])+': <link href="https://justjao1.vercel.app/#engineering" color="#1B6570">justjao1.vercel.app/#engineering</link>',fs=9.8,ld=12.5,color=muted)
    print(lang,'bottom',y,'font',size,'leading',leading)
    assert y>=18, f'{lang} content overflows the page: {y}'
    c.showPage();c.save()
for lang,d in D.items():build(lang,d)
