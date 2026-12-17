# Stappenplan: van lege repo naar de progress review in januari

Concept, 15 december 2026. Dit is een werkdocument: vink af wat klaar is, en pas aan wat niet meer klopt.

## Uitgangspunten

- Aanname: de progress review is in de week van 25 tot en met 29 januari 2027. Dat volgt uit de mijlpaal
  van 31 januari in je proposal ("RQ1 results, progress review and freeze initial update methods"). Is de
  meeting eerder, zie "Als de meeting eerder is" onderaan.
- Je werkt fulltime aan de thesis, met minder tijd tussen 24 december en 3 januari.
- De nieuwe repo begint leeg. Uit de pilots neem je kennis mee, geen code: wat je nodig hebt, herschrijf je
  schoon en met tests.
- Pilotresultaten zijn geen thesisresultaten. Ze verklaren het ontwerp; de getallen voor de thesis komen
  uit nieuwe runs volgens het protocol.
- Je proposals staan niet in de repo. Ze bevatten je studentnummer en de namen van je begeleiders, en de
  repo wordt later openbaar: je proposal zet de bevroren regels "in the public repository". De schrijfregels
  in `.claude/rules/writing.md` zijn uit de proposals afgeleid, met twee citaten.

## Wat je eind januari laat zien

Minimum, volgens maand 2 en 3 van je plan en WP1 en WP4 in je universiteitsproposal:

1. Evaluatieprotocol v1. Het RQ1-deel is bevroren (tag `protocol-v1`) en vóór de definitieve runs
   goedgekeurd door je begeleiders.
2. RQ1-benchmark v1 op DQC en EBA. Per taak: de oude regel, de change notice, de expertversie (answer key),
   de datums en het type wijziging (naam, logica, notatie).
3. RQ1-resultaten op DQC voor beide stappen: regels vinden en regels updaten. Baselines zonder AI en
   minstens één model, vijf runs per opzet, met 95%-betrouwbaarheidsintervallen, uitgesplitst naar type
   wijziging en naar vóór en na de release van het model.
4. RQ1 op EBA: de baselines en één model op een steekproef.
5. Monitoring draait: een dagelijks archief van DQC-, FASB- en EBA-publicaties met tijdstempel en hash.
   Dat is de basis voor de prospectieve RQ1-run vanaf februari.
6. Een korte voortgangsnotitie en slides. Elk getal is herleidbaar tot een script en een resultatenbestand.

Als het lukt:

7. Een tweede modelfamilie op DQC.
8. D4 gestart: reviewprotocol, reviewsheet en de eerste 30 tot 50 items; tweede beoordelaar geregeld.
9. Thesis: hoofdstukindeling en een eerste versie van de secties Data en Methode (RQ1).

Na de meeting, met akkoord van je begeleiders: de RQ1-methode bevriezen (tag `rq1-v1`) voor de
prospectieve run vanaf februari.

### Afwijkingen van je proposal

Benoem deze zelf in de notitie en de meeting:

- Maand 1 van je plan (november) bevatte het protocol met de drempels, de rule-change benchmark, het
  bijwerken van de SEC-data en de rule register. Het protocol wordt begin januari af, de benchmark in week
  1, de SEC-data volgt met D4, en de rule register begint als de tabel met regelversies van de benchmark.
- Monitoring en archief hadden de mijlpaal van 15 december; ze starten nu, in week 51.
- D4 zou in maand 2 en 3 starten. In dit plan start D4 alleen als er tijd over is, anders in februari.
- De tweede modelfamilie en de volledige EBA-modelruns kunnen naar februari schuiven. Dat is uitstel,
  geen schrappen: RQ1 op DQC en EBA en twee modelfamilies horen bij de minimale scope.

## Wat er al ligt (pilots, september tot november 2026)

Details staan in de pilot-repo, in `docs/pilot_report.md` en `docs/pilot_b_rule_maintenance.md`.

- DQC 2023 tot 2026: 62 inhoudelijke logische wijzigingen en 56 nieuwe sub-rules. 28 van de 62 worden
  verklaard door de deprecated-concepts-bestanden van de taxonomie.
- EBA: 1.406 formulewijzigingen in 1.094 regels, waarvan 266 alleen notatie.
- Radar zonder AI: 23 van de 42 gemarkeerde regels waren echt gewijzigd (precision 0,55), en 23 van de 57
  gewijzigde regels werden gevonden (recall 0,40). Constant-bestanden werden nog niet aan regels
  toegekend.
- Updaten, 16 makkelijke gevallen: find-and-replace 10 goed, Qwen2.5-Coder-7B 14 goed.
- Bekendheid van het model met de regels: herschreven DQC-regels haalden ongeveer 41% van de alerts van de
  echte regels bij 10 regels van vóór de modelrelease, en 3% en 13% bij 6 latere regels. De splitsing vóór
  en na release is dus geen detail.

Gevolg: de informatieve taken zijn de moeilijke. Dat zijn de wijzigingen die de change files niet
verklaren, de EBA-tabelwijzigingen, en het vinden van de geraakte regels.

## Werkwijze

- **Instructies.** Claude leest elke sessie `CLAUDE.md` (project-, onderzoeks- en git-regels),
  `.claude/rules/code-style.md` (codestijl, met een fout en een goed voorbeeld) en
  `.claude/rules/writing.md` (schrijfstijl). Doet Claude iets wat je niet wilt, voeg dan één regel toe.
  Houd `CLAUDE.md` onder de 200 regels: langer gaat ten koste van de naleving.
- **Afdwingen.** Na elke bewerking draaien ruff en `tools/check_style.py`. Wat niet automatisch te
  repareren is, gaat direct terug naar Claude. Gemeld worden onder meer:
  - docstrings van meer dan één regel, docstrings die alleen de naam herhalen en Args/Returns-secties;
  - verhalend commentaar ("# Create a dictionary for the rules"), sectiecommentaar en banners;
  - type hints op lokale variabelen en in tests, `Any`, `cast` en `TypedDict`;
  - brede of stille excepts en `print` in bibliotheekcode;
  - emoji, em dashes en typische AI-woorden in documenten.

  Op een typisch AI-voorbeeld vangt de controle alle negen kenmerken. Op de code van je pilot slaat hij 55
  keer aan, waarvan 44 keer op lange module-docstrings: precies het patroon dat je kwijt wilt.
- **Jij zet de toon.** Schrijf de eerste module zelf, of herschrijf hem tot hij precies is zoals jij code
  wilt. Zet hem daarna in `code-style.md` als referentie. Claude imiteert wat er al in de repo staat.
- **Kleine opdrachten.** Bijvoorbeeld: "Schrijf in `src/dqrules/dqc.py` een functie die één
  XULE-regelbestand splitst in sub-rules. Input: de tekst van het bestand. Output: een dict van
  sub-rule-id naar code zonder commentaar. Test in `tests/test_dqc.py` met een inline voorbeeld van tien
  regels XULE. Geen andere bestanden." Een vage opdracht als "bouw de benchmark" levert juist opgeblazen
  code op.
- **Eindcontrole.** Elke taak waarin Claude bestanden wijzigt, eindigt met `/controle`:
  1. Claude draait ruff, de stijlcontrole en de tests, en repareert wat faalt.
  2. Een onafhankelijke reviewer (`.claude/agents/reviewer.md`) leest de wijziging regel voor regel. Hij
     krijgt alleen de taak en de gewijzigde bestanden, niet de mening van Claude, en wijzigt zelf niets.
  3. Claude verwerkt de bevindingen en legt wat een beslissing vraagt aan jou voor.
  4. Claude sluit af met een sectie "Controle": wat gecheckt is, wat gevonden is en wat open staat.

  Twee vangnetten zorgen dat dit niet vergeten wordt. Stopt Claude met niet-gecommitte wijzigingen, dan
  draait een hook de checks opnieuw; Claude repareert alleen wat het zelf veranderde en meldt de rest. En
  bij elke push draaien dezelfde checks in GitHub Actions. Wacht Claude op jouw OK, dan wijzigt het niets
  en meldt het alleen wat faalt. Jij kunt `/controle` ook zelf aanroepen.
- **Jij leest de diff.** Claude commit alleen op zijn werkbranch; jij merget pas naar `main` als je elke
  regel kunt uitleggen. Dat moet bij je verdediging ook.

## Weekplanning

### Week 51 (di 15 tot vr 18 december): fundament

Jij:
- [ ] Maak op GitHub een lege, private repo `masterthesis_rule_maintenance` aan. Daarna zet Claude de
  basisset erin en controleert het of CI groen is.
- [ ] Mail je begeleiders. Vraag naar de datum en vorm van de progress review (presentatie, notitie,
  demo). Vraag ook om een kort overleg rond 13 januari, zodat ze het protocol goedkeuren vóór de
  definitieve runs.
- [ ] Vraag wie de tweede beoordelaar wordt: voor een steekproef van de benchmarkclassificatie en voor
  100 D4-items. Vraag het nu, want het kost die persoon tijd in januari.
- [ ] Loop de punten uit maand 1 van je plan na: ethische toetsing (nodig, ingediend?), Hábrók-account
  (GPU-toegang, opslag) en de Avanade-laptop.
- [ ] Check de regels van je opleiding over AI-gebruik in de thesis, en spreek met je begeleiders af hoe
  je het verantwoordt. "Niet AI-achtig" betekent goede code die je zelf kunt verdedigen, niet AI-gebruik
  verbergen. De instructies in `.claude/` laten precies zien hoe je met AI werkt.
- [ ] Neem beslissing 1 tot en met 4 uit de tabel "Beslissingen".
- [ ] Lees `CLAUDE.md`, de twee rules-bestanden en `.claude/agents/reviewer.md`, en pas aan wat niet bij
  je past.

Met Claude:
- [ ] Eerste module: DQC-regelversies inlezen per taxonomiejaar en splitsen in sub-rules, met tests. Jij
  schrijft of herschrijft hem tot het jouw stijl is. Daarna zet je hem als referentie in `code-style.md`.
- [ ] Archief-job als geplande GitHub Action, zodat hij ook in de kerstvakantie draait.
  - Elke dag de releasepagina's van DQC, FASB en EBA ophalen.
  - In git alleen URL, tijdstip van eerste waarneming, SHA256 en kleine teksten; grote pakketten niet.
  - Bij een gewijzigde hash het nieuwe pakket downloaden.

Klaar als: de repo staat en CI is groen, de eerste module is van jou, en het archief heeft zijn eerste
snapshot.

### Week 52 (ma 21 tot do 24 december): data voor RQ1 en protocol in concept

Met Claude:
- [ ] Bronnen ophalen met een manifest per download (URL, datum, SHA256, versie):
  - de DQC-regels op een vaste commit;
  - de FASB-taxonomieën 2023 tot 2026, inclusief de deprecated-concepts-bestanden;
  - de EBA-validatieregels (workbooks);
  - de EBA DPM, nodig voor de tabelwijzigingen. Die ontbrak in de pilot.
- [ ] Datumtabel: de publicatiedatum van elke DQC-versie en EBA-release, en de releasedatum van elk model
  dat je overweegt. Elke datum met bron.
- [ ] Begin aan de DQC-takenbouwer. Die vergelijkt sub-rules per jaarpaar en deelt ze in:
  - ongewijzigd, alleen het bericht, alleen administratieve wijzigingen (zoals `$rule_id`, `rule-focus`
    en `effectiveDate`), logica, toegevoegd of verwijderd;
  - nu ook met toekenning van constant-bestanden aan regels.
- [ ] Als het lukt: de SEC Financial Statement Data Sets bijwerken tot het laatste kwartaal. Die zijn
  nodig voor D4.

Jij:
- [ ] Protocol v1 in concept, in `docs/protocol.md`. Claude kan een eerste opzet maken uit je proposal;
  de keuzes zijn van jou (beslissing 5 tot en met 8).
- [ ] Controleer één keer of het archief gedraaid heeft.

Klaar als: alle RQ1-bronnen staan lokaal met een manifest, `data/` is met één script opnieuw op te bouwen,
en het protocol staat in concept.

### Week 53 (ma 28 december tot vr 1 januari): rustig aan

- [ ] Vrij, of licht werk. Lees de nieuwe papers uit 2026 (LeDQeR, AuDQ, Rehberger et al.). Bouw de
  referentielijst op als BibTeX, met gecontroleerde DOI's en arXiv-id's.

### Week 1 (ma 4 tot vr 8 januari): benchmark en protocol

Jij:
- [ ] Protocol afmaken en uiterlijk dinsdag 5 januari naar je begeleiders. Het protocol legt vast:
  - de taken en de split, en de methodes (stap 1: a tot c, stap 2: a tot e);
  - de maten, de vijf runs, de parameters en de intervallen;
  - de strata vóór en na modelrelease, en wat telt als "niet toepasbaar";
  - de drempels voor RQ2 en RQ3, nog als concept.
- [ ] Laat de tweede beoordelaar een steekproef van de classificatie controleren, en bereken Cohen's kappa.

Met Claude:
- [ ] Benchmark v1 DQC afmaken. Per taak: de oude regel, de change notice, de expertversie, de datums,
  het type en de oorzaak (wel of niet verklaard door de taxonomiebestanden).
- [ ] Rule register v0: één tabel met elke regelversie (id, bron, versie, publicatiedatum en status), als
  basis voor het platform.
- [ ] Benchmark v1 EBA:
  - formuleparen per release;
  - notatie genormaliseerd (drie naar vier cijfers);
  - tabelwijzigingen gekoppeld aan de DPM, minstens voor een steekproef.
- [ ] Baselines draaien op DQC en EBA: de radar op naam (met constant-bestanden), de regel ongewijzigd
  laten, en find-and-replace.
- [ ] Scoringcode met tests:
  - exacte logische match na normalisatie;
  - de DQC-testcases via Arelle;
  - precision, recall en reviewlast;
  - bootstrap-intervallen.

Klaar als: het protocol is verstuurd, benchmark v1 en de baselines staan voor DQC en EBA, en de scoring is
getest.

### Week 2 (ma 11 tot vr 15 januari): RQ1 met modellen

Met Claude:
- [ ] Modellen op Hábrók:
  - vaste revisies met SHA256;
  - één inferentie-engine met een vaste versie;
  - logging van elke call.

  Lukt vLLM niet binnen een dag, stap dan over op llama.cpp zoals in de pilot.
- [ ] Prompts ontwikkelen op de developmentset. Bewaar ze als tekstbestanden in `prompts/`.

Jij:
- [ ] Is het protocol goedgekeurd? Bevries het dan met tag `protocol-v1`. Start de definitieve runs pas
  daarna.
- [ ] Prompts bevriezen met tag `rq1-prompts-v1`.

Met Claude:
- [ ] Definitieve runs op DQC met het eerste model, vijf runs per opzet: stap 1 (vinden) en stap 2
  (updaten, niveau c tot e).
- [ ] EBA: één model op een steekproef.
- [ ] Als het lukt: de tweede modelfamilie starten.

Klaar als: de definitieve DQC-runs van het eerste model en de EBA-steekproef staan gelogd in
`results/rq1/`.

### Week 3 (ma 18 tot vr 22 januari): analyse en schrijven

Met Claude:
- [ ] Analysescript: tabellen en figuren direct uit de resultatenbestanden. Met intervallen, per type
  wijziging en per stratum vóór en na modelrelease.
- [ ] Als het lukt: D4-kandidaten selecteren uit gewijzigde filings. Maak een reviewsheet met een aparte
  kolom voor eventuele modelsuggesties.

Jij:
- [ ] Kijk een steekproef met de hand na van de voorstellen die afwijken van de expertversie: zijn ze
  gelijkwaardig of fout?
- [ ] Lees de resultaten een eerste keer: wat zie je, wat verrast je, wat klopt niet? Zet dat in het
  logboek voordat je gaat schrijven.
- [ ] Voortgangsnotitie van 2 à 3 pagina's en slides in concept:
  - gepland tegenover gedaan, met de afwijkingen hierboven;
  - de RQ1-resultaten en hun beperkingen;
  - de planning voor februari tot en met juli;
  - de beslissingen die je van je begeleiders nodig hebt.
- [ ] Als het lukt: het D4-reviewprotocol schrijven en de eerste 30 tot 50 items beoordelen.

Klaar als: alle getallen voor de meeting bestaan als bestand, de analyse geeft in een schone sessie
dezelfde uitkomst, en notitie en slides staan in concept.

### Week 4 (ma 25 tot vr 29 januari): versturen en presenteren

Jij:
- [ ] Getallencheck: vink elk getal in de notitie en de slides af tegen het bronbestand.
- [ ] Doe een proefpresentatie voor iemand die het onderwerp niet kent.
- [ ] Verstuur de notitie en de slides uiterlijk twee werkdagen voor de meeting. Valt de meeting vroeg in
  de week, dan schuift dit naar de vrijdag van week 3.
- [ ] Als het lukt: voor de thesis een hoofdstukindeling en een eerste versie van Data en Methode (RQ1).

Met Claude:
- [ ] `/code-review` (ingebouwd in Claude Code) op alle code die de resultaten maakt.
- [ ] De README bijwerken: hoe je de RQ1-resultaten reproduceert.

Na de meeting:
- [ ] Feedback verwerken. Zet protocolwijzigingen in de change log, met datum en reden.
- [ ] De RQ1-methode bevriezen met tag `rq1-v1`. Dan kan de prospectieve run starten.

## Slides voor de meeting (voorstel, ongeveer 10)

1. De vraag in één figuur: de workflow uit je proposal.
2. Waar je staat ten opzichte van de planning, met de afwijkingen.
3. De benchmark: het aantal taken per bron en per type.
4. RQ1 stap 1: precision, recall en reviewlast per methode.
5. RQ1 stap 2: updates per methode en per type wijziging, met intervallen.
6. Waar AI meer doet dan find-and-replace, en waar niet: twee echte voorbeelden.
7. Bekendheid van het model met de regels: resultaten vóór en na de modelrelease.
8. Wat niet werkte, en de beperkingen.
9. De planning voor februari tot en met juli: wat je bevriest, en de prospectieve run.
10. De beslissingen die je van je begeleiders nodig hebt.

## Beslissingen, met mijn voorstel

| # | Beslissing | Voorstel |
|---|---|---|
| 1 | Naam van repo en pakket | `masterthesis_rule_maintenance` en `dqrules`, in lijn met `dqstress` uit de pilot. De naam `masterthesis` is al in gebruik voor je feasibility-pilot van oktober. |
| 2 | Python en tooling | Python 3.12, uv en pytest, zoals in de pilot. Nieuw zijn ruff, uv_build en de stijlcontrole. |
| 3 | Waar de thesis-LaTeX staat | In de repo (`thesis/`), zodat figuren en tabellen direct uit de scripts komen. Overleaf alleen als je begeleiders daar willen meelezen. |
| 4 | Wie de tweede beoordelaar is | Vragen aan je begeleiders in week 51. |
| 5 | Development- en testset voor RQ1 | Development: DQC 2023→2024 en het oudste EBA-releasepaar. Test: de rest. De nieuwste wijzigingen zitten het minst waarschijnlijk in de trainingsdata. Let op: DQC 2023→2024 bevat maar 1 van de 28 verklaarde wijzigingen en 1 van de 16 updategevallen uit pilot B. Is dat te weinig om prompts op te ontwikkelen, neem dan een kleine vaste steekproef uit elk jaarpaar als development. |
| 6 | Welke wijzigingen meetellen voor stap 2 | De hoofdtaak zijn wijzigingen die uit de standaard volgen. Correcties van de experts zelf (zonder change notice) rapporteer je apart, want dat is een andere taak. |
| 7 | Wat telt als correcte update | Primair: exacte logische match na normalisatie. Secundair: slagen op de DQC-testcases. Daarnaast een steekproef van afwijkingen met de hand. |
| 8 | Modellen in januari | Qwen2.5-Coder-7B (vergelijkbaar met de pilot) en gpt-oss-20B als tweede ontwikkelaar. OLMo 2 daarna, voor de controle op de trainingsdata. |
| 9 | Inferentie op Hábrók | vLLM in een Apptainer-container met een vaste versie. Lukt dat niet binnen een dag, dan llama.cpp. |

## Als het krap wordt

Schuif in deze volgorde naar februari:

1. de tweede modelfamilie;
2. de volledige EBA-modelruns (de EBA-baselines en de steekproef blijven);
3. de start van D4;
4. de thesisteksten, behalve de indeling.

Dat is uitstel, geen schrappen. Je proposal schrapt bij tijdgebrek eerst ESEF, daarna het aantal modellen
en dan de lengte van de prospectieve run; de held-out evaluatie blijft.

Nooit uitstellen of schrappen:

- het protocol vóór de definitieve runs;
- de scheiding tussen development en test;
- de baselines;
- de vijf runs per opzet;
- de splitsing vóór en na modelrelease;
- de herleidbaarheid van elk getal.

## Als de meeting eerder is

Valt de meeting rond half januari, laat dan protocol v1, benchmark v1, de baselines en de eerste
modelresultaten op DQC zien. Presenteer EBA, het tweede model en D4 als "gestart", met een datum waarop
ze af zijn.

## Ritme

- Elke werkdag: kleine commits. Neem aan het eind twee minuten voor het logboek (zeg "logboek" tegen
  Claude) en voor de vinkjes hier.
- Na elke taak: `/controle`. Claude doet dit zelf; jij kunt het ook aanroepen. Daarna lees jij de diff.
- Elke vrijdag:
  - dit plan bijwerken;
  - checken of het archief gedraaid heeft;
  - een update van vijf regels naar je externe begeleider (en naar je interne, als jullie dat afspreken).
- Vóór elke tag: ook `/code-review`, en de README bijgewerkt.
