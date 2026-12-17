# Plan: de thesis vanaf nul, op volle schaal

Concept, 17 december 2026, ter goedkeuring. Na je akkoord verwerk ik dit in het stappenplan.

## Wat "vanaf nul" betekent

- De nieuwe repo begint leeg. Er komt niets uit de pilot-repo's in: geen code, geen data en geen
  resultaten. De pilots blijven in hun eigen repo's en de thesis noemt ze als vooronderzoek.
- Wat we meenemen is kennis: wat werkte, wat niet, en welke ontwerpkeuzes daaruit volgen. Die kennis komt
  in één document, `docs/lessons.md`, en in het protocol. De kern staat hieronder.
- De basisset (CLAUDE.md, regels en checks) staat nu tijdelijk op een zijbranch van de pilot-repo, alleen
  omdat de nieuwe repo nog niet bestaat. Bij de eerste commit in de nieuwe repo haal ik hem daar weg.

## Waarom de pilots niet volledig zijn

Klopt: de pilots testten of de opzet haalbaar was, op kleine stukken. De thesis doet alles op volle schaal.

| Onderdeel | Pilot | Thesis |
|---|---|---|
| RQ1, regels updaten | 16 makkelijke gevallen, 1 model, 1 run | alle 62 logische wijzigingen en 56 nieuwe sub-rules van de DQC, alle EBA-formulewijzigingen, minstens twee modelfamilies, vijf runs |
| RQ1, regels vinden | zoeken op naam, zonder constant-bestanden | alle regels van elk jaarpaar, met constant-bestanden, naast AI-methodes |
| RQ2, nieuwe regels | 7B- en 8B-modellen op CPU, regels in Python op een feitentabel | modellen tot 32B op GPU's, regels die Arelle op het volledige rapport uitvoert, vijf selectiemethodes, alertbudgetten van 0,5, 1 en 2 |
| RQ3, over tijd | 22 rapporten, 20 gecorrigeerde getallen | ongeveer 2.000 rapporten in volgorde van indiening, 300 beoordeelde wijzigingen (100 dubbel), 200 alerts, een prospectieve run |
| Rekenkracht | 4 CPU-kernen, 4-bit-modellen | Hábrók |

## Wat we meenemen

Elke les met het gevolg voor de thesis. De volledige lijst, met bronnen, komt in `docs/lessons.md`.

1. Modellen kennen oude regels: herschreven DQC-regels haalden ongeveer 41% van de alerts bij regels van
   vóór de modelrelease, en 3% en 13% bij latere. Gevolg: splitsen naar publicatiedatum, met genoeg taken
   ná de release.
2. Dezelfde regel opnieuw laten schrijven gaf 0% tot 100%. Gevolg: vijf runs per opzet en elke call
   loggen.
3. AI-regelsets die iets extra vingen, gaven 450 tot 1.000 alerts per correct rapport; de DQC-regels gaven
   er ongeveer 1,8. Gevolg: alles meten binnen een vast alertbudget.
4. Find-and-replace loste 10 van de 16 makkelijke updates op. Gevolg: elke AI-methode naast een baseline
   zonder AI; het informatieve deel zijn de moeilijke wijzigingen.
5. De opschoning van 2025 (`$rule_id`, `rule-focus`, `effectiveDate`) blies de telling van wijzigingen op.
   Gevolg: administratieve wijzigingen apart classificeren.
6. Lijsten van namen staan vaak in constant-bestanden. Gevolg: die toekennen aan de regels die ze
   gebruiken.
7. Voor tabelwijzigingen bij de EBA is de DPM nodig, met de betekenis van rijen en kolommen. Gevolg: de DPM
   hoort bij de data.
8. Bijna de helft van de DQC-alerts op oude rapporten kwam van regels die toen nog niet bestonden.
   Gevolg: historische stresstest en replay met de toen geldende regels strikt scheiden. Oudere
   DQC-releases (v1 tot v31) vroeg testen met de huidige Arelle.
9. Gecorrigeerde getallen zijn meestal boekhoudkundige herzieningen: van 20 waren er 2 echte
   rapportagefouten. Gevolg: D4 met de hand beoordelen en gericht zoeken naar rapportagefouten.
10. Door AI voorgevulde labels droegen vrijwel geen bewijs. Gevolg: alleen menselijke labels tellen.
11. In de pilot hadden 8 bedrijven rapporten in zowel de ontwikkel- als de testset. Gevolg: splitsen op
    bedrijf (CIK).
12. Een output-limiet kapte code af en de container herstartte midden in een run. Gevolg: finish reason
    loggen, afgekapt telt als fout, en elke stap moet kunnen hervatten.
13. Regels in Python op een feitentabel misten informatie die in de taxonomie staat. Gevolg: regels laten
    draaien in Arelle op het volledige rapport.
14. Een replay van 2.000 rapporten kost met Arelle ongeveer 70 uur rekentijd. Gevolg: dat draait op Hábrók.

## Volledige datasets

"Volledig" betekent: alles wat het protocol nodig heeft, plus de complete bronnen waaruit we steekproeven
trekken. Niet heel EDGAR.

| Bron | Wat precies | Voor |
|---|---|---|
| DQC-regels | alle releases (v1 tot en met de nieuwste) met regelcode, constant-bestanden, documentatie en officiële testcases | RQ1 tot RQ3 |
| FASB US GAAP-taxonomie | de jaren 2023 tot en met 2026, met de deprecated-concepts-bestanden; 2027 zodra die verschijnt | RQ1, Arelle |
| EBA-validatieregels | de workbooks van alle releases, met het label per wijziging | RQ1 |
| EBA DPM | de data dictionary bij dezelfde releases | RQ1 |
| SEC Financial Statement Data Sets | elk kwartaal van 2023 tot het laatst gepubliceerde | RQ2, RQ3, D4 |
| SEC-rapporten (XBRL) | de rapporten die het protocol kiest: ontwikkel- en testbedrijven voor RQ2, ongeveer 2.000 voor de replay, en alle paren van origineel en correctie van 2023 tot nu (tot medio 2025 waren dat er 1.294) | RQ2, RQ3, D4 |
| EDGAR-index | dagelijkse lijsten van nieuwe rapporten en correcties | prospectieve run |
| Modellen | Qwen2.5-Coder 7B en 32B, Qwen3 8B en 32B, gpt-oss-20B, OLMo 2 7B en 32B, op vaste revisies | RQ1, RQ2 |
| Arelle | een vaste versie met de XULE-plugin | uitvoeren van regels |

De modellen zijn het grootst. Reken met het aantal parameters maal 2 bytes (bf16): een 32B-model is
ongeveer 64 GB, een 7B- of 8B-model ongeveer 16 GB. gpt-oss-20B wordt kleiner verspreid. Samen ongeveer
250 GB. De SEC-data meten we bij de download.

ESEF (D3) is in je proposal een optionele uitbreiding. Die bron (filings.xbrl.org) is vanuit deze omgeving
niet bereikbaar. Voorstel: in februari beslissen.

## Hoe we elke bron binnenhalen

Voor elke bron, één voor één:

1. Een downloadmodule met vaste versies, hooguit twee verzoeken per seconde bij de SEC, opnieuw proberen
   bij tijdelijke fouten, en hervatten na een onderbreking.
2. Een manifest per bestand: URL, datum, versie, grootte en SHA256.
3. Controle op volledigheid tegen de cijfers van de uitgever zelf: aantallen regels per release, rapporten
   per kwartaal, testcases per regel.
4. Controle op bruikbaarheid: elk XBRL-rapport laadt in Arelle. Wat niet laadt, wordt gelogd en nooit
   stil weggelaten.
5. Een korte datakaart per bron in `docs/data/`: herkomst, versie, licentie of voorwaarden, dekking en
   bekende problemen.
6. Tests op kleine stukken, en `/controle` aan het eind.

Daarna twee proeven op het geheel. Een willekeurige 1% opnieuw downloaden moet dezelfde hashes geven. En
`data/` moet op een schone machine met één commando opnieuw op te bouwen zijn.

## Waar de data staat

- In git: code, manifests, datakaarten en kleine afgeleide tabellen.
- Op Hábrók: de ruwe downloads en de modellen.
- In deze cloudsessie: alleen tests op kleine stukken. De container is tijdelijk en heeft te weinig
  ruimte. FASB, EBA, Hugging Face en Arelle zijn hier bereikbaar; de SEC vraagt een User-Agent met
  contactgegevens.

## Wat ik regel en wat jij doet

Ik regel:
- `docs/lessons.md`, een datamanagementplan en het geraamte van het protocol;
- de download- en controlecode per bron, getest op kleine stukken;
- de manifests, de datakaarten en een jobscript voor Hábrók.

Jij doet:
- de nieuwe, lege private repo aanmaken (voorstel: `masterthesis_rule_maintenance`);
- je Hábrók-toegang en opslag regelen, en navragen of downloads op een rekennode mogen;
- de User-Agent voor de SEC instellen met jouw naam en e-mail, als omgevingsvariabele en nooit in de repo;
- de grote downloads op Hábrók starten met één commando per bron. Wil je dat ik dat zelf doe, dan kan
  dat op een computer die je via Remote Control koppelt. Hábrók zelf kan ik vanuit hier niet bereiken.

## Volgorde tot de review in januari

| Week | Wat |
|---|---|
| 51 (do 17 en vr 18 december) | repo; `docs/lessons.md`; datamanagementplan; geraamte van het protocol; downloadmodules voor FASB en EBA |
| 52 (ma 21 tot do 24 december) | modules voor DQC, SEC en de modellen; proefruns; vóór de kerst de volledige downloads starten op Hábrók |
| 53 (kerst) | de downloads lopen zonder jou; jij kijkt één keer of ze klaar zijn |
| 1 (vanaf 4 januari) | controle van alle data, datakaarten, rule register v0, benchmark v1 voor DQC en EBA; protocol naar je begeleiders |
| 2 tot en met 4 | zoals in het stappenplan: RQ1-runs, analyse, notitie en meeting |

De data voor RQ2 en RQ3 is niet nodig voor januari. Haal je die nu al binnen, dan kost dat vooral
programmeerwerk in week 52; de downloads lopen in de kerst. Daarna ligt alle data klaar voordat je aan de
methodes begint.

## Beslissingen

| # | Beslissing | Voorstel |
|---|---|---|
| 1 | Jaren voor de RQ1-benchmark | 2023 tot en met 2026, zoals in je proposal. Oudere DQC-releases halen we toch binnen voor de replay; eerdere jaren kunnen later de benchmark vergroten. |
| 2 | EBA-releases | alle releases met validatieregels, inclusief de nieuwste |
| 3 | SEC-periode | van 2023 tot het laatste gepubliceerde kwartaal |
| 4 | Modellen | eerst de twee voor januari (Qwen2.5-Coder-7B en gpt-oss-20B), de rest in januari |
| 5 | ESEF (D3) | in februari beslissen |
| 6 | Opslag | een map op Hábrók die bewaard blijft; navragen welke en hoeveel ruimte er is |
