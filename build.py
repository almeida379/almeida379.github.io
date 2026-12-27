"""Gera index.html e cv.html em dois idiomas. Edite os textos aqui e rode: python3 build.py"""
from pathlib import Path
def t(pt,en): return f'<span lang="pt-BR">{pt}</span><span lang="en">{en}</span>'
LI="https://www.linkedin.com/in/luis-felipe-costa-b7a635369"; GH="https://github.com/almeida379"; ML="luisfelipedealmeidacosta04@gmail.com"
DEMO="https://mobile-honeydew-snake-31.hostingersite.com"
P=[
dict(id="ferias",nome="Vacation Manager",img="ferias.jpg",alt="Painel do Vacation Manager",
 sub=("Férias sem planilha","Time off without spreadsheets"),
 prob=("Controlar quem pediu, quem aprovou e quem está de férias, sem depender de planilha.","Tracking who asked, who approved and who is away, without a spreadsheet."),
 pts=[("A API recusa datas no passado e períodos que se sobrepõem.","The API rejects past dates and overlapping periods."),
  ("Uma rotina diária inicia e encerra as férias e devolve o funcionário ao status anterior.","A daily job starts and ends each vacation and restores the employee's previous status."),
  ("Cada ação fica registrada no histórico: quem fez, quando e com qual observação.","Every action is kept in a history: who, when and with what note."),
  ("Login com JWT, senhas com BCrypt e três perfis de acesso.","JWT login, BCrypt passwords and three access roles.")],
 dec=("Controllers finos e regras nos services: a tela e o Swagger passam pela mesma API, e a regra fica em um lugar só. Próximos passos: formulário de pedido na interface, testes automatizados e limitar o funcionário aos próprios pedidos.",
  "Thin controllers, rules in services: the UI and Swagger go through the same API, so each rule lives in one place. Next: a request form in the UI, automated tests, and limiting employees to their own requests."),
 tags="C#,ASP.NET Core,EF Core,SQLite,JWT,React,TypeScript",links=[(GH+"/vacation-manager","Ver código","View code")]),
dict(id="saber",nome="Saber 50+",img="saber.jpg",alt="Tela inicial do Saber 50+",
 sub=("Experiência que vira aula","Experience worth teaching"),
 prob=("Pessoas com mais de 50 anos têm muito a ensinar, e pouca tecnologia é pensada para elas. Projeto acadêmico que fiz do front-end ao banco.","People over 50 have a lot to teach, and little technology is designed for them. An academic project I built from front end to database."),
 pts=[("Botão Aa em todas as telas: letra até 137,5% e alto contraste.","An Aa button on every screen: text up to 137.5% and high contrast."),
  ("Banco relacional com 13 tabelas, versionado com Flyway.","A 13-table relational database, versioned with Flyway."),
  ("Sessão em cookie HttpOnly, proteção CSRF e limite de tentativas de login.","HttpOnly session cookies, CSRF protection and login rate limiting."),
  ("Imagens enviadas são reprocessadas para remover metadados.","Uploaded images are re-encoded to strip their metadata.")],
 dec=("Escolhi sessão em cookie em vez de guardar token no navegador, porque um script malicioso não consegue ler um cookie HttpOnly. A acessibilidade entrou desde o começo: alvos de toque de 44px, foco visível e erros ligados aos campos.",
  "I chose cookie sessions over storing a token in the browser, because a malicious script cannot read an HttpOnly cookie. Accessibility was there from the start: 44px touch targets, visible focus and errors tied to their fields."),
 tags="Java 21,Spring Boot,Hibernate,PostgreSQL,Flyway,React,Docker",links=[(GH+"/saber-50-plus","Ver código","View code")]),
dict(id="drivy",nome="Drivy",img="drivy.jpg",alt="Página inicial do Drivy",
 sub=("Sem carro? Bora rodar","No car? Let's roll"),
 prob=("Motoristas de aplicativo precisam de um veículo, e donos têm veículos parados. O Drivy conecta os dois.","Ride-hailing drivers need a vehicle, and owners have idle ones. Drivy connects them."),
 pts=[("Negociação completa: proposta, contraproposta, aceite e recusa.","Full negotiation: offer, counter-offer, acceptance and refusal."),
  ("Chat ao vivo entre motorista e dono do veículo.","Live chat between driver and owner."),
  ("Aluguel e caução separados; a taxa só é calculada no fechamento.","Rent and deposit kept apart; the fee is only calculated at closing."),
  ("Fotos de vistoria visíveis só para quem participa da negociação.","Inspection photos visible only to the people in the negotiation.")],
 dec=("As regras de acesso ficam no próprio banco (RLS), e cada resposta trava a negociação enquanto grava, para duas pessoas não fecharem versões diferentes do acordo. Desenvolvido com apoio do Lovable, uma ferramenta de IA. Código privado; os veículos da demonstração são exemplos. Falta o pagamento online.",
  "Access rules live in the database itself (RLS), and each reply locks the negotiation while saving, so two people cannot close different versions of a deal. Built with help from Lovable, an AI tool. Private code; the demo vehicles are samples. Online payment is still to come."),
 tags="TypeScript,React,TanStack Start,Supabase,PostgreSQL,Tailwind CSS",links=[(DEMO,"Abrir demonstração","Open demo")]),
dict(id="portfolio",nome="Portfólio esportivo",img="volei.jpg",alt="Página inicial do portfólio esportivo",
 sub=("Identidade visual e site","Visual identity and website"),
 prob=("Reunir em um só lugar a carreira de um atleta e apresentá-la a clubes e patrocinadores. Usei a minha própria história como conteúdo.","Bringing an athlete's career together in one place, to present it to clubs and sponsors. I used my own story as the content."),
 pts=[("Identidade própria: cores, tipografia e selo animado.","Its own identity: colours, typography and an animated seal."),
  ("Página única com trajetória, títulos, galeria e cotas de patrocínio.","A single page with career, titles, gallery and sponsorship tiers."),
  ("Layout que se adapta ao celular.","A layout that adapts to phones.")],
 dec=("É uma página de conteúdo, sem dados que mudam. Por isso usei só HTML e CSS, inclusive nas animações, que respeitam quem prefere menos movimento.",
  "It is a content page with no changing data, so I used only HTML and CSS, animations included. They respect visitors who prefer reduced motion."),
 tags="HTML,CSS,Design responsivo",links=[]),
]
def proj(p):
    li="".join(f"<li>{t(*x)}</li>" for x in p["pts"]); tg="".join(f"<li>{x}</li>" for x in p["tags"].split(","))
    ln="".join(f'<a class="bt" href="{u}">{t(a,b)}</a>' for u,a,b in p["links"])
    return f'''<article id="{p['id']}"><img src="img/{p['img']}" alt="{p['alt']}" width="1500" height="882" loading="lazy">
<div><h3>{p['nome']}</h3><p class="it">{t(*p['sub'])}</p><p>{t(*p['prob'])}</p><ul>{li}</ul>
<details open><summary>{t("Por que fiz assim","Why I built it this way")}</summary><p>{t(*p['dec'])}</p></details>
<ul class="tags">{tg}</ul>{ln}</div></article>'''
SK=[("Front-end","React, TypeScript, JavaScript, HTML, CSS, Tailwind CSS","Vacation Manager, Saber 50+, Drivy, "+t("Portfólio","Portfolio")),
("Back-end","C#, ASP.NET Core, Java, Spring Boot, REST","Vacation Manager, Saber 50+"),
(t("Dados","Data"),"PostgreSQL, SQLite, Supabase, EF Core, Hibernate","Vacation Manager, Saber 50+, Drivy"),
("Mobile","Flutter, Dart","Climapp"),
(t("Ferramentas","Tools"),"Git, GitHub, Docker, Swagger","Vacation Manager, Saber 50+, Drivy, Climapp")]
sk="".join(f"<div><dt>{a}</dt><dd>{b}</dd><dd class=\"onde\">{t('Usei em','Used in')}: {c}</dd></div>" for a,b,c in SK)
TL=[("2026",t("Projetos full stack","Full-stack projects"),t("Vacation Manager, Saber 50+ e Drivy, da interface ao banco de dados. Também corrigi defeitos no Climapp, app em Flutter da disciplina de mobile, com base do professor.","Vacation Manager, Saber 50+ and Drivy, from interface to database. I also fixed defects in Climapp, a Flutter app from my mobile course, on the professor's codebase.")),
("2024",t("Ciência da Computação","Computer Science"),t("Começo da graduação na UNINASSAU, em Aracaju, com conclusão prevista para 2028.","I started my degree at UNINASSAU, in Aracaju, and expect to graduate in 2028.")),
(t("Antes","Before"),t("Esporte e Estados Unidos","Sport and the United States"),t("Fui atleta de vôlei de praia e morei nos Estados Unidos, onde joguei por um clube do Colorado.","I was a beach volleyball player and lived in the United States, where I played for a Colorado club."))]
tl="".join(f"<li><b>{a}</b><div><h3>{b}</h3><p>{c}</p></div></li>" for a,b,c in TL)
C="https://hermes.dio.me/certificates/"
CT=[("NZWDIWNP",t("Introdução à Criação de Prompts Inteligentes com a Microsoft","Introduction to Smart Prompt Creation with Microsoft"),t("DIO, com patrocínio da Microsoft","DIO, sponsored by Microsoft"),t("outubro de 2026, 1 hora","October 2026, 1 hour")),
("YXVQ81EC",t("Introdução ao Node.js","Introduction to Node.js"),"DIO",t("maio de 2026, 1 hora","May 2026, 1 hour")),
("BVFXAJSJ",t("A Era da IA: Machine Learning, LLMs, IA Generativa e Agentes","The Age of AI: Machine Learning, LLMs, Generative AI and Agents"),"DIO",t("maio de 2026, 2 horas","May 2026, 2 hours"))]
ct="".join(f'<li><h3>{n}</h3><p>{e}<br>{d}</p><a href="{C}{k}.pdf">{t("Ver certificado","View certificate")}</a></li>' for k,n,e,d in CT)
nav="".join(f'<a href="#{i}">{t(a,b)}</a>' for i,a,b in [("projetos","Projetos","Projects"),("sobre","Sobre","About"),("habilidades","Habilidades","Skills"),("trajetoria","Trajetória","Journey"),("contato","Contato","Contact")])
cv=f'<a class="bt vazio pt" href="cv-felipe-almeida.pdf" download>Baixar currículo</a><a class="bt vazio en" href="resume-felipe-almeida.pdf" download>Download résumé</a>'
Path("index.html").write_text(f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Felipe Almeida | Desenvolvedor full stack</title>
<meta name="description" content="Portfólio de Felipe Almeida, desenvolvedor full stack júnior em Aracaju: React, ASP.NET Core, Spring Boot e PostgreSQL.">
<meta property="og:title" content="Felipe Almeida | Desenvolvedor full stack júnior"><meta property="og:description" content="Projetos com React, .NET e Spring Boot, da interface ao banco de dados."><meta property="og:type" content="website"><meta property="og:url" content="https://almeida379.github.io/"><meta property="og:image" content="https://almeida379.github.io/img/capa.jpg">
<meta name="theme-color" content="#0A1120"><link rel="canonical" href="https://almeida379.github.io/"><link rel="icon" href="img/icone.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600&family=Playfair+Display:ital,wght@1,600&display=swap">
<link rel="stylesheet" href="style.css">
<script>try{{if(localStorage.lang==="en")document.documentElement.lang="en"}}catch(e){{}}</script>
</head>
<body>
<a class="pular" href="#projetos">{t("Pular para os projetos","Skip to projects")}</a>
<header><a class="logo" href="#inicio"><i>FA</i> Felipe Almeida</a><nav>{nav}</nav><button id="idioma" type="button">{t("English","Português")}</button></header>
<main>
<section id="inicio"><div><p class="it">{t("Desenvolvedor full stack júnior","Junior full-stack developer")}</p><h1>Felipe<br>Almeida</h1>
<p class="lead">{t("Construo aplicações web da tela ao banco de dados, com React, .NET e Spring Boot. Escrevo a interface, a API e as regras que ligam as duas.","I build web applications from screen to database with React, .NET and Spring Boot. I write the interface, the API and the rules that connect them.")}</p>
<p class="acoes"><a class="bt" href="#projetos">{t("Ver projetos","See projects")}</a>{cv}</p></div>
<figure aria-hidden="true"><img src="img/ferias.jpg" alt="" width="1500" height="882"><img src="img/saber.jpg" alt="" width="1500" height="882"><img src="img/drivy.jpg" alt="" width="1500" height="882"></figure></section>
<section id="projetos"><h2>{t("Projetos","Projects")}</h2>{"".join(map(proj,P))}</section>
<section id="sobre" class="claro"><h2>{t("Sobre mim","About me")}</h2><div class="dois"><div>
<p>{t("Estudo Ciência da Computação na UNINASSAU, em Aracaju, com conclusão prevista para 2028. Gosto de entender o problema inteiro: quem usa, qual regra vale e onde o dado fica guardado.","I study Computer Science at UNINASSAU, in Aracaju, Brazil, and expect to graduate in 2028. I like to understand the whole problem: who uses it, which rule applies and where the data lives.")}</p>
<p>{t("Falo inglês fluente, porque já morei nos Estados Unidos. Sou ex-atleta de vôlei de praia, e hoje meu foco é o desenvolvimento. Procuro minha primeira vaga na área.","I speak fluent English, having lived in the United States. I am a former beach volleyball player, and development is now my focus. I am looking for my first role in the field.")}</p></div>
<ul><li><b>{t("Regra em um lugar só.","Each rule in one place.")}</b> {t("No Vacation Manager, a validação fica nos services da API, não espalhada pelas telas.","In Vacation Manager, validation lives in the API services, not scattered across screens.")}</li>
<li><b>{t("Segurança desde o começo.","Security from the start.")}</b> {t("Senhas com hash, sessões protegidas e acesso limitado por perfil.","Hashed passwords, protected sessions and role-based access.")}</li>
<li><b>{t("Software para todo mundo.","Software for everyone.")}</b> {t("No Saber 50+, letra ajustável e alto contraste estão em todas as telas.","In Saber 50+, adjustable text and high contrast are on every screen.")}</li></ul></div></section>
<section id="habilidades"><h2>{t("Habilidades","Skills")}</h2><dl>{sk}<div><dt>{t("Idiomas","Languages")}</dt><dd>{t("Português nativo, inglês fluente","Native Portuguese, fluent English")}</dd></div></dl></section>
<section id="trajetoria"><h2>{t("Trajetória","Journey")}</h2><ol>{tl}</ol></section>
<section id="cursos"><h2>{t("Cursos","Courses")}</h2><ul>{ct}</ul><p class="trilha">{t("Também comecei a trilha de DevOps da DIO em dezembro de 2026.","I also started the DIO DevOps track in December 2026.")} <a href="{C}ORJQJVOF.pdf">{t("Ver certificado de início","View starting certificate")}</a></p></section>
<section id="contato" class="ambar"><h2>{t("Vamos conversar?","Let's talk")}</h2><p>{t("Estou disponível para vagas de desenvolvedor júnior full stack.","I am available for junior full-stack roles.")}</p>
<p class="mail"><a href="mailto:{ML}">{ML}</a></p><p class="acoes"><a class="bt" href="{LI}">LinkedIn</a><a class="bt" href="{GH}">GitHub</a>{cv}</p></section>
</main>
<footer>© 2026 Felipe Almeida · Aracaju, SE</footer>
<script src="app.js"></script>
</body></html>''')
cvp="".join(f"<h3>{p['nome']} <small>{', '.join(p['tags'].split(','))}</small></h3><p>{t(*p['prob'])}</p><ul>{''.join('<li>'+t(*x)+'</li>' for x in p['pts'][:1 if p['id']=='portfolio' else 3])}</ul>{'<p>'+t('Feito com apoio do Lovable, ferramenta de IA.','Built with help from Lovable, an AI tool.')+'</p>' if p['id']=='drivy' else ''}{'<p class=u>'+p['links'][0][0].replace('https://','')+'</p>' if p['links'] else ''}" for p in P)
Path("cv.html").write_text(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Currículo Felipe Almeida</title><meta name="robots" content="noindex"><style>
@page{{size:A4;margin:11mm 16mm}}body{{font:9.4pt/1.38 Helvetica,Arial,sans-serif;color:#0A1120;margin:0}}html:lang(pt) [lang=en],html:lang(en) [lang=pt-BR]{{display:none}}h1{{font-size:23pt;margin:0}}h2{{font-size:12pt;margin:12px 0 5px;border-bottom:1.5px solid #F1A53A;padding-bottom:2px}}h3{{font-size:10.4pt;margin:7px 0 1px}}small{{font-weight:400;color:#4a566b;font-size:8.6pt}}p{{margin:2px 0}}ul{{margin:2px 0;padding-left:16px}}a{{color:inherit}}.u{{color:#4a566b;font-size:8.6pt}}</style><script>if(location.hash=="#en")document.documentElement.lang="en"</script></head><body>
<h1>Luis Felipe de Almeida Costa</h1><p><b>{t("Desenvolvedor full stack júnior","Junior full-stack developer")}</b> · Aracaju, SE</p><p class=u>{ML} · almeida379.github.io · github.com/almeida379<br>{LI.replace("https://www.","")}</p>
<h2>{t("Resumo","Summary")}</h2><p>{t("Estudante de Ciência da Computação que constrói aplicações web da interface ao banco de dados, com React, ASP.NET Core e Spring Boot. Inglês fluente, com vivência nos Estados Unidos. Ex-atleta de vôlei de praia. Busco a primeira vaga como desenvolvedor.","Computer Science student who builds web applications from interface to database with React, ASP.NET Core and Spring Boot. Fluent English, having lived in the United States. Former beach volleyball player. Seeking a first developer role.")}</p>
<h2>{t("Projetos","Projects")}</h2>{cvp}
<h2>{t("Habilidades","Skills")}</h2>{"".join(f"<p><b>{a}:</b> {b}</p>" for a,b,c in SK)}
<h2>{t("Formação e idiomas","Education and languages")}</h2><p><b>{t("Ciência da Computação","BSc Computer Science")}</b>, UNINASSAU, 2024–2028 ({t("em andamento","in progress")})</p><p>{t("Português nativo e inglês fluente","Native Portuguese and fluent English")}</p>
<h2>{t("Cursos","Courses")}</h2>{"".join(f"<p>{n} <small>({e}, {d})</small></p>" for k,n,e,d in CT)}<p>{t("Trilha de DevOps","DevOps track")} <small>({t("DIO, iniciada em dezembro de 2026","DIO, started December 2026")})</small></p>
</body></html>''')
