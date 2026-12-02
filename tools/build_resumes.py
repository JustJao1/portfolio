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
  "PT": {
    "title": "Desenvolvedor de Software Júnior | Full Stack",
    "location": "Brasil | Remoto ou presencial em Campinas, SP",
    "phone": "(16) 99169-0935",
    "summary": "Desenvolvedor de software júnior e criador do Meu Ritmo, um SaaS de organização pessoal e finanças. Tenho experiência prática em desenvolvimento web, APIs REST, bancos de dados e integrações. Uso IA como apoio à implementação, revisão de código, depuração e testes.",
    "heads": [
      "Resumo profissional",
      "Competências técnicas",
      "Experiência em projetos independentes",
      "Formação acadêmica",
      "Idiomas"
    ],
    "skills": [
      [
        "Linguagens",
        "TypeScript, JavaScript, Python, SQL"
      ],
      [
        "Frontend",
        "React, Next.js, HTML, CSS, Tailwind CSS"
      ],
      [
        "Backend e dados",
        "Node.js, APIs REST, webhooks, Supabase Auth/Storage, Cloudflare Workers, D1 (SQLite)"
      ],
      [
        "Qualidade e infraestrutura",
        "Git, GitHub Actions, CI/CD, Node Test Runner, Playwright, Docker Compose, Vercel"
      ],
      [
        "Android",
        "Gradle, distribuição de APK, armazenamento local"
      ]
    ],
    "projects": [
      [
        "Meu Ritmo — produto SaaS",
        "Desenvolvimento e manutenção · 2026 · <link href=\"https://meuritmo.net\" color=\"#1B6570\">meuritmo.net</link>",
        [
          "Desenvolvi uma aplicação web de organização pessoal e finanças com React, Next.js, TypeScript, Cloudflare Workers e D1.",
          "Integrei autenticação Supabase, controle de acesso, sessões e armazenamento; implementei pagamentos Pix via Asaas com webhook autenticado e ativação após confirmação da cobrança.",
          "Implementei agenda, rotinas, lembretes, orçamento, receitas e despesas, espaços compartilhados, cupons, exportação e administração.",
          "Automatizei verificações de código, build e testes em CI. Registro de 28/11/2026: <b>392 testes Node e 12 testes Playwright aprovados</b> (desktop e mobile); 71,92% de cobertura de linhas no escopo instrumentado.",
          "Realizei manutenção, depuração e correções; documentei arquitetura, decisões técnicas e limites de validação."
        ]
      ],
      [
        "Meu Ritmo App — Android",
        "Aplicativo complementar · 2026 · <link href=\"https://meuritmo.net/download\" color=\"#1B6570\">meuritmo.net/download</link>",
        [
          "Publiquei e mantive versões do APK, com módulo de notas offline e alarmes nativos, acesso à plataforma web e fluxo de atualização."
        ]
      ]
    ],
    "edu": [
      "<b>PUC-Campinas</b> | Engenharia de Software | Aprovado; ingresso previsto em 2027",
      "Ensino médio | Conclusão prevista em 2026"
    ],
    "lang": "Português: nativo | Inglês: intermediário",
    "evidence": "Código, arquitetura e evidências de CI"
  },
  "EN": {
    "title": "Junior Software Developer | Full Stack",
    "location": "Brazil | Remote or on-site in Campinas, SP",
    "phone": "+55 16 99169-0935",
    "summary": "Junior software developer and creator of Meu Ritmo, an independent personal planning and finance SaaS. Hands-on experience in web development, REST APIs, databases and integrations. I use AI tools to support implementation, code review, debugging and testing.",
    "heads": [
      "Professional Summary",
      "Technical Skills",
      "Independent Project Experience",
      "Education",
      "Languages"
    ],
    "skills": [
      [
        "Languages",
        "TypeScript, JavaScript, Python, SQL"
      ],
      [
        "Frontend",
        "React, Next.js, HTML, CSS, Tailwind CSS"
      ],
      [
        "Backend & data",
        "Node.js, REST APIs, webhooks, Supabase Auth/Storage, Cloudflare Workers, D1 (SQLite)"
      ],
      [
        "Quality & infrastructure",
        "Git, GitHub Actions, CI/CD, Node Test Runner, Playwright, Docker Compose, Vercel"
      ],
      [
        "Android",
        "Gradle, APK distribution, local storage"
      ]
    ],
    "projects": [
      [
        "Meu Ritmo — SaaS product",
        "Development and maintenance · 2026 · <link href=\"https://meuritmo.net\" color=\"#1B6570\">meuritmo.net</link>",
        [
          "Built a personal planning and finance web application using React, Next.js, TypeScript, Cloudflare Workers and D1.",
          "Integrated Supabase authentication, access control, sessions and storage; implemented Asaas Pix payments with authenticated webhooks and access activation after confirmed settlement.",
          "Developed scheduling, routines, reminders, budgets, income and expense tracking, shared spaces, coupons, data export and administration.",
          "Automated code checks, builds and CI tests. November 28, 2026 snapshot: <b>392 Node tests and 12 Playwright tests passed</b> (desktop and mobile); 71.92% line coverage in the instrumented scope.",
          "Maintained the application, investigated defects and documented architecture, technical decisions and validation limits."
        ]
      ],
      [
        "Meu Ritmo App — Android",
        "Companion application · 2026 · <link href=\"https://meuritmo.net/download\" color=\"#1B6570\">meuritmo.net/download</link>",
        [
          "Released and maintained APK builds with an offline notes and native alarms module, access to the web platform and an update flow."
        ]
      ]
    ],
    "edu": [
      "<b>PUC-Campinas</b> | Software Engineering | Admitted; expected entry in 2027",
      "High school | Expected completion in 2026"
    ],
    "lang": "Portuguese: native | English: intermediate",
    "evidence": "Source code, architecture and CI evidence"
  }
}

W,H=A4
ink='#222F39'; teal='#174A55'; muted='#40515A'; rule='#C9D9DC'; gold='#B9995E'
def build(lang, d, size=10.6, leading=13.7, secgap=12, pgap=8):
    out=Path(__file__).resolve().parent.parent/('Joao_Victor_Curriculo_PT.pdf' if lang=='PT' else 'Joao_Victor_Resume_EN.pdf')
    c=canvas.Canvas(str(out),pagesize=A4,invariant=1); c.setTitle('João Victor da Silva | '+('Currículo' if lang=='PT' else 'Resume')); c.setAuthor('João Victor da Silva')
    m=42; width=W-2*m; y=H-36
    def par(s, font='Lato', fs=size, ld=leading, color=ink, indent=0, gap=0):
        nonlocal y
        p=Paragraph(s,ParagraphStyle('x',fontName=font,fontSize=fs,leading=ld,textColor=HexColor(color),splitLongWords=0,spaceAfter=0))
        _,h=p.wrap(width-indent,1000);p.drawOn(c,m+indent,y-h);y-=h+gap
    def section(s):
        nonlocal y
        y-=secgap
        par(escape(s),'LatoHeavy',12.0,14.5,teal)
        y-=2; c.setStrokeColor(HexColor(rule));c.setLineWidth(.7);c.line(m,y,W-m,y);y-=5
    c.setFillColor(HexColor(teal));c.rect(m,y-3,width,3,fill=1,stroke=0);c.setFillColor(HexColor(gold));c.rect(m,y-3,45,3,fill=1,stroke=0);y-=11
    par('João Victor da Silva','LatoHeavy',28,34,teal,gap=5)
    par(escape(d['title']),'LatoBold',12.5,17,teal,gap=9)
    par(escape(d['location']),'Lato',10.2,13,muted)
    par('<link href="mailto:silva.joao.232334@gmail.com" color="#1B6570">silva.joao.232334@gmail.com</link>  |  '+escape(d['phone'])+'  |  <link href="https://github.com/JustJao1" color="#1B6570">github.com/JustJao1</link>  |  <link href="https://justjao1.vercel.app" color="#1B6570">justjao1.vercel.app</link>',fs=10.2,ld=13,color=muted)
    section(d['heads'][0]);par(escape(d['summary']))
    section(d['heads'][1])
    for k,v in d['skills']: par('<b>'+escape(k)+':</b> '+escape(v),gap=1.0)
    section(d['heads'][2])
    for i,(name,meta,bullets) in enumerate(d['projects']):
        if i:y-=pgap
        par('<b>'+escape(name)+'</b> <font color="#40515A" size="9.6"> | '+meta+'</font>',fs=11.1,ld=14.5,color=teal,gap=4)
        for b in bullets:
            c.setFillColor(HexColor(teal));c.circle(m+2,y-7,1.15,fill=1,stroke=0);par(b,indent=11,gap=3)
    section(d['heads'][3])
    for e in d['edu']:par(e,gap=1)
    section(d['heads'][4]);par(escape(d['lang']),gap=2)
    par(escape(d['evidence'])+': <link href="https://justjao1.vercel.app/#engineering" color="#1B6570">justjao1.vercel.app/#engineering</link> · <link href="https://github.com/JustJao1/meu-ritmo/actions/runs/46111126504" color="#1B6570">CI</link>',fs=9.8,ld=12.5,color=muted)
    print(lang,'bottom',y,'font',size,'leading',leading)
    assert y>=30, f'{lang} content overflows the page: {y}'
    c.showPage();c.save()
for lang,d in D.items():build(lang,d)
