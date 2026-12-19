"""Regenerate the bilingual resumes using the currently published one-page layout."""
from pathlib import Path
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
TEAL = (0.09, 0.27, 0.30)
INK = (0.13, 0.18, 0.20)
MUTED = (0.26, 0.32, 0.34)
GOLD = (0.70, 0.58, 0.34)
RULE = (0.82, 0.86, 0.86)

# Common row positions and text for each language.
# (color, font, size, x, y, Portuguese, English)
ROWS = [
    (TEAL, True, 26.0, 35.0, 790.0, 'João Victor da Silva', 'João Victor da Silva'),
    (TEAL, True, 12.6, 35.0, 768.0, 'Desenvolvedor de Software Júnior | Full Stack, Backend e Automação', 'Junior Software Developer | Full Stack, Backend & Automation'),
    (MUTED, False, 10.6, 35.0, 749.0, 'São Carlos, SP, Brasil | Remoto; presencial em São Carlos e Campinas', 'São Carlos, SP, Brazil | Remote; on-site in São Carlos and Campinas'),
    (MUTED, False, 10.6, 35.0, 734.0, 'silva.joao.232334@gmail.com | (16) 99169-0935', 'silva.joao.232334@gmail.com | +55 16 99169-0935'),
    (TEAL, False, 10.6, 35.0, 719.0, 'github.com/JustJao1', 'github.com/JustJao1'),
    (TEAL, False, 10.6, 165.0, 719.0, 'justjao1.vercel.app', 'justjao1.vercel.app'),
    (TEAL, True, 13.0, 35.0, 696.0, 'Resumo profissional', 'Professional Summary'),
    (INK, False, 11.2, 35.0, 676.44, 'Desenvolvedor de software júnior com experiência prática em aplicações web, SaaS, APIs REST e', 'Junior software developer with hands-on experience building web applications, SaaS products,'),
    (INK, False, 11.2, 35.0, 661.88, 'automação. Desenvolvo interfaces e serviços de backend, integro autenticação, bancos de dados e', 'REST APIs and automation tools. I develop user interfaces and backend services, integrate'),
    (INK, False, 11.2, 35.0, 647.32, 'pagamentos e atuo com testes, depuração e publicação. Utilizo IA como apoio à implementação e', 'authentication, databases and payments, and work on testing, debugging and deployment. I use AI'),
    (INK, False, 11.2, 35.0, 632.76, 'revisão de código.', 'tools to support implementation and code review.'),
    (TEAL, True, 13.0, 35.0, 603.2, 'Competências técnicas', 'Technical Skills'),
    (INK, False, 11.2, 35.0, 583.64, 'Linguagens: TypeScript, JavaScript, Python, SQL', 'Languages: TypeScript, JavaScript, Python, SQL'),
    (INK, False, 11.2, 35.0, 569.08, 'Frontend: React, Next.js, HTML, CSS, Tailwind CSS', 'Frontend: React, Next.js, HTML, CSS, Tailwind CSS'),
    (INK, False, 11.2, 35.0, 554.52, 'Backend e dados: Node.js, APIs REST, PostgreSQL, Supabase, SQLite, Cloudflare Workers', 'Backend & data: Node.js, REST APIs, PostgreSQL, Supabase, SQLite, Cloudflare Workers'),
    (INK, False, 11.2, 35.0, 539.96, 'Qualidade e entrega: Playwright, unittest, testes unitários e de integração, Git, GitHub Actions, CI/CD,', 'Quality & delivery: Playwright, unittest, unit and integration testing, Git, GitHub Actions, CI/CD, Docker'),
    (INK, False, 11.2, 35.0, 525.4, 'Docker Compose, Vercel', 'Compose, Vercel'),
    (INK, False, 11.2, 35.0, 510.84, 'Mobile: Android, Gradle', 'Mobile: Android, Gradle'),
    (TEAL, True, 13.0, 35.0, 481.28, 'Projetos principais', 'Featured Projects'),
    (TEAL, True, 11.2, 35.0, 457.72, 'Meu Ritmo | SaaS · 2026 · meuritmo.net', 'Meu Ritmo | SaaS · 2026 · meuritmo.net'),
    (TEAL, False, 11.2, 35.0, 443.16, '•', '•'),
    (INK, False, 11.2, 47.0, 443.16, 'Desenvolvi e publiquei uma plataforma de organização pessoal e finanças com React, TypeScript,', 'Built and released a personal planning and finance platform using React, TypeScript, Next.js,'),
    (INK, False, 11.2, 47.0, 428.6, 'Next.js, Supabase e Cloudflare.', 'Supabase and Cloudflare.'),
    (TEAL, False, 11.2, 35.0, 414.04, '•', '•'),
    (INK, False, 11.2, 47.0, 414.04, 'Implementei autenticação, controle de acesso, pagamentos Pix via Asaas, agenda, rotinas e gestão', 'Implemented authentication, access control, Asaas Pix payments, scheduling, routines and'),
    (INK, False, 11.2, 47.0, 399.48, 'financeira.', 'financial management.'),
    (TEAL, False, 11.2, 35.0, 384.92, '•', '•'),
    (INK, False, 11.2, 47.0, 384.92, 'CI documentada: 392 testes Node.js e 12 testes Playwright aprovados.', 'Documented CI results: 392 Node.js tests and 12 Playwright tests passed.'),
    (TEAL, True, 11.2, 35.0, 363.36, 'Meu Ritmo App | Android · 2026', 'Meu Ritmo App | Android · 2026'),
    (TEAL, False, 11.2, 35.0, 348.8, '•', '•'),
    (INK, False, 11.2, 47.0, 348.8, 'Desenvolvi e publiquei o aplicativo complementar com alarmes nativos e notas offline; mantive', 'Built and released the companion Android app with native alarms and offline notes; maintained APK'),
    (INK, False, 11.2, 47.0, 334.24, 'versões APK e corrigi falhas de interface e notificações.', 'releases and resolved UI and notification issues.'),
    (TEAL, True, 11.2, 35.0, 312.68, 'SearchJobs | Plataforma web beta · 2026', 'SearchJobs | Beta web platform · 2026'),
    (TEAL, False, 11.2, 35.0, 298.12, '•', '•'),
    (INK, False, 11.2, 47.0, 298.12, 'Desenvolvi um radar global de vagas e cursos com integração de fontes externas, indexação de', 'Developed a global job and course discovery platform integrating external sources, listing indexing,'),
    (INK, False, 11.2, 47.0, 283.56, 'anúncios, filtros e interface multilíngue.', 'filters and a multilingual interface.'),
    (TEAL, False, 11.2, 35.0, 269.0, '•', '•'),
    (INK, False, 11.2, 47.0, 269.0, 'Implementei APIs em Python e JavaScript, revalidação de anúncios, automação de coleta e', 'Implemented Python and JavaScript APIs, listing revalidation, automated data collection and'),
    (INK, False, 11.2, 47.0, 254.44, 'recursos de IA aplicada à descoberta.', 'AI-assisted discovery features.'),
    (TEAL, True, 11.2, 35.0, 232.88, 'Outros projetos, demonstrações e evidências técnicas: justjao1.vercel.app', 'Additional projects, demos and engineering evidence: justjao1.vercel.app'),
    (TEAL, True, 13.0, 35.0, 203.32, 'Formação acadêmica', 'Education'),
    (INK, False, 11.2, 35.0, 183.76, 'PUC-Campinas | Engenharia de Software | Aprovado; ingresso previsto em 2027', 'PUC-Campinas | Software Engineering | Admitted; expected entry in 2027'),
    (INK, False, 11.2, 35.0, 169.2, 'Ensino médio | Concluído em 2026', 'High school | Completed in 2026'),
    (TEAL, True, 13.0, 35.0, 139.64, 'Idiomas', 'Languages'),
    (INK, False, 11.2, 35.0, 120.08, 'Português: nativo | Inglês: intermediário (leitura e escrita mais desenvolvidas que conversação)', 'Portuguese: native | English: intermediate (reading and writing stronger than speaking)'),
]

LINKS = [
    ((35, 716, 150, 730), "https://github.com/JustJao1"),
    ((165, 716, 274, 730), "https://justjao1.vercel.app/"),
    ((35, 454.72, 295, 468.72), "https://meuritmo.net/"),
    ((35, 309.68, 270, 323.68), "https://searchjobs-global.vercel.app/"),
    ((35, 229.88, 560, 243.88), "https://justjao1.vercel.app/"),
]

def build(language, filename):
    c = canvas.Canvas(str(ROOT / filename), pagesize=(595, 842), invariant=1, pageCompression=0)
    c.setTitle("João Victor da Silva | " + ("Currículo" if language == "PT" else "Resume"))
    c.setAuthor("João Victor da Silva")
    c.setFillColorRGB(*TEAL)
    c.rect(35, 815, 525, 3, fill=1, stroke=0)
    c.setFillColorRGB(*GOLD)
    c.rect(35, 815, 44, 3, fill=1, stroke=0)
    for color, bold, size, x, y, pt, en in ROWS:
        c.setFillColorRGB(*color)
        c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        c.drawString(x, y, pt if language == "PT" else en)
        if bold and size == 13:
            c.setStrokeColorRGB(*RULE)
            c.setLineWidth(0.5)
            c.line(35, y - 4, 560, y - 4)
    for rectangle, url in LINKS:
        c.linkURL(url, rectangle, relative=0, thickness=0)
    c.showPage()
    c.save()

if __name__ == "__main__":
    build("PT", "Joao_Victor_Curriculo_PT.pdf")
    build("EN", "Joao_Victor_Resume_EN.pdf")
