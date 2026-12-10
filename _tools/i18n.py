"""Generate the Italian pages under /it/ from the English pages.

Usage (from the repo root):  python3 _tools/i18n.py
Edit the English page, add or update the matching line in IT below, run again.
The script stops and lists every English string it could not translate.
"""
import re, sys, html, os

PAGES = {'index.html': '/', 'the-black-cat/index.html': '/the-black-cat/', 'workskin-lab/index.html': '/workskin-lab/', 'privacy/index.html': '/privacy/'}

# English text (as it reads on the page) -> Italian
IT = {
# ---- shared: head, header, footer
"Giancarlo De Matteis, product designer": "Giancarlo De Matteis, product designer",
"Product designer for engagement and gamification. I design digital products around motivation, and I build them too.": "Product designer per engagement e gamification. Progetto prodotti digitali attorno alla motivazione, e li costruisco anche.",
"Skip to content": "Vai al contenuto",
"Main": "Principale",
"Work": "Lavori",
"Builds": "Progetti",
"Writing": "Pubblicazioni",
"About": "Chi sono",
"Contact": "Contatti",
"Switch to dark theme": "Passa al tema scuro",
"Open menu": "Apri il menu",
"Elsewhere": "Altrove",
"Based in Rome, Italy (CET). Open to full-remote roles and to freelance commissions and collaborations.": "Vivo a Roma (CET). Disponibile per ruoli full-remote e per incarichi e collaborazioni freelance.",
"Privacy policy": "Informativa privacy",
# ---- home
"Introduction": "Introduzione",
"Product designer, engagement and gamification": "Product designer, engagement e gamification",
"Design that turns": "Design che trasforma la",
"motivation": "motivazione",
"into product.": "in prodotto.",
"I design digital products around engagement, and I build them too: from research to working software.": "Progetto prodotti digitali attorno all'engagement, e li costruisco anche: dalla ricerca al software funzionante.",
"See the work": "Guarda i lavori",
"Download CV": "Scarica il CV",
"The Black Cat: two characters together when the devices are close": "The Black Cat: due personaggi insieme quando i dispositivi sono vicini",
"The Black Cat in the rain: the character holds an umbrella": "The Black Cat sotto la pioggia: il personaggio tiene un ombrello",
"A pixel-art Tamagotchi for two, shipped and in daily use.": "Un Tamagotchi in pixel art per due, consegnato e in uso ogni giorno.",
"See the build →": "Guarda il progetto →",
"years designing products around motivation": "anni di progettazione di prodotti attorno alla motivazione",
"companies on OneSquare, where my gamification system is live": "aziende su OneSquare, dove è attivo il mio sistema di gamification",
"peer-reviewed papers on gamification and AI": "articoli scientifici peer-reviewed su gamification e AI",
"game jams, as designer and pixel artist": "game jam, come designer e pixel artist",
"OneSquare gamification system": "Il sistema di gamification di OneSquare",
"ELIS Innovation Hub, Sep 2025 to now": "ELIS Innovation Hub, da settembre 2025 a oggi",
"I wrote the gamification design for OneSquare on my own. The goal was to make collaboration visible and rewarding without turning it into a race. Almost all of it is now live.": "Ho scritto da solo il design della gamification di OneSquare. L'obiettivo era rendere la collaborazione visibile e gratificante senza trasformarla in una gara. Quasi tutto è già attivo.",
"Diagram of the OneSquare gamification system": "Schema del sistema di gamification di OneSquare",
"Impact track": "Percorso impatto",
"Collaborations, mapped to the Sustainable Development Goals": "Le collaborazioni, legate agli Obiettivi di Sviluppo Sostenibile",
"Public, leaderboards split by role, top 10 only": "Pubblico, classifiche divise per ruolo, solo top 10",
"Mastery track": "Percorso padronanza",
"How well you know the platform": "Quanto conosci la piattaforma",
"Private to you, drops when a new feature ships": "Visibile solo a te, scende quando esce una nuova funzione",
"When mission packs unlock": "Quando si sbloccano i pacchetti di missioni",
"Mission packs unlock at": "I pacchetti di missioni si sbloccano al",
"first login": "primo accesso",
"first contribution": "primo contributo",
"joining an initiative": "ingresso in un'iniziativa",
"a new level": "nuovo livello",
"Points record, they don't drive.": "I punti registrano, non spingono.",
"Level thresholds scaled to company size.": "Soglie di livello proporzionate alla dimensione dell'azienda.",
"Outside the top 10 you see your score, not your rank.": "Fuori dalla top 10 vedi il tuo punteggio, non la posizione.",
"The interface is by an external design partner. The project is under NDA, so this is the system, not the screens.": "L'interfaccia è di un partner di design esterno. Il progetto è sotto NDA, quindi questo è il sistema, non le schermate.",
"Gamified learning": "Apprendimento gamificato",
"MOOC courses and the Future Work 4's (Erasmus+) platform on Moodle, designed around motivation and grounded in my published research on gamified flipped learning.": "Corsi MOOC e la piattaforma Future Work 4's (Erasmus+) su Moodle, progettati attorno alla motivazione e basati sulla mia ricerca pubblicata sul flipped learning gamificato.",
"Diagram of the gamified course design": "Schema della progettazione gamificata dei corsi",
"Every course, built on the Level Up plugin": "Ogni corso, costruito con il plugin Level Up",
"clear objectives": "obiettivi chiari",
"missions": "missioni",
"points": "punti",
"levels and rewards": "livelli e ricompense",
"Self-paced, so motivation has to come from the course itself.": "Corsi in autonomia: la motivazione deve venire dal corso stesso.",
"Design drawn from my research on gamified flipped learning.": "Design basato sulla mia ricerca sul flipped learning gamificato.",
"course tracks": "percorsi di corso",
"Future Work 4's project": "progetto Future Work 4's",
"“Your character depends only on you. The other person can only ever add.”": "“Il tuo personaggio dipende solo da te. L'altra persona può solo aggiungere.”",
"The core rule of The Black Cat, a Tamagotchi for two.": "La regola alla base di The Black Cat, un Tamagotchi per due.",
"Home screen: the character, the time and a sky that follows the real sun": "Schermata principale: il personaggio, l'ora e un cielo che segue il sole vero",
"Two characters together when the devices are close": "Due personaggi insieme quando i dispositivi sono vicini",
"Rain on the real weather: the character holds an umbrella": "Pioggia dal meteo reale: il personaggio tiene un ombrello",
"A sealed letter that opens only on the anniversary": "Una lettera sigillata che si apre solo nel giorno dell'anniversario",
"shipped, in daily use": "consegnato, in uso ogni giorno",
"Read the case study": "Leggi il caso studio",
"Code ↗": "Codice ↗",
"A pixel-art Tamagotchi for two: twin devices, one each, with a character that lives on what its owner does during the day. Close by, both characters show up together. Apart, they can send each other small gestures.": "Un Tamagotchi in pixel art per due: dispositivi gemelli, uno a testa, con un personaggio che vive di quello che fa il suo proprietario durante la giornata. Da vicini, i due personaggi compaiono insieme. Da lontani, possono mandarsi piccoli gesti.",
"The design question: how do you make both people feel present without turning it into an obligation? Your character depends only on you, and the other person can only ever add.": "La domanda di design: come far sentire presenti entrambe le persone senza trasformarlo in un obbligo? Il tuo personaggio dipende solo da te, e l'altra persona può solo aggiungere.",
"Code written with Claude Code, one step at a time, with me deciding and reviewing.": "Codice scritto con Claude Code, un passo alla volta, con me che decido e rivedo.",
"DeskDex: clock, weather, focus timer and today's goals": "DeskDex: orologio, meteo, timer di concentrazione e obiettivi del giorno",
"working, open source": "funzionante, open source",
"An old Galaxy S8 turned into a desk dashboard. Every goal you finish feeds a pixel-art companion.": "Un vecchio Galaxy S8 trasformato in una dashboard da scrivania. Ogni obiettivo completato nutre un compagno in pixel art.",
"Operators Academy landing page": "Landing page di Operators Academy",
"live prototype": "prototipo online",
"Operators Academy landing": "Landing di Operators Academy",
"Designed and prototyped in under 6 hours, with clickable sign-up and booking flows.": "Progettata e prototipata in meno di 6 ore, con flussi cliccabili di iscrizione e prenotazione.",
"Open ↗": "Apri ↗",
"Il Condominio title screen": "Schermata iniziale di Il Condominio",
"Hold My Hand If I Get Scared gameplay": "Una scena di Hold My Hand If I Get Scared",
"two game jams": "due game jam",
"Il Condominio and Hold My Hand If I Get Scared": "Il Condominio e Hold My Hand If I Get Scared",
"A satirical 2D RPG built in a week (design, pixel art, code), and a MelonJam 6 entry as co-designer and pixel artist.": "Un GDR 2D satirico costruito in una settimana (design, pixel art, codice), e un gioco per la MelonJam 6 come co-designer e pixel artist.",
"Product Designer with 4 years": "Product designer con 4 anni",
"designing platforms and products around motivation and engagement, from research and information architecture to flows, UI and design systems.": "di progettazione di piattaforme e prodotti attorno a motivazione ed engagement, dalla ricerca e dall'architettura dell'informazione ai flussi, alla UI e ai design system.",
"I build with Claude Code. DeskDex and the Operators Academy prototype are on this page, and at ELIS I coded a regional dashboard to test OneSquare ideas before development.": "Costruisco con Claude Code. DeskDex e il prototipo di Operators Academy sono in questa pagina, e in ELIS ho programmato una dashboard regionale per testare idee su OneSquare prima dello sviluppo.",
"currently": "oggi",
"studying": "studio",
"BSc Computer Engineering & AI": "Laurea in Ingegneria Informatica e AI",
"recognition": "riconoscimenti",
"Collaborative piece at the Venice Biennale 2025": "Opera collettiva alla Biennale di Venezia 2025",
"before": "prima",
"Gamified learning and research, Link Campus University": "Apprendimento gamificato e ricerca, Link Campus University",
"the cast of The Black Cat": "i personaggi di The Black Cat",
"Noah, a character with green eyes and a yellow striped scarf": "Noah, un personaggio con gli occhi verdi e una sciarpa a righe gialle",
"Gad, a character with spiky dark blue hair": "Gad, un personaggio con i capelli blu scuro a punta",
"Violet, a character with curly dark hair and a purple top": "Violet, un personaggio con i capelli scuri e ricci e una maglia viola",
"Lyre, a vampire in a dark hood and red jacket": "Lyre, un vampiro con cappuccio scuro e giacca rossa",
"Sylvia, a character with long white hair and a flower clip": "Sylvia, un personaggio con i capelli lunghi bianchi e un fermaglio a fiore",
"MA thesis, Interaction Design, Link Campus University.": "Tesi magistrale, Interaction Design, Link Campus University.",
"Future Work 4's gamified MOOC": "Il MOOC gamificato di Future Work 4's",
"A self-paced MOOC in four tracks on Moodle, designed around motivation and grounded in my published research on gamified flipped learning.": "Un MOOC in autonomia, in quattro percorsi su Moodle, progettato attorno alla motivazione e basato sulla mia ricerca pubblicata sul flipped learning gamificato.",
"My role": "Il mio ruolo",
"The gamification system and the requirements. I met every area of ELIS Innovation Hub to find out what they needed from OneSquare, and turned it into needs reports for the partner building it. The interface is by that partner, and the project is under NDA, so this is the system, not the screens.": "Il sistema di gamification e i requisiti. Ho incontrato tutte le aree di ELIS Innovation Hub per capire cosa serviva loro in OneSquare, e l'ho trasformato in report sulle necessità per il partner che la sviluppava. L'interfaccia è di quel partner, e il progetto è sotto NDA, quindi qui c'è il sistema, non le schermate.",
"Research and design at Link Campus University's Applied Games Lab, within the Erasmus+ project Future Work 4's. I co-wrote the review on gamified flipped learning and used it to design the learning experience and the gamification on Moodle, in five languages: English, Italian, Greek, Czech and Bulgarian. I also anonymised and analysed the course data: about 1,000 completions across the four courses.": "Ricerca e design all'Applied Games Lab della Link Campus University, all'interno del progetto Erasmus+ Future Work 4's. Ho co-firmato la revisione sul flipped learning gamificato e l'ho usata per progettare l'esperienza di apprendimento e la gamification su Moodle, in cinque lingue: inglese, italiano, greco, ceco e bulgaro. Ho anche anonimizzato e analizzato i dati dei corsi: circa 1.000 completamenti nei quattro corsi.",
"No teacher to keep you going, so motivation has to come from the course itself.": "Nessun docente a tenerti il ritmo, quindi la motivazione deve venire dal corso stesso.",
"also building": "sviluppo anche",
"Internal tools at ELIS: OneSupport, the ticketing and support system (front end and back end, Java and Docker, now in final testing), and two more under NDA": "Strumenti interni in ELIS: OneSupport, il sistema di ticketing e supporto (front end e back end, Java e Docker, ora in fase finale di test), e altri due sotto NDA",
"BSc Computer Engineering & AI, end of second year (admitted straight into year two)": "Laurea in Ingegneria Informatica e AI, fine del secondo anno (ammesso direttamente al secondo anno)",
"Open source": "Open source",
"Merged commit ↗": "Commit nel main ↗",
"contribution, merged": "contributo, unito al progetto",
"A Python tool by gary23w to exercise GDPR rights with data brokers": "Uno strumento in Python di gary23w per esercitare i diritti GDPR verso i data broker",
"I added four Italian data brokers to more_brokers.json: Aimon, Unleadmited, Media GVP and Clean Energy Consulting. Each entry cites the company's own page where it says it sells, rents or shares personal data.": "Ho aggiunto quattro data broker italiani a more_brokers.json: Aimon, Unleadmited, Media GVP e Clean Energy Consulting. Ogni voce cita la pagina ufficiale dell'azienda in cui dichiara di vendere, noleggiare o cedere dati personali.",
"I opened issue #89 first with the research: twelve companies examined, four proposed, the others left to the maintainer with my reasons. Then pull request #90, merged into main after the maintainer checked every source.": "Prima ho aperto la issue #89 con la ricerca: dodici aziende esaminate, quattro proposte, le altre lasciate al maintainer con i motivi. Poi la pull request #90, unita nel main dopo che il maintainer ha verificato ogni fonte.",
"primary-source research": "ricerca su fonti primarie",
"GDPR and Garante decisions": "GDPR e provvedimenti del Garante",
"working within another project's rules": "lavoro con le regole di un progetto altrui",
"A pixel-art Tamagotchi for two on twin ESP32 devices.": "Un Tamagotchi in pixel art per due, su dispositivi ESP32 gemelli.",
"Added four Italian data brokers to more_brokers.json, each backed by the company's own page saying it sells, rents or shares personal data. Research first in an issue (twelve companies examined, four proposed), then a pull request merged after the maintainer checked every source.": "Ho aggiunto quattro data broker italiani a more_brokers.json, ognuno con la pagina ufficiale dell'azienda che dichiara di vendere, noleggiare o cedere dati personali. Prima la ricerca in una issue (dodici aziende esaminate, quattro proposte), poi una pull request unita dopo che il maintainer ha verificato ogni fonte.",
"An old Android phone turned into a gamified desk dashboard.": "Un vecchio telefono Android trasformato in una dashboard da scrivania gamificata.",
"Contributions": "Contributi",
"My open source software": "I miei progetti open source",
"AI skills and plugins": "Skill e plugin per l'AI",
"A Claude Code plugin marketplace. Its main plugin, opusplan-desktop, brings the terminal's opusplan setting to the desktop app: Opus plans, Sonnet builds. A second one, rtk-check, warns when a token-saving tool is missing.": "Un marketplace di plugin per Claude Code. Il plugin principale, opusplan-desktop, porta nell'app desktop l'impostazione opusplan del terminale: Opus pianifica, Sonnet costruisce. Un secondo, rtk-check, avvisa quando manca uno strumento che fa risparmiare token.",
"A browser tool that checks AO3 work skins before you save them, with the archive's own rules and error messages. The rules are ported from AO3's open source Ruby code and tested against it. Runs entirely in the browser, no tracking.": "Uno strumento nel browser che controlla le work skin di AO3 prima di salvarle, con le regole e i messaggi di errore dell'archivio. Le regole sono riscritte dal codice Ruby open source di AO3 e verificate con test contro l'originale. Funziona tutto nel browser, senza tracciamento.",
"differential testing": "test differenziali",
"my software": "progetto mio",
"contribution": "contributo",
"AI plugin": "plugin per l'AI",
"Italian data brokers added": "data broker italiani aggiunti",
"The Black Cat: two characters together on the device screen": "The Black Cat: due personaggi insieme sullo schermo del dispositivo",
"Workskin Lab: a work skin in the editor, the verdict and the preview of the work page": "Workskin Lab: una work skin nell'editor, il verdetto e l'anteprima della pagina",
"Checks AO3 work skins with the archive's own rules, ported from its Ruby code and tested against it.": "Controlla le work skin di AO3 con le regole dell'archivio, riscritte dal suo codice Ruby e verificate con test contro l'originale.",
"Four Italian data brokers added to gary23w's GDPR tool, each backed by the company's own page, merged after the maintainer checked every source.": "Quattro data broker italiani aggiunti allo strumento GDPR di gary23w, ognuno con la pagina ufficiale dell'azienda come fonte, unito dopo che il maintainer ha verificato ogni fonte.",
"The Plan or review with Opus button above the Claude Code prompt box": "Il bottone Plan or review with Opus sopra la casella dei messaggi di Claude Code",
"Claude Code plugins: opusplan-desktop brings \"Opus plans, Sonnet builds\" to the desktop app.": "Plugin per Claude Code: opusplan-desktop porta \"Opus pianifica, Sonnet costruisce\" nell'app desktop.",
"The Black Cat in the rain": "The Black Cat sotto la pioggia",
"Open the tool ↗": "Apri lo strumento ↗",
"contribution, in review": "contributo, in revisione",
"declination sign kept in .fil headers": "segno della declinazione conservato negli header .fil",
"UC Berkeley SETI Research Center": "UC Berkeley SETI Research Center",
"Fixed two bugs in to_sigproc_angle() that wrote wrong coordinates into .fil headers: the sign was lost for declinations between -1° and 0°, and seconds with a very small fraction were written wrong. Includes round-trip tests.": "Ho corretto due errori in to_sigproc_angle() che facevano scrivere coordinate sbagliate negli header .fil: il segno si perdeva per le declinazioni tra -1° e 0°, e i secondi con una frazione molto piccola venivano scritti in modo errato. Con test di round-trip.",
"Giancarlo De Matteis, designer and developer": "Giancarlo De Matteis, designer e sviluppatore",
"Designer and developer for gamification and web tools. I design and build software around motivation.": "Designer e sviluppatore per gamification e strumenti web. Progetto e sviluppo software attorno alla motivazione.",
"Designer and developer, gamification and web tools": "Designer e sviluppatore, gamification e strumenti web",
"I design and build software around": "Progetto e sviluppo software attorno alla",
"Gamification systems, web tools and the research behind them, taken from the first idea to working code.": "Sistemi di gamification, strumenti web e la ricerca che c'è dietro, portati dalla prima idea al codice funzionante.",
"years designing and building products around motivation": "anni a progettare e sviluppare prodotti attorno alla motivazione",
"open source contributions, one merged and one in review": "contributi open source, uno accettato e uno in revisione",
"Projects": "Progetti",
"Filter projects": "Filtra i progetti",
"All": "Tutti",
"Code": "Codice",
"Research": "Ricerca",
"No projects with this tag.": "Nessun progetto con questa etichetta.",
"live tool, open source": "strumento online, open source",
"Open ↗": "Apri ↗",
"Designer and developer with 4 years": "Designer e sviluppatore con 4 anni",
"game jam, one week": "game jam, una settimana",
"A satirical 2D RPG built in a week: game design, pixel art and development.": "Un GDR 2D satirico costruito in una settimana: game design, pixel art e sviluppo.",
"Co-designer and pixel artist on a game-jam project.": "Co-designer e pixel artist in un progetto per una game jam.",
"Play ↗": "Gioca ↗",
"game design": "game design",
"pixel art": "pixel art",
"co-design": "co-design",
"ux / ui": "ux / ui",
"prototype": "prototipo",
"Workskin Lab, an AO3 work skin checker · Giancarlo De Matteis": "Workskin Lab, un controllo per le work skin di AO3 · Giancarlo De Matteis",
"A browser tool that checks AO3 work skins with the archive's own rules: how the rules were ported from Ruby and how the port is tested.": "Uno strumento nel browser che controlla le work skin di AO3 con le regole dell'archivio: come le regole sono state riscritte da Ruby e come la riscrittura viene verificata.",
"← Back to projects": "← Torna ai progetti",
"A browser tool that checks an AO3 work skin before you save it, with the archive's own rules, and shows the work page with your skin on it.": "Uno strumento nel browser che controlla una work skin di AO3 prima che tu la salvi, con le regole dell'archivio, e mostra la pagina dell'opera con la tua skin applicata.",
"Design and development": "Design e sviluppo",
"Live, open source": "Online, open source",
"tool": "strumento",
"Workskin Lab: a text-message work skin in the editor, the verdict and the preview of the work page": "Workskin Lab: una work skin a messaggi di testo nell'editor, il verdetto e l'anteprima della pagina dell'opera",
"The problem": "Il problema",
"AO3 lets writers style their works with a work skin, a small CSS file. It rejects the whole skin for a single line it does not accept, and quietly changes other things when it saves. General CSS playgrounds accept anything, so you find out only on AO3, one error at a time.": "AO3 permette di dare uno stile alle proprie opere con una work skin, un piccolo file CSS. Rifiuta l'intera skin per una sola riga che non accetta, e al salvataggio modifica altre cose senza dirlo. Gli editor CSS generici accettano tutto, quindi lo scopri solo su AO3, un errore alla volta.",
"Can you know, before you press Save, exactly what AO3 will do?": "Si può sapere, prima di premere Salva, esattamente cosa farà AO3?",
"AO3's own rules, not generic CSS": "Le regole di AO3, non CSS generico",
"The rules, limits, error messages and stylesheets are extracted from AO3's public source code, otwarchive, at a pinned commit that the page shows in its footer. The validator and the HTML cleaner are a JavaScript port of the Ruby originals.": "Regole, limiti, messaggi di errore e fogli di stile sono estratti dal codice pubblico di AO3, otwarchive, a un commit fissato che la pagina mostra in fondo. Il validatore e il pulitore dell'HTML sono una riscrittura in JavaScript degli originali in Ruby.",
"pinned otwarchive commit, shown on the page": "commit di otwarchive fissato, mostrato sulla pagina",
"Port it, then prove it": "Riscriverlo, poi dimostrarlo",
"The port is compared with the output of the real Ruby code. The saved comparison covers thousands of CSS inputs, and on every push GitHub Actions runs the Ruby code again for both CSS and HTML.": "La riscrittura viene confrontata con i risultati del vero codice Ruby. Il confronto salvato copre migliaia di input CSS, e a ogni push GitHub Actions esegue di nuovo il codice Ruby, sia per il CSS sia per l'HTML.",
"CSS inputs in the saved comparison": "input CSS nel confronto salvato",
"Notice when AO3 changes": "Accorgersi quando AO3 cambia",
"Each hand-ported Ruby file is tracked by a hash. If AO3 changes one of them, a test fails and says which file to read again.": "Ogni file Ruby riscritto a mano è tracciato con un hash. Se AO3 ne cambia uno, un test fallisce e indica quale file rileggere.",
"Ruby files tracked by hash": "file Ruby tracciati con un hash",
"Never freeze the browser": "Non bloccare mai il browser",
"Some CSS values make a naive validator run for minutes. A test pastes those values in and fails if checking any of them takes too long.": "Alcuni valori CSS fanno girare un validatore ingenuo per minuti. Un test li incolla uno per uno e fallisce se il controllo di uno di essi dura troppo.",
"for each pathological value, on slow CI machines": "per ogni valore patologico, anche sulle macchine lente della CI",
"Familiar, but not pretending": "Familiare, ma senza fingere",
"The page is laid out like AO3's own skin form, with AO3's open source stylesheets, so it feels familiar. It has no AO3 logo or site header, and says plainly that it is an unofficial tool.": "La pagina è impaginata come il modulo delle skin di AO3, con i fogli di stile open source di AO3, così risulta familiare. Non ha il logo né l'intestazione di AO3, e dice chiaramente che è uno strumento non ufficiale.",
"Unofficial": "Non ufficiale",
"stated on the page and in the code": "dichiarato sulla pagina e nel codice",
"Nothing leaves your device": "Niente esce dal tuo dispositivo",
"Everything runs in the browser: no server, no tracking, no analytics. Images and embeds in your work load from their own sites only if you tick \"Load remote files\". The draft stays in the browser, with Export to keep a copy.": "Tutto gira nel browser: nessun server, nessun tracciamento, nessuno strumento di analisi. Immagini e contenuti incorporati nell'opera si caricano dai loro siti solo se spunti \"Load remote files\". La bozza resta nel browser, con Export per tenerne una copia.",
"Where it can still differ": "Dove può ancora differire",
"A very complex CSS value can pass here and still be rejected by AO3, which allows one second to check each value. The tool does not apply that limit.": "Un valore CSS molto complesso può passare qui ed essere comunque rifiutato da AO3, che concede un secondo per controllare ogni valore. Lo strumento non applica quel limite.",
"The preview shows the work only, without AO3's header, comments or buttons. Fonts depend on your device.": "L'anteprima mostra solo l'opera, senza l'intestazione, i commenti o i bottoni di AO3. I font dipendono dal tuo dispositivo.",
"Embedded players appear but do not play, because the preview runs no scripts.": "I player incorporati compaiono ma non si avviano, perché l'anteprima non esegue script.",
"Users can report any other difference with a dedicated issue template on GitHub.": "Chi trova un'altra differenza può segnalarla con un modello di issue dedicato su GitHub.",
"language": "linguaggio",
"editor": "editor",
"tests": "test",
"Node test runner, Ruby oracle in CI": "Test runner di Node, oracolo Ruby nella CI",
"licence": "licenza",
"GPL-2.0 or later": "GPL-2.0 o successiva",
"Screen": "Schermata",
"Toolbox": "Strumenti",
"Infrastructure and testing": "Infrastruttura e test",
"Research and AI": "Ricerca e AI",
"Design systems": "Design system",
"ESP32 and LVGL": "ESP32 e LVGL",
"Prototyping": "Prototipazione",
"Gamification design": "Design della gamification",
"User research": "Ricerca con gli utenti",
"Systematic reviews (PRISMA)": "Revisioni sistematiche (PRISMA)",
"Data anonymisation and analysis": "Anonimizzazione e analisi dei dati",
"Godot": "Godot",
"GDevelop": "GDevelop",
"DeskDex 1.0: the companion at the centre, its stats, the weather and a dock with goals and focus timer": "DeskDex 1.0: il compagno al centro, le sue statistiche, il meteo e una barra con obiettivi e timer di concentrazione",
"version 1.0, open source": "versione 1.0, open source",
"An old Galaxy S8 turned into a desk dashboard. Every goal you finish feeds a pixel-art companion. Version 1.0 adds care, expeditions and two minigames.": "Un vecchio Galaxy S8 trasformato in una dashboard da scrivania. Ogni obiettivo completato nutre un compagno in pixel art. La versione 1.0 aggiunge le cure, le spedizioni e due minigiochi.",
"certifications": "certificazioni",
"Claude Code 101, Claude 101 and AI Fluency: Framework & Foundations, Anthropic Academy (Dec 2026)": "Claude Code 101, Claude 101 e AI Fluency: Framework & Foundations, Anthropic Academy (dic 2026)",
# ---- case study
"The Black Cat, a Tamagotchi for two · Giancarlo De Matteis": "The Black Cat, un Tamagotchi per due · Giancarlo De Matteis",
"A pixel-art Tamagotchi for two on twin ESP32 devices: design principles, key decisions and what I measured.": "Un Tamagotchi in pixel art per due, su dispositivi ESP32 gemelli: principi di design, decisioni chiave e cosa ho misurato.",
"← Back to builds": "← Torna ai progetti",
"A Tamagotchi for two. Twin devices, one each, with a small pixel-art character that lives on what its owner does during the day.": "Un Tamagotchi per due. Dispositivi gemelli, uno a testa, con un piccolo personaggio in pixel art che vive di quello che fa il suo proprietario durante la giornata.",
"role": "ruolo", "Product design, pixel art, testing": "Product design, pixel art, test",
"timeline": "tempi", "One month, Nov to Dec 2026": "Un mese, da novembre a dicembre 2026",
"status": "stato", "Shipped, one device in daily use": "Consegnato, un dispositivo in uso ogni giorno",
"code": "codice",
"Screens": "Schermate",
"Home: the character, the time and the sky": "Home: il personaggio, l'ora e il cielo",
"Together, when close": "Insieme, da vicini",
"Stats panel pulled up over the character": "Il pannello delle statistiche tirato su sopra il personaggio",
"Stats, on demand": "Statistiche, quando servono",
"A heart received from the partner": "Un cuore ricevuto dal partner",
"A gesture arrives": "Arriva un gesto",
"A sealed letter for the anniversary": "Una lettera sigillata per l'anniversario",
"The sealed letter": "La lettera sigillata",
"The brief": "Il brief",
"A gift for my partner: two twin devices with a character each. The two characters know each other. They show up together when we are close, and they can send each other small gestures when we are apart.": "Un regalo per la mia partner: due dispositivi gemelli con un personaggio ciascuno. I due personaggi si conoscono. Compaiono insieme quando siamo vicini, e possono mandarsi piccoli gesti quando siamo lontani.",
"How do you make both people feel present without turning it into an obligation?": "Come far sentire presenti entrambe le persone senza trasformarlo in un obbligo?",
"Design principles": "Principi di design",
"Your character depends only on you.": "Il tuo personaggio dipende solo da te.",
"One indicator, happiness, driven by your own daily tasks and steps. No hunger, no sleep, no death. Skip a day and happiness goes down a bit: no lost levels, no broken streak. My partner can never make my character sad, and I can never make hers sad.": "Un solo indicatore, la felicità, legato ai tuoi task e ai tuoi passi del giorno. Niente fame, niente sonno, niente morte. Se salti un giorno la felicità scende un po': nessun livello perso, nessuna serie interrotta. La mia partner non può mai rendere triste il mio personaggio, e io non posso mai rendere triste il suo.",
"The other person only ever adds.": "L'altra persona può solo aggiungere.",
"Gestures from a fixed list. They give no points, so they stay gestures and never become a way to farm points.": "Gesti da una lista fissa. Non danno punti, quindi restano gesti e non diventano mai un modo per accumulare punti.",
"Proximity: when the devices are near, both characters appear. There is nothing to do; being together is enough.": "Vicinanza: quando i dispositivi sono vicini compaiono entrambi i personaggi. Non c'è niente da fare: basta stare insieme.",
"Visibility: each person sees the other's day on the web app, read-only.": "Visibilità: ognuno vede la giornata dell'altro sulla web app, in sola lettura.",
"One special moment a year.": "Un momento speciale all'anno.",
"On the anniversary each device shows a sealed letter written by the other person weeks before. It cannot be read early.": "Nel giorno dell'anniversario ogni dispositivo mostra una lettera sigillata, scritta dall'altra persona settimane prima. Non si può leggere in anticipo.",
"Quiet and calm.": "Silenzioso e calmo.",
"No sounds, no notification pressure, dark screens (black pixels cost nothing on AMOLED), no screen with more than five choices.": "Niente suoni, nessuna pressione da notifiche, schermi scuri (sull'AMOLED i pixel neri non consumano), nessuna schermata con più di cinque scelte.",
"The character with a sad face": "Il personaggio con la faccia triste",
"Low happiness: a sad face, nothing lost.": "Felicità bassa: faccia triste, niente di perso.",
"The character with a happy face": "Il personaggio con la faccia felice",
"High happiness.": "Felicità alta.",
"The list of gestures to send": "La lista dei gesti da mandare",
"Gestures, from a fixed list.": "Gesti, da una lista fissa.",
"Key decisions": "Decisioni chiave",
"Stats hidden in a pull-up panel": "Statistiche nascoste in un pannello a scomparsa",
"My first home screens were packed with icons and looked cheap. The screen is tall and small, so the home shows only the character, the time and the sky; the stats slide up when you want them.": "Le mie prime home erano piene di icone e sembravano scadenti. Lo schermo è alto e piccolo, quindi la home mostra solo il personaggio, l'ora e il cielo; le statistiche salgono quando le vuoi.",
"things on the home: character, time, sky": "elementi nella home: personaggio, ora, cielo",
"A sky that follows the real sun and weather": "Un cielo che segue il sole e il meteo veri",
"The device works out sunrise and sunset from its location and fetches the weather. The character holds an umbrella in the rain and wears a wool hat in the snow. It lives in the same moment of the day as you.": "Il dispositivo calcola alba e tramonto dalla sua posizione e scarica il meteo. Il personaggio tiene un ombrello sotto la pioggia e mette un cappello di lana con la neve. Vive nel tuo stesso momento della giornata.",
"weathers, day and night": "condizioni meteo, di giorno e di notte",
"No backend": "Nessun backend",
"A managed MQTT broker works as a bulletin board with retained messages: no device, and not the web page, needs to be online at the same time as the others. A task added from the phone at 9 reaches the device whenever it next finds Wi-Fi.": "Un broker MQTT gestito fa da bacheca con messaggi conservati: nessun dispositivo, e nemmeno la pagina web, deve essere online nello stesso momento degli altri. Un task aggiunto dal telefono alle 9 arriva al dispositivo appena trova il Wi-Fi.",
"servers of my own": "server miei",
"Proximity, designed twice": "La vicinanza, progettata due volte",
"The first version only searched for the partner while the screen was on, so the characters split up after a few seconds even in the same room. Now the devices search for 4 seconds when the screen wakes, then agree on a meeting every 10 minutes, even with the screen off; after two missed meetings they part. Tested in a two-device simulation and over a real night.": "La prima versione cercava il partner solo a schermo acceso, così i personaggi si separavano dopo pochi secondi anche nella stessa stanza. Ora i dispositivi si cercano per 4 secondi quando lo schermo si accende, poi si danno un appuntamento ogni 10 minuti, anche a schermo spento; dopo due appuntamenti mancati si separano. Testato con una simulazione di due dispositivi e in una notte vera.",
"of radio every 10 minutes, no measurable battery cost": "di radio ogni 10 minuti, senza costo misurabile sulla batteria",
"Battery: measure first, then fix": "Batteria: prima misurare, poi correggere",
"The first device went from 90% to 7% on a 90-minute commute. Instead of guessing, I added a battery diary on the device, then put the processor to sleep while the screen is off.": "Il primo dispositivo è passato dal 90% al 7% in un tragitto di 90 minuti. Invece di tirare a indovinare, ho aggiunto un diario della batteria sul dispositivo, poi ho messo il processore a dormire a schermo spento.",
"on standby, measured on two nights": "in standby, misurato in due notti",
"Ship first, then update over Wi-Fi": "Prima consegnare, poi aggiornare via Wi-Fi",
"On delivery day the swipe animation still lagged. I gave the device anyway and kept testing on mine. Updates are signed, install while charging, and roll back on their own if the new version cannot reach the server.": "Il giorno della consegna l'animazione dello swipe era ancora lenta. Ho consegnato lo stesso e ho continuato a testare sul mio. Gli aggiornamenti sono firmati, si installano durante la ricarica e tornano da soli alla versione precedente se la nuova non raggiunge il server.",
"signed updates with automatic rollback": "aggiornamenti firmati con ripristino automatico",
"Security review before sharing anything": "Revisione di sicurezza prima di condividere",
"Before going further I had the code reviewed independently for security, in four rounds of fixes. Credentials stay on the devices, not in the firmware, and the public repository contains no secrets.": "Prima di andare avanti ho fatto rivedere il codice in modo indipendente per la sicurezza, in quattro giri di correzioni. Le credenziali restano sui dispositivi, non nel firmware, e il repository pubblico non contiene segreti.",
"rounds of review and fixes": "giri di revisione e correzioni",
"Rain: the character holds an umbrella": "Pioggia: il personaggio tiene un ombrello", "Rain": "Pioggia",
"Snow: the character wears a wool hat": "Neve: il personaggio ha un cappello di lana", "Snow": "Neve",
"Night sky with stars and moon": "Cielo notturno con stelle e luna", "Night": "Notte",
"The web app": "La web app",
"The web app on a phone: the character card, streak and tonight's tasks": "La web app sul telefono: la scheda del personaggio, la serie e i task della sera",
"A static page, installable on the phone, styled as the entrance of the tavern where the characters live. Each person edits their own tasks and sees how the other's day is going. The anniversary letter is written here, weeks before.": "Una pagina statica, installabile sul telefono, disegnata come l'ingresso della taverna dove vivono i personaggi. Ognuno modifica i propri task e vede com'è andata la giornata dell'altro. La lettera dell'anniversario si scrive qui, settimane prima.",
"Shown with test data.": "Mostrata con dati di prova.",
"Process": "Processo",
"A PRD first, with explicit non-goals (no smartwatch features, no health sensors, no phone app) and a minimum version to ship if time ran out.": "Prima un PRD, con non-obiettivi espliciti (niente funzioni da smartwatch, niente sensori di salute, niente app per telefono) e una versione minima da consegnare se il tempo fosse finito.",
"Everything that did not need the hardware was built in a PC simulator while the boards were shipping.": "Tutto quello che non richiedeva l'hardware è stato costruito in un simulatore su PC mentre le schede erano in spedizione.",
"Every new screen started as a mockup to choose from, then got built.": "Ogni nuova schermata è partita da un mockup tra cui scegliere, poi è stata costruita.",
"Every fix was measured before and after. The Wi-Fi scan showed \"No networks found\" by mistake in 25 of 50 tries; after the fix, 0 of 50.": "Ogni correzione è stata misurata prima e dopo. La ricerca Wi-Fi mostrava \"No networks found\" per errore in 25 prove su 50; dopo la correzione, 0 su 50.",
"Game rules live apart from the UI and are covered by 245 automated checks.": "Le regole del gioco sono separate dall'interfaccia e coperte da 245 controlli automatici.",
"What I'd do next": "Cosa farei dopo",
"A sixth character, Edgar. I dropped him after several attempts rather than ship one I didn't like.": "Un sesto personaggio, Edgar. L'ho scartato dopo diversi tentativi piuttosto che consegnarne uno che non mi piaceva.",
"Accented letters on the device font, so letters can be written in Italian.": "Le lettere accentate nel font del dispositivo, per poter scrivere le lettere in italiano.",
"The minigame planned for after launch.": "Il minigioco previsto dopo il lancio.",
"device": "dispositivo", "sync": "sincronizzazione",
"MQTT over TLS, ESP-NOW": "MQTT su TLS, ESP-NOW",
"Static app on Cloudflare Pages": "App statica su Cloudflare Pages",
# ---- privacy
"How this site handles personal data: no cookies, no analytics, hosting by GitHub Pages.": "Come questo sito tratta i dati personali: nessun cookie, nessuno strumento di analisi, hosting su GitHub Pages.",
"Last updated: 6 December 2026": "Ultimo aggiornamento: 6 dicembre 2026",
"Who is responsible": "Chi è il titolare",
"This is the personal portfolio of Giancarlo De Matteis, Rome, Italy, who is the data controller. Contact:": "Questo è il portfolio personale di Giancarlo De Matteis, Roma, titolare del trattamento. Contatto:",
"What this site does not do": "Cosa questo sito non fa",
"No cookies, no analytics, no tracking, no advertising.": "Nessun cookie, nessuno strumento di analisi, nessun tracciamento, nessuna pubblicità.",
"No contact forms. The forms on the Operators Academy prototype are a demo: what you type stays in your browser and is not sent or stored anywhere.": "Nessun modulo di contatto. I moduli del prototipo Operators Academy sono dimostrativi: quello che scrivi resta nel tuo browser e non viene inviato né salvato.",
"Fonts and images are served from this site, so your browser does not contact Google or other third parties while you read it.": "Font e immagini sono serviti da questo sito, quindi il tuo browser non contatta Google o altre terze parti mentre lo leggi.",
"The site is hosted on GitHub Pages, run by GitHub, Inc. (USA). When you open a page, GitHub receives technical data such as your IP address and browser details, and may keep them in its logs to run and protect the service. GitHub processes this data as described in the": "Il sito è ospitato su GitHub Pages, gestito da GitHub, Inc. (USA). Quando apri una pagina, GitHub riceve dati tecnici come il tuo indirizzo IP e le informazioni del browser, e può conservarli nei suoi log per far funzionare e proteggere il servizio. GitHub tratta questi dati come descritto nella sua",
"GitHub General Privacy Statement": "informativa privacy",
", including transfers to the United States. The legal basis is my legitimate interest in publishing and securing this site (Art. 6(1)(f) GDPR).": ", compresi i trasferimenti negli Stati Uniti. La base giuridica è il mio legittimo interesse a pubblicare e proteggere questo sito (art. 6, par. 1, lett. f del GDPR).",
"If you email me": "Se mi scrivi",
"I use your address and your message only to reply, and I keep them as long as the conversation needs them.": "Uso il tuo indirizzo e il tuo messaggio solo per risponderti, e li conservo per il tempo necessario alla conversazione.",
"Links to other sites": "Link ad altri siti",
"Links to LinkedIn, ORCID, GitHub, itch.io and journal pages open other sites with their own privacy policies.": "I link a LinkedIn, ORCID, GitHub, itch.io e alle riviste aprono altri siti, con le loro informative.",
"Your rights": "I tuoi diritti",
"Under the GDPR you can ask for access to, correction or deletion of your data, restrict or object to its processing, and complain to a supervisory authority. In Italy that is the": "In base al GDPR puoi chiedere l'accesso ai tuoi dati, la rettifica o la cancellazione, limitarne il trattamento od opporti, e presentare reclamo a un'autorità di controllo. In Italia è il",
". For data held in GitHub's logs, GitHub is the one who can act on it.": ". Per i dati nei log di GitHub, è GitHub a poter intervenire.",
}
# Strings that read the same in both languages (names, tags, numbers, symbols)
SAME = set("""Giancarlo De Matteis|website|≡|LinkedIn|GitHub|ORCID|ResearchGate|Email|Email: hello@giancarlodematteis.com|The Black Cat|4|300+|3|2|0|ELIS Innovation Hub|Link Campus University|Link Campus University, 2023-2025|2023-2025|Green Skills|Digital Skills|Entrepreneurship|Social & Career Skills|Erasmus+|esp32-s3|c++ / lvgl|mqtt over tls|esp-now|ota updates|DeskDex|Il Condominio ↗|Hold My Hand ↗|UI/UX & Gamification Designer, ELIS Innovation Hub|Pixel art|peer-reviewed|2026|2024|G. De Matteis|hello@giancarlodematteis.com|CV (EN)|CV (IT)|© 2026 Giancarlo De Matteis|Home|~3 s|2 h → 20 h|OTA|hardware|ESP32-S3, 2.06" AMOLED|C++, Arduino, LVGL 9.3|web|GitHub ↗|← Home|Privacy|Privacy · Giancarlo De Matteis|Hosting|.|Garante per la protezione dei dati personali|Beyond One-Size-Fits-All: A Systematic Literature Review of Adaptive Gamification Strategies and Frameworks in the Age of AI|B. Botte, G. Marinensi,|, S. Bakkes, H. Aarts, R. Veltkamp. Games and Learning Alliance (GALA).|From Theory to Practice: A Systematic Literature Review of Gamified Flipped Learning in Higher Education|G. Marinensi, M. Di Lallo,|, R. Pizolli, M. Romero Carbonell. Italian Journal of Educational Technology, 32(3).|L'innovazione dei Servizi Pubblici attraverso l'Intelligenza Artificiale|A. Opromolla, L. Parisi,|, R. Pizolli, L. Trodini. Mediascapes Journal, 23(1).|Adaptive Gamification: A systematic literature review|EN|IT|Read in English|C++|HTML|CSS|JavaScript|TypeScript|Python|Java|C++ (ESP32, LVGL)|HTML / CSS|Node.js|Vite|Docker|GitHub Actions|Cloudflare Pages|MQTT|pytest|Node test runner|Git|Figma|Aseprite (pixel art)|Godot, GDevelop|Moodle|Claude Code|1|6,330|9|< 250 ms|JavaScript, Vite|CodeMirror, parse5|Open the tool ↗|Il Condominio|Hold My Hand If I Get Scared|MelonJam 6|Il Condominio ↗|Hold My Hand If I Get Scared ↗|Operators Academy landing ↗|Design|Open source|Workskin Lab|blimpy ↗|python|astropy|pytest|PR #287 ↗|Issue #284 ↗|−0°|Commit ↗|claude code|typescript|Workskin Lab ↗|javascript|vite|za-code-ten ↗|claude code plugins|typescript hooks|node.js|DeskDex ↗|GDPR|PR #90 ↗|The Black Cat ↗|android webview|mqtt|vanilla js|f-ck_data_brokers|python / json|Pull request #90 ↗|Issue #89 ↗""".split('|'))

ATTRS = ('alt', 'aria-label', 'title')
missing = set()

def tr(text):
    norm = ' '.join(html.unescape(text).split())
    if not norm: return text
    if norm in IT:
        lead = text[:len(text) - len(text.lstrip())]; trail = text[len(text.rstrip()):]
        return lead + html.escape(IT[norm], quote=False) + trail
    if norm not in SAME and norm not in IT.values(): missing.add(norm)
    return text

def tr_attr(m):
    name, q, val = m.group(1), m.group(2), m.group(3)
    norm = ' '.join(html.unescape(val).split())
    if norm in IT: return f'{name}={q}{html.escape(IT[norm])}{q}'
    if norm not in SAME: missing.add(norm)
    return m.group(0)

def convert(src, path):
    s = src
    # head: lang, canonical, og:url, og meta, description
    s = s.replace('<html lang="en"', '<html lang="it"', 1)
    s = s.replace(f'<link rel="canonical" href="https://giancarlodematteis.com{path}">', f'<link rel="canonical" href="https://giancarlodematteis.com/it{path}">')
    s = s.replace(f'<meta property="og:url" content="https://giancarlodematteis.com{path}">', f'<meta property="og:url" content="https://giancarlodematteis.com/it{path}">\n<meta property="og:locale" content="it_IT">')
    def meta(m):
        val = m.group(2); norm = ' '.join(html.unescape(val).split())
        if norm in IT: return m.group(1) + html.escape(IT[norm]) + m.group(3)
        if norm not in SAME: missing.add(norm)
        return m.group(0)
    s = re.sub(r'(<meta (?:name="description"|property="og:title"|property="og:description") content=")([^"]*)(")', meta, s)
    s = re.sub(r'(<title>)([^<]*)(</title>)', lambda m: m.group(1) + tr(m.group(2)) + m.group(3), s)
    # internal links to the Italian pages
    s = re.sub(r'href="/(#[^"]*)?"', lambda m: f'href="/it/{m.group(1) or ""}"', s)
    s = s.replace('href="/the-black-cat/', 'href="/it/the-black-cat/').replace('href="/privacy/', 'href="/it/privacy/').replace('href="/workskin-lab/', 'href="/it/workskin-lab/')
    # language switch: point back to English (after the link rewrite above)
    s = re.sub(r'<a class="lang-sw"[^>]*>.*?</a>', f'<a class="lang-sw" href="{path}" hreflang="en" lang="en" aria-label="Read in English"><span aria-hidden="true">IT</span><b>EN</b></a>', s, count=1, flags=re.S)
    # link preview image in Italian
    s = s.replace('https://giancarlodematteis.com/assets/og.png', 'https://giancarlodematteis.com/assets/og-it.png')
    # hero CV button downloads the Italian CV
    s = s.replace('<a class="btn" href="/cv/CV_Giancarlo_De_Matteis_EN.pdf" download>Download CV</a>', '<a class="btn" href="/cv/CV_Giancarlo_De_Matteis_IT.pdf" download>Download CV</a>')
    # theme switch labels set by the script
    s = s.replace("'Switch to light theme':'Switch to dark theme'", "'Passa al tema chiaro':'Passa al tema scuro'")
    # translate text nodes and attributes outside <style>/<script>
    parts = re.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', s, flags=re.S)
    out = []
    for part in parts:
        if part.startswith('<style') or part.startswith('<script') or part.startswith('<title') or part.startswith('<!'):
            out.append(part)
        elif part.startswith('<'):
            if part.startswith('<meta') or part.startswith('<link'):
                out.append(part); continue
            out.append(re.sub(r'\b(%s)=(["\'])(.*?)\2' % '|'.join(ATTRS), tr_attr, part))
        else:
            out.append(tr(part))
    return ''.join(out)

for src, path in PAGES.items():
    s = convert(open(src, encoding='utf-8').read(), path)
    dst = 'it/' + src
    os.makedirs(os.path.dirname(dst) or 'it', exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(s)
    print('wrote', dst)

if missing:
    print('\nUntranslated strings (add them to IT or SAME):')
    for m in sorted(missing): print('  ', repr(m))
    sys.exit(1)
