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

## Wat je eind januari laat zien

Minimum voor een goede meeting:

1. Evaluatieprotocol v1. Het RQ1-deel is bevroren (tag `protocol-v1`) en vóór de definitieve runs
   goedgekeurd door je begeleiders.
2. RQ1-benchmark v1 op DQC. Per taak: de oude regel, de change notice, de expertversie (answer key), de
   datums en het type wijziging (naam, logica, notatie).
3. RQ1-resultaten op DQC voor beide stappen: regels vinden en regels updaten. Baselines zonder AI en
   minstens één model, vijf runs per opzet, met 95%-betrouwbaarheidsintervallen, uitgesplitst naar type
   wijziging en naar vóór/na de release van het model.
4. Monitoring draait: een dagelijks archief van DQC-, FASB- en EBA-publicaties met tijdstempel en hash.
   Dat is de basis voor de prospectieve RQ1-run vanaf februari, en de mijlpaal van 15 december.
5. Een korte voortgangsnotitie en slides. Elk getal is herleidbaar tot een script en een resultatenbestand.

Als het lukt:

6. RQ1 op EBA: baselines plus één model op een steekproef.
7. Een tweede modelfamilie op DQC.
8. D4 gestart: reviewprotocol, reviewsheet en de eerste 30 tot 50 items; tweede beoordelaar geregeld.
9. Thesis: hoofdstukindeling en een eerste versie van de secties Data en Methode (RQ1).

Na de meeting, met akkoord van je begeleiders: de RQ1-methode bevriezen (tag `rq1-v1`) voor de
prospectieve run vanaf februari.

## Wat er al ligt (pilots, september tot november 2026)

Details staan in de pilot-repo, `docs/pilot_b_rule_maintenance.md`.

- DQC 2023 tot 2026: 62 inhoudelijke logische wijzigingen en 56 nieuwe sub-rules. 28 van de 62 worden
  verklaard door de deprecated-concepts-bestanden van de taxonomie.
- EBA: 1.406 formulewijzigingen in 1.094 regels, waarvan 266 alleen notatie.
- Radar zonder AI: precision 0,55, recall 0,40. Constant-bestanden werden nog niet aan regels toegekend.
- Updaten, 16 makkelijke gevallen: find-and-replace 10 goed, Qwen2.5-Coder-7B 14 goed.
- Bekendheid van het model met de regels: herschreven DQC-regels haalden 41% van de alerts bij regels van
  vóór de modelrelease en 3 tot 13% bij latere. De splitsing vóór/na release is dus geen detail.

Gevolg: de informatieve taken zijn de moeilijke. Dat zijn de wijzigingen die de change files niet
verklaren, de EBA-tabelwijzigingen, en het vinden van de geraakte regels.

## Hoe je zorgt dat de code niet AI-gegenereerd oogt

Je vroeg of één md-bestand met alles wat je wilt genoeg is. Het is de basis, maar het werkt pas met vier
lagen samen.

1. **Instructies die Claude elke sessie leest.**
   - `CLAUDE.md` bevat de projectregels, de onderzoeksregels en de git-afspraken.
   - `.claude/rules/code-style.md` bevat de codestijl: geen docstring tenzij een naam het niet kan zeggen,
     en dan één regel; commentaar alleen voor het waarom. Met een fout en een goed voorbeeld.
   - `.claude/rules/writing.md` bevat de schrijfstijl, afgeleid van je twee proposals. Die staan als gouden
     standaard in `docs/reference/`.

   Doet Claude iets wat je niet wilt, voeg dan één regel toe. Zo groeien de bestanden uit echte fouten en
   niet uit theorie. Houd `CLAUDE.md` onder de 200 regels: langer gaat ten koste van de naleving.
2. **Tools die het afdwingen.** Na elke bewerking door Claude draaien ruff en `tools/check_style.py`.
   Wat niet automatisch te repareren is, gaat direct terug naar Claude:
   - docstrings van meer dan één regel, Args/Returns-secties en docstrings in tests;
   - verhalend commentaar ("# Loop over the rules"), commentaarblokken, banners en TODO's;
   - type hints op lokale variabelen en in tests, verouderde typing-imports, `Any`, `cast` en `TypedDict`;
   - brede of stille excepts, `print` in bibliotheekcode en uitgecommentarieerde code;
   - emoji, em dashes en typische AI-woorden in documenten ("delve", "furthermore").

   Op de code van je pilot slaat deze controle 54 keer aan, vooral op lange docstrings. Dat is precies het
   patroon dat je kwijt wilt.
3. **Jij zet de toon.** Schrijf de eerste module zelf, of herschrijf hem, tot hij precies is zoals jij code
   wilt. Zet hem daarna in `code-style.md` als referentie. Claude imiteert wat er al in de repo staat; in
   een lege repo valt het terug op zijn eigen gewoontes.
4. **Elke taak eindigt met de eindcontrole.** Zie hieronder. Daarna review jij de diff en commit je pas als
   je elke regel kunt uitleggen. Dat moet bij je verdediging ook.

## De eindcontrole

Elke taak waarin Claude bestanden wijzigt, eindigt met `/controle`. Dat staat als vaste werkwijze in
`CLAUDE.md` en gaat in vier stappen:

1. De checks draaien: ruff, de stijlcontrole en de tests. Wat faalt, repareert Claude.
2. Een onafhankelijke reviewer (een subagent, `.claude/agents/reviewer.md`) leest de wijziging regel voor
   regel. Hij krijgt alleen de taak en de lijst met gewijzigde bestanden, niet de mening van Claude. Hij
   kijkt naar de onderzoeksregels, de correctheid, de codestijl, de tests en de schrijfstijl. Zelf wijzigt
   hij niets.
3. Claude verwerkt de bevindingen. Wat een beslissing vraagt, legt het aan jou voor.
4. Claude sluit af met een korte sectie "Controle": wat er gecheckt is, wat de reviewer vond en wat er nog
   open staat.

Twee vangnetten zorgen dat dit niet vergeten wordt. Stopt Claude terwijl er niet-gecommitte wijzigingen
zijn, dan draait een hook de checks opnieuw en stuurt hij een fout terug naar Claude. En bij elke push
draaien dezelfde checks in GitHub Actions. Jij kunt `/controle` ook zelf aanroepen, op elk moment.

Zo ziet een goede opdracht eruit: "Schrijf in `src/dqrules/dqc.py` een functie die één XULE-regelbestand
splitst in sub-rules. Input: de tekst van het bestand. Output: een dict van sub-rule-id naar code zonder
commentaar. Test in `tests/test_dqc.py` met een inline voorbeeld van tien regels XULE. Geen andere
bestanden." Een vage opdracht als "bouw de benchmark" levert juist de opgeblazen code op die je niet wilt.

Een kanttekening. "Niet AI-achtig" betekent: goede code die je zelf kunt verdedigen. Het betekent niet dat
je AI-gebruik verbergt. Check de regels van je opleiding over AI-gebruik in de thesis en spreek met je
begeleiders af hoe je het verantwoordt. `CLAUDE.md` in de repo helpt daarbij: het laat precies zien hoe je
met AI werkt.

## Weekplanning

### Week 51 (di 15 tot vr 18 december): fundament

Jij:
- [ ] Mail je begeleiders. Vraag naar de datum en vorm van de progress review (presentatie, notitie,
  demo). Vraag ook om een kort overleg rond 13 januari, zodat ze het protocol goedkeuren vóór de
  definitieve runs.
- [ ] Vraag wie de tweede beoordelaar wordt: voor een steekproef van de benchmarkclassificatie en voor
  100 D4-items. Vraag het nu, want het kost die persoon tijd in januari.
- [ ] Loop de punten uit maand 1 van je plan na: ethische toetsing (nodig, ingediend?), Hábrók-account
  (GPU-toegang, opslag) en de Avanade-laptop.
- [ ] Check de regels over AI-gebruik (zie hierboven).
- [ ] Neem beslissing 1 tot en met 4 uit de tabel "Beslissingen".
- [ ] Lees `CLAUDE.md`, de twee rules-bestanden en `.claude/agents/reviewer.md`, en pas aan wat niet bij
  je past.

Met Claude:
- [x] Repo aangemaakt met de basisbestanden, de hooks, `/controle`, de reviewer en CI (15 december).
- [ ] Eerste module: DQC-regelversies inlezen per taxonomiejaar en splitsen in sub-rules, met tests. Jij
  schrijft of herschrijft hem tot het jouw stijl is. Daarna zet je hem als referentie in `code-style.md`.
- [ ] Archief-job als geplande GitHub Action, zodat hij ook in de kerstvakantie draait.
  - Elke dag de releasepagina's van DQC, FASB en EBA ophalen.
  - In git alleen URL, tijdstip van eerste waarneming, SHA256 en kleine teksten; grote pakketten niet.
  - Bij een gewijzigde hash het nieuwe pakket downloaden.

Klaar als: de repo staat, de eerste module is van jou, en het archief heeft zijn eerste snapshot.

### Week 52 (ma 21 tot do 24 december): data voor RQ1

Met Claude:
- [ ] Bronnen ophalen met een manifest per download (URL, datum, SHA256, versie):
  - de DQC-regels op een vaste commit;
  - de FASB-taxonomieën 2023 tot 2026, inclusief de deprecated-concepts-bestanden;
  - de EBA-validatieregels (workbooks);
  - de EBA DPM, nodig voor de tabelwijzigingen. Die ontbrak in de pilot.
- [ ] Datumtabel: de publicatiedatum van elke DQC-versie en EBA-release, en de releasedatum van elk model
  dat je overweegt. Elke datum met bron.
- [ ] Begin aan de DQC-takenbouwer. Die vergelijkt sub-rules per jaarpaar en classificeert ze:
  - ongewijzigd, alleen het bericht, boekhouding, logica, toegevoegd of verwijderd;
  - nu ook met toekenning van constant-bestanden aan regels.
- [ ] Als het lukt: de SEC Financial Statement Data Sets bijwerken tot het laatste kwartaal. Die zijn
  nodig voor D4.

Jij:
- [ ] Controleer één keer of het archief gedraaid heeft.

Klaar als: alle RQ1-bronnen staan lokaal met een manifest, en `data/` is met één script opnieuw op te
bouwen.

### Week 53 (ma 28 december tot vr 1 januari): rustig aan

- [ ] Vrij, of licht werk. Lees de nieuwe papers uit 2026 (LeDQeR, AuDQ, Rehberger et al.). Bouw de
  referentielijst op als BibTeX, met gecontroleerde DOI's en arXiv-id's.
- [ ] Denk na over beslissing 5 tot en met 8; die heb je nodig voor het protocol.

### Week 1 (ma 4 tot vr 8 januari): benchmark en protocol

Met Claude:
- [ ] Benchmark v1 DQC afmaken. Per taak: de oude regel, de change notice, de expertversie, de datums,
  het type en de oorzaak (wel of niet verklaard door de taxonomiebestanden).
- [ ] Benchmark v1 EBA:
  - formuleparen per release;
  - notatie genormaliseerd (drie naar vier cijfers);
  - tabelwijzigingen gekoppeld aan de DPM, minstens voor een steekproef.
- [ ] Baselines draaien: de radar op naam (met constant-bestanden), de regel ongewijzigd laten, en
  find-and-replace.
- [ ] Scoringcode met tests:
  - exacte logische match na normalisatie;
  - de DQC-testcases via Arelle;
  - precision, recall en reviewlast;
  - bootstrap-intervallen.

Jij:
- [ ] Protocol v1 schrijven in `docs/protocol.md`. Claude kan een eerste opzet maken uit je proposal; de
  keuzes zijn van jou. Het protocol legt vast:
  - de taken en de split, en de methodes (stap 1: a tot c, stap 2: a tot e);
  - de maten, de vijf runs, de parameters en de intervallen;
  - de strata vóór/na modelrelease, en wat telt als "niet toepasbaar";
  - de drempels voor RQ2 en RQ3, nog als concept.
- [ ] Laat de tweede beoordelaar een steekproef van de classificatie controleren, en bereken Cohen's kappa.
- [ ] Vrijdag 8 januari: protocol naar je begeleiders.

Klaar als: het protocol is verstuurd, benchmark v1 en de baselines staan, en de scoring is getest.

### Week 2 (ma 11 tot vr 15 januari): RQ1 met modellen

Met Claude:
- [ ] Modellen op Hábrók:
  - vaste revisies met SHA256;
  - één inferentie-engine met een vaste versie;
  - logging van elke call.

  Lukt vLLM niet binnen een dag, stap dan over op llama.cpp zoals in de pilot.
- [ ] Prompts ontwikkelen op de developmentset. Bewaar ze als tekstbestanden in `prompts/`.

Jij:
- [ ] Is het protocol goedgekeurd? Bevries het dan met tag `protocol-v1`. Pas daarna de definitieve runs.
- [ ] Prompts bevriezen met tag `rq1-prompts-v1`.

Met Claude:
- [ ] Definitieve runs op de testset met het eerste model, vijf runs per opzet: stap 1 (vinden) en stap 2
  (updaten, niveau c tot e).
- [ ] Als het lukt: de tweede modelfamilie starten.

Klaar als: alle definitieve DQC-runs van het eerste model staan gelogd in `results/rq1/`.

### Week 3 (ma 18 tot vr 22 januari): analyse, EBA en D4

Met Claude:
- [ ] Analysescript: tabellen en figuren direct uit de resultatenbestanden. Met intervallen, per type
  wijziging en per stratum vóór/na modelrelease.
- [ ] Als het lukt: EBA, met de baselines en één model op een steekproef.
- [ ] Als het lukt: D4-kandidaten selecteren uit gewijzigde filings. Maak een reviewsheet met een aparte
  kolom voor eventuele modelsuggesties.

Jij:
- [ ] Kijk een steekproef met de hand na van de voorstellen die afwijken van de expertversie: zijn ze
  gelijkwaardig of fout?
- [ ] Als het lukt: het D4-reviewprotocol schrijven en de eerste 30 tot 50 items beoordelen.
- [ ] Lees de resultaten een eerste keer: wat zie je, wat verrast je, wat klopt niet? Zet dat in het
  logboek voordat je gaat schrijven.

Klaar als: alle getallen voor de meeting bestaan als bestand. Draai de analyse opnieuw in een schone sessie;
de uitkomst moet hetzelfde zijn.

### Week 4 (ma 25 tot vr 29 januari): opschrijven en presenteren

Jij:
- [ ] Voortgangsnotitie van 2 à 3 pagina's:
  - gepland tegenover gedaan;
  - de RQ1-resultaten en hun beperkingen;
  - de planning voor februari tot en met juli;
  - de beslissingen die je van je begeleiders nodig hebt.
- [ ] Slides (zie hieronder). Doe een proefpresentatie voor iemand die het onderwerp niet kent.
- [ ] Getallencheck: vink elk getal in de notitie en de slides af tegen het bronbestand.
- [ ] Verstuur de notitie en de slides minstens twee werkdagen voor de meeting.
- [ ] Als het lukt: voor de thesis een hoofdstukindeling en een eerste versie van Data en Methode (RQ1).

Met Claude:
- [ ] `/code-review` op alle code die de resultaten maakt.
- [ ] De README bijwerken: hoe je de RQ1-resultaten reproduceert.

Na de meeting:
- [ ] Feedback verwerken. Zet protocolwijzigingen in de change log, met datum en reden.
- [ ] De RQ1-methode bevriezen met tag `rq1-v1`. Dan kan de prospectieve run starten.

## Slides voor de meeting (voorstel, ongeveer 10)

1. De vraag in één figuur: de workflow uit je proposal.
2. Waar je staat ten opzichte van de planning.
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
| 1 | Naam van repo en pakket | `masterthesis` en `dqrules`, in lijn met `dqstress` uit de pilot. |
| 2 | Python en tooling | Python 3.12, uv, ruff en pytest, zoals in de pilot. |
| 3 | Waar de thesis-LaTeX staat | In de repo (`thesis/`), zodat figuren en tabellen direct uit de scripts komen. Overleaf alleen als je begeleiders daar willen meelezen. |
| 4 | Wie de tweede beoordelaar is | Vragen aan je begeleiders in week 51. |
| 5 | Development- en testset voor RQ1 | Development: DQC 2023→2024 en het oudste EBA-releasepaar. Test: de rest. De nieuwste wijzigingen zitten het minst waarschijnlijk in de trainingsdata. |
| 6 | Welke wijzigingen meetellen voor stap 2 | De hoofdtaak zijn wijzigingen die uit de standaard volgen. Correcties van de experts zelf (zonder change notice) rapporteer je apart, want dat is een andere taak. |
| 7 | Wat telt als correcte update | Primair: exacte logische match na normalisatie. Secundair: slagen op de DQC-testcases. Daarnaast een steekproef van afwijkingen met de hand. |
| 8 | Modellen in januari | Qwen2.5-Coder-7B (vergelijkbaar met de pilot) en gpt-oss-20B als tweede ontwikkelaar. OLMo 2 daarna, voor de controle op de trainingsdata. |
| 9 | Inferentie op Hábrók | vLLM in een Apptainer-container met een vaste versie. Lukt dat niet binnen een dag, dan llama.cpp. |
| 10 | `docs/reference/` als de repo publiek wordt | Daar staan je proposals, met namen van begeleiders en je studentnummer. Haal ze eruit, of vervang ze door een versie zonder persoonsgegevens, voordat je de repo openbaar maakt. |

## Als het krap wordt

Schrap in deze volgorde:

1. de tweede modelfamilie naar februari;
2. bij EBA alleen de baselines;
3. D4 naar februari;
4. de thesisteksten, behalve de indeling.

Nooit schrappen:

- het protocol vóór de definitieve runs;
- de scheiding tussen development en test;
- de baselines;
- de vijf runs per opzet;
- de splitsing vóór/na modelrelease;
- de herleidbaarheid van elk getal.

Dit volgt je proposal: eerst optionele replicatie en extra modellen schrappen, de held-out evaluatie blijft.

## Als de meeting eerder is

Valt de meeting rond half januari, laat dan protocol v1, benchmark v1, de baselines en de eerste
modelresultaten op DQC zien. Presenteer EBA, het tweede model en D4 als "gestart", met een datum waarop
ze af zijn.

## Ritme

- Elke werkdag: kleine commits. Neem aan het eind twee minuten voor het logboek (zeg "logboek" tegen
  Claude) en voor de vinkjes hier.
- Elke vrijdag:
  - dit plan bijwerken;
  - checken of het archief gedraaid heeft;
  - een update van vijf regels naar je externe begeleider (en naar je interne, als jullie dat afspreken).
- Na elke taak: `/controle` (Claude doet dit zelf; jij kunt het ook aanroepen). Daarna lees jij de diff.
- Vóór elke tag: ook `/code-review`, en de README bijgewerkt.
