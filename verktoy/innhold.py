"""Innholdet i nettstedet: tekst per kapittel, figurer og kvalitetssikringspunkter.

Teksten kommer fra manusene «Metadata i SSB – inngang og kapittelplan» og
«Metadata i SSB – kapittelmanus 1–7». {{FIG:kode}} settes inn som figur.
<span class="ks"> markerer det som må kvalitetssikres.
"""

KAPITLER = [
# ------------------------------------------------------------------ 0
dict(nr="0", fil="kapittel-0.md", tittel="Dette er metadata", lag="Inngang",
     sporsmal="Hvorfor er et tall alene verdiløst?",
     figurer=["K5", "M0"],
     tekst=r"""
### Et tall alene

\[tall\] sysselsatte.

Det er alt. Et tall i en celle i en tabell, kanskje sitert i en avis eller limt inn i et svar fra en chatbot. Det ser presist ut. Men det sier nesten ingenting.

Hvem er talt med? Bor de i kommunen, eller jobber de der? Gjelder tallet i dag, i fjor eller en bestemt uke i november? Er en person med to deltidsjobber talt én gang eller to? Hvor kommer opplysningene fra, og hvor sikre er de? Kan tallet sammenlignes med det vi publiserte for ti år siden, eller har noe endret seg underveis?

Svarene finnes. De står bare ikke i cellen.

### Det som gjør tallet brukbart

Alt som skal til for å svare på disse spørsmålene, kaller vi metadata. Den vanlige definisjonen er «data om data». Den er riktig, men den sier for lite. En mer nyttig definisjon er denne:

**Metadata er det vi trenger for å finne, forstå, bruke og stole på data.**

Uten metadata er et tall bare et tall. Med metadata blir det en påstand om virkeligheten som noen kan kontrollere, sammenligne og bygge videre på.

### Tre slags beskrivelse

I SSB skiller vi mellom tre slags metadata. De svarer på hvert sitt spørsmål om tallet vårt:

| Metadata om | Svarer på | Eksempel |
| --- | --- | --- |
| dataene | Hva betyr tallet og kodene? | hva «sysselsatt» betyr, hvilken kommuneinndeling som gjelder |
| statistikken | Hvilken statistikk er dette, og når kommer den? | eier, publiseringsplan, tekst om statistikken |
| produksjonen | Hvordan er tallet laget, og hvor sikkert er det? | kilder, metode, kvalitetsindikatorer |

En som skal tolke ett eneste tall, trenger som regel litt av alle tre.

{{FIG:K5}}

### Hvorfor dette er vanskeligere enn det høres ut

Metadata blir ikke laget én gang, av én person, i ett system. Definisjonen skrives av én seksjon, klassifikasjonen forvaltes av en annen, datasettet dokumenteres av teamet som lager statistikken, og teksten på ssb.no skrives ved publisering. Alt dette må henge sammen, ellers faller tallet fra hverandre på veien til brukeren.

Det er ikke et nytt problem. Allerede i 2005 skrev SSB et notat om metadatabegreper fordi folk snakket forbi hverandre. Det nye er hvem som leser. Tallene våre hentes i økende grad av maskiner, og en maskin leser ikke fotnoter med mindre noen har lagt dem der den kan finne dem.

### Reisen videre

Dette materialet følger tallet på en reise. Vi går ned fra virkeligheten, gjennom faget og organisasjonen, til systemene i bunnen, og så opp igjen til virkeligheten på den andre siden. Venstre side handler om å beskrive. Høyre side handler om å forstå.

{{FIG:M0}}

1. **[For å beskrive virkeligheten](kapittel-1.md).** Hva statistikken faktisk beskriver: enheter, egenskaper og populasjoner.
2. **[I statistikkproduksjon](kapittel-2.md).** Fagets felles grammatikk: variabler, klassifikasjoner og standarder som gjør tall sammenlignbare.
3. **[I Statistisk sentralbyrå](kapittel-3.md).** Hvem som eier og har ansvar for beskrivelsene, og når de lages.
4. **[I våre systemer](kapittel-4.md).** Hvor metadataene ligger i dag, og hvor vi er på vei.
5. **[Når SSB formidler](kapittel-5.md).** Hva vi lover dem som bruker tallene.
6. **[I en KI-støttet verden](kapittel-6.md).** Hva som skjer når det er maskiner som leser tallene våre.
7. **[For å forstå virkeligheten](kapittel-7.md).** Hva som skal til for å tolke tallet riktig, og stole på det.

Reisen slutter ikke der. Når noen forstår et tall, oppstår nye spørsmål, og nye spørsmål krever nye beskrivelser. Derfor er det en sløyfe, ikke en linje.

### Slik leser du

Les kapitlene i rekkefølge. Hvert kapittel har et kort essay og noen figurer, og hvert av dem tar opp igjen tallet fra starten. Når du kommer til kapittel 7, skal du kunne svare på alle spørsmålene vi stilte i begynnelsen.
""",
     sammenheng=None,
     ks=["Er definisjonen «det vi trenger for å finne, forstå, bruke og stole på data» god nok, eller bør den forankres i en kilde (metadatastrategien, FAIR)?",
         "Er de tre slagene metadata (om dataene, om statistikken, om produksjonen) riktig beskrevet?",
         "Er U-kartet med sju kapitler en god inngang for nyansatte?",
         "Stemmer koblingen mellom de tre slagene og GSIM-gruppene i K5?"]),
# ------------------------------------------------------------------ 1
dict(nr="1", fil="kapittel-1.md", tittel="For å beskrive virkeligheten", lag="Innhold",
     sporsmal="Hva er det statistikken beskriver?",
     figurer=["K1", "M1"],
     tekst=r"""
**Ingress.** Hva er det egentlig statistikken beskriver? Ikke virkeligheten selv, men en ordnet og avgrenset beskrivelse av den. Metadata er det som forteller hvordan den beskrivelsen er laget.

**Tallet.** Hvem er én sysselsatt? Og hvilken kommune er «kommunen»: der personen bor, eller der personen jobber?

Virkeligheten kommer ikke ferdig sortert. Det finnes mennesker som jobber deltid, har to arbeidsgivere, er sykmeldte, pendler over kommunegrenser eller nettopp har flyttet. Skal vi telle sysselsatte, må vi bestemme hva vi teller, hvem som er med, og når vi teller.

Statistikken gjør tre grep. Den peker ut **enheter**, for eksempel personer, virksomheter eller husholdninger. Den avgrenser en **populasjon**, alle enhetene vi vil si noe om, på et bestemt sted og tidspunkt. Og den velger noen **egenskaper** ved enhetene som skal måles: alder, bosted, om personen har arbeid.

{{FIG:K1}}

Hvert av grepene er et valg. Et annet valg gir et annet tall. Derfor kan to riktige tall om «sysselsatte i kommunen» være forskjellige: det ene teller etter bosted, det andre etter arbeidssted. Begge er sanne. De beskriver bare ikke det samme.

{{FIG:M1}}

Metadata er tegnforklaringen på kartet. Uten den kan du ikke vite om den blå linjen er en elv eller en vei.
""",
     sammenheng="""Kapittelet etablerer de tre lagene som går igjen i hele materialet: virkeligheten, dataene om den, og tallene vi publiserer. Skillet mellom målpopulasjon og undersøkelsespopulasjon, og mellom ulike enhetsroller, kommer tilbake i kapittel 2 som fagbegreper og i kapittel 7 som tolkningsfeller. Poenget om at beskrivelsen er et valg, er grunnlaget for at metadata ikke er pynt, men en del av selve påstanden et tall gjør.""",
     ks=["Er eksempelet med bosted og arbeidssted riktig og lett å forstå?",
         "Har Vardef egne navn på variablene «sysselsatt etter bostedskommune» og «… etter arbeidsstedskommune»?",
         "Er målpopulasjonen «personer 15–74 år bosatt i Norge» riktig for sysselsettingsstatistikken (K1)?"]),
# ------------------------------------------------------------------ 2
dict(nr="2", fil="kapittel-2.md", tittel="I statistikkproduksjon", lag="Verden (faget)",
     sporsmal="Hvordan gjør statistikkbyråer dette ordnet?",
     figurer=["K2", "K3", "K4", "M2a", "M2b", "M2c"],
     tekst=r"""
**Ingress.** Hvordan klarer statistikkbyråer over hele verden å beskrive virkeligheten på måter som kan sammenlignes? Svaret er et felles fagspråk som er bygd opp over flere tiår, og som ingen enkelt organisasjon eier.

**Tallet.** «Sysselsatt» er en variabel. «Kommune» og «næring» er klassifikasjoner med versjoner. «Personer 15–74 år bosatt i Norge» er en populasjon. Hvert av disse begrepene har en presis betydning i faget. <span class="ks">KS: aldersavgrensningen</span>

Statistikkproduksjon er håndverk, og som alle håndverk har det sitt eget språk. Når en statistiker sier *variabel*, *klassifikasjon* eller *populasjon*, betyr det noe ganske bestemt. Noen av skillene virker små, men det er der feilene oppstår.

**Variabelen har tre lag.** «Alder» er et begrep. «Alder i hele år» og «alder i femårsgrupper» er to måter å uttrykke det på. Kolonnen «alder» i et bestemt datasett er en tredje ting. I SSB kaller vi lagene *variabel*, *presisert variabel* og *variabelforekomst*.

{{FIG:K2}}

**Klassifikasjoner har versjoner.** En klassifikasjon, som næringsstandarden eller kommuneinndelingen, deler virkeligheten i kategorier som ikke overlapper og som til sammen dekker alt. Men klassifikasjoner endres. Kommuner slås sammen, næringer deles. Derfor bruker vi alltid en bestemt versjon, og vi trenger tabeller som viser hvordan versjonene henger sammen.

{{FIG:K3}}

**Populasjonen er et valg.** Den gruppen vi vil si noe om, og den gruppen vi faktisk har data om, er sjelden helt den samme. Avviket kalles dekningsfeil.

{{FIG:K4}}

**Kvalitet har flere dimensjoner.** Et tall kan være presist, men komme for sent. Det kan være aktuelt, men ikke sammenlignbart med fjoråret. Kvalitet er ikke én egenskap, men flere, og metadata er det som gjør dem synlige.

### Et felles internasjonalt språk

Disse begrepene er ikke SSBs egne. De er resultat av et langvarig internasjonalt samarbeid mellom statistikkbyråer, koordinert gjennom FNs økonomiske kommisjon for Europa (UNECE) og nettverket som i dag heter ModernStats. De viktigste referansemodellene er:

| Modell | Hva den beskriver | Status |
| --- | --- | --- |
| GSBPM | Prosessen: faser og delprosesser fra behov til evaluering | Versjon 5.1, januar 2019 |
| GSIM | Informasjonen: objektene som går inn og ut av prosessen | Versjon 1.2 <span class="ks">KS: nyere versjon?</span> |
| GAMSO | Hele virksomheten, også det som ikke er produksjon | Versjon 1.2 |
| CSDA | Dataarkitekturen: hvilke informasjonskapabiliteter et byrå trenger | <span class="ks">KS: versjon</span> |
| SDMX | Utveksling av aggregerte data og metadata mellom organisasjoner | <span class="ks">KS: versjon</span> |
| DDI | Dokumentasjon av mikrodata og undersøkelser | <span class="ks">KS: versjon, DDI-CDI</span> |

{{FIG:M2a}}

GSBPM og GSIM er laget for å brukes sammen. GSBPM sier *hva vi gjør*, GSIM sier *hva vi gjør det med*. Hver delprosess i GSBPM tar inn og leverer GSIM-objekter: variabler, klassifikasjoner, datasett, regler.

{{FIG:M2c}}

Det viktigste med modellene er ikke detaljene, men at de finnes. Når SSB, Statistics Canada og Eurostat bruker de samme begrepene, kan vi dele metoder, verktøy og data uten å oversette alt på nytt. Og når et tall fra Norge sammenlignes med et tall fra Sverige, er det fordi noen har sørget for at «sysselsatt» betyr omtrent det samme begge steder.

{{FIG:M2b}}
""",
     sammenheng="""Kapittelet er materialets faglige fundament, og det eneste som er uavhengig av SSB. Det speiles av kapittel 6: der dette kapittelet handler om hvordan statistikkprodusenter forstår hverandre, handler kapittel 6 om hvordan maskiner skal forstå statistikken. Begge er spørsmål om felles språk. GSIM-objektene som introduseres her (Conceptual, Represented og Instance Variable, Statistical Classification, Population, Unit Type), får sine norske navn og systemhjem i kapittel 3 og 4. Kvalitetsdimensjonene kommer tilbake i kapittel 7 som tillit.""",
     ks=["Er aldersavgrensningen 15–74 år riktig for sysselsettingsstatistikken?",
         "Hvilke versjoner av GSIM, CSDA, SDMX og DDI gjelder i dag?",
         "Er de norske GSBPM-fasenavnene (Spesifisere behov, Utforme, Bygge, Samle inn, Bearbeide, Analysere, Formidle, Evaluere) SSBs offisielle?",
         "Er SN-versjonsrekken (SN94, SN2002, SN2007, SN2025) og navnet SN2025 riktig (K3)?",
         "Tilsvarer GSIMs Represented Variable det SSB kaller presisert variabel (K2)?",
         "Stemmer plasseringen av CSPA, SDMX og DDI langs GSBPM-løpet (M2b)?",
         "Stemmer fordelingen av metadata som skapes og brukes per fase (M2c)?"]),
# ------------------------------------------------------------------ 3
dict(nr="3", fil="kapittel-3.md", tittel="I Statistisk sentralbyrå", lag="Organisasjon (innover)",
     sporsmal="Hvem eier og har ansvar for metadataene?",
     figurer=["M3a", "M3b", "M3c"],
     tekst=r"""
**Ingress.** Hvem i SSB eier beskrivelsene, hvem har ansvar for at de er riktige, og når blir de laget? Felles metadata er først og fremst et spørsmål om ansvar og samarbeid. Teknologien kommer etterpå.

**Tallet.** Hvem eier definisjonen av «sysselsatt»? Hvem forvalter kommuneinndelingen? Hvem svarer hvis noen spør hvorfor tallet endret seg? <span class="ks">KS: konkrete seksjoner</span>

SSB lager offisiell statistikk etter statistikkloven. <span class="ks">KS: lovhenvisning og formulering</span> Hver statistikk har en ansvarlig seksjon, og det ansvaret omfatter også beskrivelsen av statistikken. Men mye av det som beskriver én statistikk, deles med mange andre. Definisjonen av «sysselsatt», næringsstandarden og kommuneinndelingen brukes på tvers av fagområder. Derfor må noen eie dem på vegne av alle.

Det gir to slags ansvar. **Statistikkansvaret** ligger hos seksjonen som lager statistikken: datasettene, teksten om statistikken og publiseringen. **Felles metadata** (definisjoner, klassifikasjoner, kodelister) har egne eiere, og endringer i dem påvirker mange statistikker samtidig. Tre aktører går igjen: Standardutvalget, statistikkseksjonene og team metadata. <span class="ks">KS: hvordan eierskap til variabeldefinisjoner og klassifikasjoner er organisert i dag</span>

{{FIG:M3a}}

Det tredje poenget er tid. Metadata skal lages *mens* statistikken lages, ikke etterpå. En definisjon som skrives etter at tallene er publisert, er en rekonstruksjon. En definisjon som skrives før, styrer arbeidet.

{{FIG:M3b}}

### Et gammelt problem

SSB har jobbet med felles metadata lenge. Metadatastrategien fra 2005 og begrepsnotatet som fulgte, beskrev et byrå der folk brukte de samme ordene om ulike ting, og der metadata ble lagt inn ulikt i Statistikkbanken, Stabas og Vardok. Systemene har skiftet navn siden. Utfordringen har ikke det.

### Begreper vi ikke er enige om ennå

Noen termer er fortsatt i bevegelse, og det skal kapittelet si ærlig. Et eksempel er forholdet mellom **statistikkprodukt** og **dataprodukt**. Notatet *Datatilstander SSB* (2024) bruker dem som to ulike kategorier: dataprodukter er store, delte datakilder som FREG, BOF, a-ordningen, FD-Trygd og NUDB, mens statistikkprodukter er statistikkene. I IT-arkitekturen brukes «dataprodukt» også i en bredere betydning, om enhver dataleveranse med eier og kontrakt. Om statistikkprodukt da blir en underkategori av dataprodukt, eller om de er to akser som krysser hverandre, er ikke avklart. <span class="ks">KS: avklares med Standardutvalget</span>

{{FIG:M3c}}
""",
     sammenheng="""Kapittel 3 er SSB innover; kapittel 5 er SSB utover. Her etableres SSBs egne navn på GSIM-begrepene fra kapittel 2, og de rollene som kapittel 4 forutsetter når det viser systemene. Ansvaret for felles metadata er nøkkelen til å forstå hvorfor TO BE i kapittel 4 er mer enn et systembytte. Kapittelet bør kvalitetssikres av eierne av metadatapolitikken før publisering.""",
     ks=["Hvem eier variabeldefinisjonene i Vardef: statistikkseksjonene, team metadata eller andre?",
         "Hvem forvalter innholdet i Klass (klassifikasjoner og kodelister)?",
         "Hvem registrerer statistikker i Statreg, og hvem skriver Om statistikken?",
         "Hvem har ansvar for kilde- og utvalgsdokumentasjon (Kudoc)?",
         "Er «team metadata» riktig navn på teamet?",
         "Hva er riktig lovhenvisning og formulering om statistikkloven?",
         "Hvordan bør SSB definere forholdet mellom statistikkprodukt og dataprodukt?"]),
# ------------------------------------------------------------------ 4
dict(nr="4", fil="kapittel-4.md", tittel="I våre systemer", lag="Systemer",
     sporsmal="Hvor ligger dette, og hva gjør jeg?",
     figurer=["S1", "S2", "M4a", "M4b"],
     tekst=r"""
**Ingress.** Hvor ligger beskrivelsene i dag, hva gjør du som statistiker, og hvor er vi på vei? Systemene er bunnen av U-en. De er der begrepene får et fysisk hjem, og der endringen skjer.

**Tallet.** Datasettet med sysselsatte dokumenteres i Datadoc. Variabelen peker på en definisjon i Vardef. Koden for kommune og næring hentes fra Klass. Tallet publiseres i Statistikkbanken.

{{FIG:S1}}

### Systemene

De felles metadatasystemene deler seg i to. **Datasettmetadata** beskriver dataene: Datadoc for datasett og variabelforekomster, Vardef for variabeldefinisjoner og Klass for klassifikasjoner og kodelister. De peker på hverandre. Datadoc henter blant annet kodeverk fra Klass. **Produktmetadata** beskriver statistikken: Statreg, Om statistikken (Enonic), Kudoc og et kvalitetssystem under arbeid. Dataportal samler definisjoner fra Vardef og kodeverk fra Klass og gjør dem søkbare. <span class="ks">KS: om presisert variabel dokumenteres i Vardef eller Datadoc</span>

{{FIG:S2}}

Formidlingssystemene, altså Statistikkbanken, ssb.no med API-er og Microdata, er også systemer og hører hjemme her. Hva de skal love brukerne, er tema i kapittel 5.

### Dataene går gjennom tilstander

På Dapla beveger data seg gjennom faste tilstander, og hver tilstand har sine krav til metadata. SSBs standardutvalg har beskrevet dem i notatet *Datatilstander SSB* (2. utgave, oktober 2024).

| Tilstand | Hva det er | Metadata som kreves |
| --- | --- | --- |
| Kildedata | Data slik de kom fra dataeier | Datasettnivå: dataeier, område, tid |
| Inndata | Standardisert, minimert og pseudonymisert | Som kildedata, pluss SSBs bearbeiding. Kodeverk fra Klass der det er mulig |
| Klargjorte data | Variabler beregnet og nøyaktighet forbedret | Variabeldefinisjoner og dokumentasjon av tiltak |
| Statistikk | Aggregerte eller estimerte tall | Definisjoner, beregningsmetode, kode |
| Utdata | Klar for publisering, konfidensialitet ivaretatt | Som statistikk, pluss koden bak produktet. Alle versjoner tas vare på |

Inndata er valgfri; de andre er obligatoriske for statistikker som samler inn egne data. <span class="ks">KS: formuleringene mot notatet</span>

{{FIG:M4a}}

### Hva du gjør

*Kommer: en kort, konkret sjekkliste per datatilstand – hvilket verktøy, hvilke felt, hvem som godkjenner. Skrives sammen med Dapla-teamet, med Dapla-manualens kapitler om Datadoc, Vardef og standarder som kilde.*

### Fra AS IS til TO BE

Dagens bilde er et sett systemer som delvis henger sammen. SSBs veikart peker ut retningen: en datakatalog først, klassifikasjonene og produktmetadataene over på Dapla, og felles metadata som mål etter 2027. Figuren under er et forslag til hvordan tiltakene på veikartet kan leses som et målbilde for metadata.

{{FIG:M4b}}
""",
     sammenheng="""Systemene er vendepunktet i U-en, og kapittelet skal være kort og konkret. Poenget for den erfarne leseren er todelt. For det første: hvert begrep fra kapittel 2 og hver ansvarsrolle fra kapittel 3 har et systemhjem, og S2 viser hvor. For det andre: verktøyene byttes ut, begrepene består. Vardok og Stabas er erstattet, men variabelen og klassifikasjonen er de samme. Datatilstandene er SSBs egen konkretisering av GSBPM-fasene.""",
     ks=["Dokumenteres presisert variabel i Vardef, i Datadoc eller begge steder?",
         "Hvor dokumenteres populasjon og enhetstype i dag?",
         "Stemmer formuleringene om datatilstandene med notatet (M4a)?",
         "Hører Kudoc og kvalitetssystemet hjemme under produktmetadata (S1)?",
         "Hvordan henger Git (produsere) og GitHub (finne og koble), og Enonic og «Om stat», sammen (S1)?",
         "Er veikartet vedtatt eller et utkast, og stemmer plasseringen i tid (M4b)?",
         "Hvem bør skrive sjekklisten «Hva du gjør»?"]),
# ------------------------------------------------------------------ 5
dict(nr="5", fil="kapittel-5.md", tittel="Når SSB formidler", lag="Organisasjon (utover)",
     sporsmal="Hva lover vi dem som bruker tallene?",
     figurer=["S3", "M5a", "M5b", "M5c"],
     tekst=r"""
**Ingress.** Hva lover SSB dem som bruker tallene? Hver tabell, hver fotnote og hvert API-svar er et løfte om at tallet kan forstås, kontrolleres og sammenlignes. Kapittelet beskriver løftene vi gir i dag, og en visjon for hvordan de kan holdes bedre.

**Tallet.** Tallet står i Statistikkbanken. Brukeren ser en verdi, en tabelltittel, noen fotnoter og en lenke til Om statistikken. Det meste av beskrivelsen fra kapittel 4 er usynlig for henne.

En bruker trenger ikke vite hva Datadoc er. Men hun trenger svar på de samme spørsmålene vi stilte i inngangen: hva tallet betyr, hvem som er med, hvordan det er laget og om det kan sammenlignes over tid. Formidling er å gjøre disse svarene tilgjengelige der hun er, i den formen hun trenger.

{{FIG:M5a}}

I dag ligger svarene spredt. Tabellen er ett sted, teksten om statistikken et annet, definisjonene et tredje og kodene et fjerde. En erfaren bruker finner fram. En ny bruker gir opp, eller gjetter.

{{FIG:S3}}

### Fem løfter

1. **Sporbart.** Fra ethvert publisert tall skal det være en vei tilbake til definisjonen, populasjonen og kodeverket.
2. **Forklart.** Det som er viktig for tolkningen, står ved tallet, ikke tre klikk unna.
3. **Versjonert.** Når et tall revideres eller en klassifikasjon endres, skal brukeren kunne se det.
4. **Sammenlignbart.** Brudd i tidsserier skal være synlige, ikke noe brukeren må oppdage selv.
5. **Åpent for maskiner.** Det mennesker kan lese, skal maskiner også kunne lese, gjennom åpne API-er og standardformater.

<span class="ks">KS: om løftene samsvarer med SSBs formidlingsstrategi og -politikk</span>

### Visjon: skriv én gang, vis overalt

I dag skrives mye av det samme flere ganger: i Datadoc, i Om statistikken, i fotnoter og i tabelltekster. Visjonen er at beskrivelsen skrives én gang, der dataene lages, og følger tallet ut til alle kanaler: Statistikkbanken, ssb.no, API-ene, Microdata og KI-tjenester. Da blir formidling et spørsmål om å *vise* metadata godt, ikke om å *skrive dem på nytt*.

{{FIG:M5b}}

{{FIG:M5c}}
""",
     sammenheng="""Kapittel 5 speiler kapittel 3: der kapittel 3 handlet om ansvar innover, handler dette om løfter utover. Systemene (Statistikkbanken, ssb.no, Microdata, Dataportal) er beskrevet i kapittel 4; her er spørsmålet hva de skal oppnå for brukeren. Løfte 5 er broen til kapittel 6. Visjonen «skriv én gang, vis overalt» er den formidlingsmessige konsekvensen av datatilstandene: beskrivelsen som kreves for klargjorte data og statistikk, er den samme brukeren trenger.""",
     ks=["Samsvarer de fem løftene med SSBs formidlingsstrategi?",
         "Lenker Statistikkbanken i dag til definisjonen i Vardef og kodeverket i Klass (M5a)?",
         "Er visjonen «skriv én gang, vis overalt» realistisk, og hvem bør eie den (M5b)?",
         "Hvor mye beskrivelse bør stå ved tallet, og hva kan ligge ett klikk unna (M5c)?"]),
# ------------------------------------------------------------------ 6
dict(nr="6", fil="kapittel-6.md", tittel="I en KI-støttet verden", lag="Verden (samfunnet)",
     sporsmal="Hva skjer når maskiner leser tallene?",
     figurer=["M6a", "M6b", "M6c"],
     tekst=r"""
**Ingress.** Hva skjer når det ikke lenger er mennesker, men maskiner, som leser tallene våre først? Dette er materialets mest åpne kapittel. Det gir ikke svar, men beskriver hva som skjer, tegner noen scenarioer og ber leseren tenke selv.

**Tallet.** Noen spør en KI-assistent hvor mange som jobber i kommunen. Assistenten finner et tall og svarer kort og trygt. Hvilket tall? Bosted eller arbeidssted? Hvilket år? Fotnotene ble ikke med.

{{FIG:M6a}}

### Hva som skjer nå

De store KI-selskapene bygger infrastruktur for at språkmodeller skal hente data fra kilder i stedet for å gjette ut fra treningsdata.

- **Model Context Protocol (MCP)** ble lansert av Anthropic i slutten av 2024 som en åpen standard for å koble KI-assistenter til eksterne data og verktøy. I desember 2025 ble protokollen gitt til en ny stiftelse under Linux Foundation, Agentic AI Foundation, som Anthropic, Block og OpenAI etablerte med støtte fra blant andre Google og Microsoft.
- **Google Data Commons** lanserte i september 2025 en MCP-tjeneste med offentlig statistikk. Det uttalte målet er å bruke statistikk fra virkeligheten som anker for å redusere at språkmodeller finner på svar.
- **Statistikkfellesskapet** følger etter. UNECEs høynivågruppe for modernisering (HLG-MOS) har et eget prosjekt om generativ KI i offisiell statistikk. Eurostat har gitt ut en innføring i språkmodeller for statistikkbyråer, og det europeiske AIML4OS-prosjektet tester språkmodeller blant annet til metadatahåndtering.

Poenget er enkelt. Offisiell statistikk er i ferd med å bli råstoff for KI-tjenester. Om tallene brukes riktig, avhenger av om beskrivelsen følger med, i en form maskinen kan lese. <span class="ks">KS: om SSB har en egen MCP-tjeneste eller annen KI-tilgang til Statistikkbanken</span>

{{FIG:M6c}}

### Fire scenarioer

Scenarioene er ikke spådommer. De er verktøy for å tenke.

| Scenario | Hva skjer | Styrke | Risiko |
| --- | --- | --- | --- |
| A Agenten som mellomledd | De fleste møter SSB-tall gjennom en KI-assistent, ikke på ssb.no | Tallene når mange flere | SSB mister kontakten med brukeren og kontrollen over konteksten |
| B Statistikken som anker | KI-tjenester henter offisiell statistikk direkte, med metadata, for å begrunne svarene sine | SSB blir en kilde maskinene stoler på | Krever maskinlesbare metadata av høy kvalitet. Ellers velges andre kilder |
| C KI som medprodusent | KI hjelper statistikere å skrive definisjoner, dokumentere datasett og finne avvik | Mer og jevnere dokumentasjon | Plausibel, men feil dokumentasjon. Ansvaret må være tydelig |
| D Stille forvitring | Tall sirkulerer mellom modeller og tjenester, og beskrivelsen faller av på veien | Ingen | Feil tolkning blir vanlig, og tilliten til statistikk svekkes |

Scenarioene utelukker ikke hverandre. Det mest sannsynlige er en blanding, og hvilken blanding avhenger delvis av hva SSB gjør.

{{FIG:M6b}}

Til øvelsen finnes en [PowerPoint-foil der kortene A–D kan flyttes](nedlasting/M6b_arbeidsflate-med-kort.pptx) og en [tom arbeidsflate](figurer/M6b-tom.svg) til utskrift.

### Oppgaver og øvelser

1. **Spør en chatbot.** Still et spørsmål om sysselsatte i din kommune. Sammenlign svaret med Statistikkbanken. Hvilke metadata forsvant på veien?
2. **Skriv for en maskin.** Ta én variabeldefinisjon og skriv den om slik at en KI-agent kan bruke den riktig uten å lese noe annet. Hva måtte du legge til?
3. **Plasser scenarioene.** Plasser A–D på arbeidsflaten etter sannsynlighet og konsekvens for SSB. Diskuter der dere er uenige.
4. **Hvem eier feilen?** En KI-tjeneste presenterer et SSB-tall feil. Hvem har ansvaret: SSB, KI-selskapet eller brukeren? Hva kunne SSB ha gjort annerledes?
""",
     sammenheng="""Kapittel 6 speiler kapittel 2. Der handlet det om hvordan statistikkprodusenter skaper et felles språk for å forstå hverandre; her handler det om hvordan statistikken skal forstås av maskiner. MCP og Data Commons er KI-feltets svar på samme problem som GSIM og SDMX løste for statistikkfeltet. Løfte 5 fra kapittel 5 (åpent for maskiner) blir her et strategisk spørsmål. Kapittelet bør oppdateres oftere enn resten av materialet.""",
     ks=["Har SSB en egen MCP-tjeneste eller annen tilrettelagt KI-tilgang til Statistikkbanken?",
         "Er de fire scenarioene dekkende, eller mangler det et viktig scenario?",
         "Er illustrasjonen av hvor beskrivelsen faller av rimelig (M6c)?",
         "Er beskrivelsen av MCP, Data Commons og statistikkfellesskapets arbeid riktig og oppdatert?"]),
# ------------------------------------------------------------------ 7
dict(nr="7", fil="kapittel-7.md", tittel="For å forstå virkeligheten", lag="Innhold",
     sporsmal="Hva trengs for å tolke tallet og stole på det?",
     figurer=["M7a", "M7b", "M7c"],
     tekst=r"""
**Ingress.** Hva trenger en bruker for å tolke tallet riktig, og for å stole på det? Her kommer reisen tilbake til virkeligheten, men fra den andre siden. Kapittel 1 handlet om å beskrive. Dette handler om å forstå.

**Tallet.** Nå vet leseren hva tallet betyr: hvem som er talt, hvor, når, hvordan og hvor sikkert. Tallet er det samme som i inngangen. Det er leseren som har forandret seg.

{{FIG:M7b}}

### Fra data til innsikt

Et mye brukt rammeverk beskriver veien fra data til forståelse som en trapp. På norsk kaller vi den DIKI: data, informasjon, kunnskap og innsikt. Den er laget for å vise retningen, ikke for å forklare alt.

| Trinn | Hva det er | Eksempel med tallet |
| --- | --- | --- |
| Data | Verdier uten sammenheng | \[tall\] |
| Informasjon | Data med beskrivelse | \[tall\] sysselsatte med arbeidssted i kommunen, \[periode\] |
| Kunnskap | Informasjon satt i sammenheng | Sysselsettingen har økt mer enn befolkningen, og flere pendler inn |
| Innsikt | Kunnskap som peker mot handling | Kommunen bør planlegge for mer innpendling, ikke flere boliger |

<span class="ks">KS: eksemplene på kunnskap og innsikt er oppdiktet og må byttes med reelle</span>

{{FIG:M7a}}

Rammeverket har en svakhet: det får det til å se ut som om kunnskap bare er mer informasjon. Slik er det ikke. Kunnskap krever en leser med spørsmål, erfaring og dømmekraft. Men én ting viser trappen tydelig: **metadata er det som løfter data til informasjon.** Uten det første trinnet kommer ingen videre.

### Brukerne

SSB har mange slags brukere, og de trenger ulike ting:

- **Allmennheten** vil ha et klart svar og en kort forklaring.
- **Journalister** trenger å vite hva tallet ikke sier, før de skriver overskriften.
- **Forvaltning og politikk** trenger sammenlignbarhet over tid og mellom områder.
- **Forskere** trenger definisjoner, populasjon og tilgang til mikrodata.
- **Maskiner** trenger alt dette i en form de kan lese (kapittel 6).

### Tre vanlige feil

De fleste feiltolkninger handler ikke om selve tallet, men om beskrivelsen. Man bruker feil **definisjon** (bosted i stedet for arbeidssted), feil **populasjon** (alle innbyggere i stedet for 15–74 år), eller sammenligner på tvers av en **versjonsendring** (gammel og ny kommuneinndeling). Å forstå et tall er å vite hva det ikke sier.

### Sløyfa

Forståelse gir nye spørsmål. Hvorfor pendler flere inn? Hvem er de? Nye spørsmål blir nye behov, og nye behov krever nye beskrivelser av virkeligheten. Slik kommer vi tilbake til kapittel 1, og reisen begynner på nytt.

{{FIG:M7c}}
""",
     sammenheng="""Kapittel 7 lukker materialet på to måter. Det svarer på spørsmålene fra inngangen, og det binder sløyfa tilbake til kapittel 1. GSBPM begynner med fasen «Spesifisere behov»; det er her de behovene oppstår. Kvalitetsdimensjonene fra kapittel 2 kommer tilbake som tillit: brukeren stoler ikke på et tall fordi det er presist, men fordi hun kan se hvordan det er laget. DIKI brukes her som en pedagogisk trapp, ikke som en teori om kunnskap.""",
     ks=["Hvilke reelle eksempler på kunnskap og innsikt kan erstatte de oppdiktede (M7a)?",
         "Er de tre vanlige feilene (definisjon, populasjon, versjon) de viktigste?",
         "Fungerer DIKI-trappen pedagogisk, eller gir den et for enkelt bilde?"]),
]

# Tilleggene utdyper kapitlene uten å gjenta dem. De har egne skjemaer (nøklene kA og kB),
# så rekkefølgen på KS-punktene i kapitlene over er uendret.
TILLEGG = [
# ------------------------------------------------------------------ A
dict(nr="A", fil="tillegg-a.md", tittel="Fra korrekt til forstått", lag="Linse på hele U-en",
     sporsmal="Hvor godt kommer tallet fram?",
     figurer=["T1", "T2"],
     tekst=r"""
**Ingress.** Kapitlene følger tallet langs en U, fra virkeligheten og tilbake. Dette tillegget legger en annen linse over den samme reisen. Spørsmålet er ikke hvor tallet er, men hvor godt det kommer fram. Et tall kan være helt korrekt og likevel ikke bli forstått.

**Tallet.** I inngangen sto det bare «\[tall\] sysselsatte». Med metadata blir det korrekt: sysselsatte med arbeidssted i kommunen, i en bestemt periode. Men korrekt er ikke det samme som forstått. En leser kan vite nøyaktig hva tallet er, og likevel tro at det sier hvor mange som bor i kommunen og har jobb.

### Tre nivåer

Modellen bygger på en idé fra kommunikasjonsteorien. Warren Weaver skilte i 1949 mellom tre nivåer der kommunikasjon kan svikte: det tekniske (kommer tegnene riktig fram?), det semantiske (kommer meningen fram?) og effekten (endrer det noe?). Overført til statistikk blir det tre spørsmål. Er tallet korrekt beskrevet? Blir det forstått? Blir det brukt?

{{FIG:T1}}

Kolonnene er de samme som i U-en, bare rettet ut. Produsenten er venstre side og bunnen (kapittel 1–4), kanalen er systemene og formidlingen (kapittel 4–5), og brukeren er høyre side (kapittel 7). Radene legger til det U-en ikke viser: hvor godt hvert ledd lykkes.

### Det korrekte er ennå ikke det sanne

Skillet mellom nivå A og B har en filosofisk forløper. Martin Heidegger skrev at det korrekte ennå ikke er det sanne. Et utsagn kan stemme med fakta uten å vise fram det det handler om. For statistikk betyr det at metadata sikrer nivå A, men at forståelse krever et eget arbeid. Det arbeidet er det de fem løftene i [kapittel 5](kapittel-5.md) handler om, særlig løftet om at det viktigste for tolkningen skal stå ved tallet.

### Fire verb, tre nivåer

Inngangen definerer metadata som det vi trenger for å *finne*, *forstå*, *bruke* og *stole på* data. I modellen hører *finne* til kanalen, *forstå* til nivå A og B, og *bruke* til nivå C. *Stole på* er ikke et eget nivå. Tillit bygges eller brytes på alle tre: et tall som er feil beskrevet, et tall som blir misforstått og et tall som ikke kan brukes, svekker tilliten hver på sin måte.

Modellen passer også med DIKI-trappen i [kapittel 7](kapittel-7.md). Nivå A er overgangen fra data til informasjon, der metadata virker. Nivå B er kunnskap. Nivå C er innsikt som peker mot handling, og der begynner sløyfa: nye behov blir nye beskrivelser.

### Nivå A forstørret

Hva betyr nivå A i praksis? En tabelltittel i Statistikkbanken er et lite metadatasystem i seg selv. Deles den opp, peker hver bit på et begrep med egen definisjon. Figuren bruker andelen sysselsatte og ikke antallet fra kapitlene, fordi tittelen da inneholder alle åtte begrepene.

{{FIG:T2}}

Begrepene er de samme som i kapittel 1 og 2, sett fra tabellen og ikke fra produksjonen. Enhetstype og populasjon er grepene fra [kapittel 1](kapittel-1.md). Den kvantitative og den kategoriske variabelen er variabler i betydningen fra [kapittel 2](kapittel-2.md), og den kategoriske bygger på en klassifikasjon eller kodeliste. Statistisk mål, måleenhet og tid er det som gjør en variabel til et publisert tall. <span class="ks">KS: forholdet mellom de åtte begrepene og variabel, presisert variabel og variabelforekomst</span>

!!! tip "Øvelse: Hva er hva i tabellen?"
    Prøv selv på 14 ekte tabeller fra like mange statistikkområder. Du plasserer bitene av tittelen på begrepene, og ser hvordan hvert område har løst det i praksis. [Åpne øvelsen](ovelse/hva-er-hva.html)
""",
     sammenheng="""Tillegget er ikke et nytt kapittel, men en linse på hele U-en. Modellen bygger på Weaver (1949) og på Heideggers skille mellom det korrekte og det sanne (Spørsmålet om teknikken, 1954). På brukersiden svarer nivå A og B til leseforskningens skille mellom tekstbase og situasjonsmodell (Kintsch og van Dijk), og DIKI-trappen i kapittel 7 er den samme trappen sett fra brukeren. De åtte begrepene i T2 kommer fra SSBs presentasjon «Statistiske begrep» (2022). Tillegg B bruker modellen på én variabeldefinisjon og på scenarioene i kapittel 6.""",
     ks=["Er det nyttig å legge Weavers tre nivåer over U-en, eller blir det to modeller av det samme?",
         "Er skillet mellom korrekt (nivå A) og forstått (nivå B) nyttig for formidlingsarbeidet i SSB?",
         "Stemmer koblingen mellom de fire verbene (finne, forstå, bruke, stole på) og nivåene i T1?",
         "Er de åtte begrepene i T2 riktig avgrenset? Figur S2 og T2 bruker «statistisk mål», Statistikkbanken bruker «statistikkmål». Hvilket bør gjelde?",
         "Hvordan forholder de åtte begrepene seg til variabel, presisert variabel og variabelforekomst?"]),
# ------------------------------------------------------------------ B
dict(nr="B", fil="tillegg-b.md", tittel="Når beskrivelsen møter maskinen", lag="Systemer og KI",
     sporsmal="Hva må beskrivelsen tåle når en maskin leser den?",
     figurer=["T3", "T4"],
     tekst=r"""
**Ingress.** Kapittel 4 viser hvor beskrivelsene ligger, og kapittel 6 hva som skjer når maskiner leser tallene. Dette tillegget ser nærmere på én variabeldefinisjon, og bruker modellen fra [tillegg A](tillegg-a.md) på scenarioene i kapittel 6.

**Tallet.** Landbakgrunn er en kategorisk variabel i innvandringsstatistikken. Definisjonen ble endret fra 2003, da også besteforeldrenes fødeland ble trukket inn. <span class="ks">KS: endringen og årstallet</span> Et tall for landbakgrunn i 2002 og et i 2004 er derfor ikke helt det samme. Hvordan vet en leser det? Og hvordan vet en maskin det?

### En variabeldefinisjon i Vardef

{{FIG:T3}}

Feltene i Vardef har to slags lesere. Definisjon og merknad er fritekst, skrevet for mennesker. Kortnavn, enhetstyper, klassifikasjonsreferanse og gyldighet er strukturert, og kan leses av en maskin uten tolkning. I Vardok sto endringen fra 2003 i en kommentar og som en lenke til forrige versjon. I Vardef kan den uttrykkes som en ny gyldighetsperiode med egen definisjon. Det er løfte 4 i [kapittel 5](kapittel-5.md), at brudd i tidsserier skal være synlige, gjort maskinlesbart.

Feltene som ikke er fylt ut, sier også noe. Noen er tomme fordi de ikke gjelder: en kategorisk variabel har ingen måletype. Andre er tomme fordi ingen har fylt dem ut. Et menneske hopper over begge. En agent kan ikke skille dem fra hverandre, med mindre beskrivelsen gjør det.

### Når agenten står mellom

[Kapittel 6](kapittel-6.md) beskriver fire scenarioer. Legger vi modellen fra tillegg A over scenario A (agenten som mellomledd) og B (statistikken som anker), flytter kvaliteten seg. Metadata blir grensesnittet agenten leser, og formidling blir rammene agenten må ta med seg.

{{FIG:T4}}

Figuren viser også noe nytt: nivå C fylles. Når en agent varsler, prioriterer eller foreslår beslutninger på grunnlag av tallene, kan handling skje uten at noen har forstått tallet. Det gjør oppgave 4 i kapittel 6, hvem som eier feilen, mer presserende. Hva SSB skal eie og stå ansvarlig for i en slik verden, er et strategisk spørsmål som ikke besvares her.
""",
     sammenheng="""Tillegg B binder kapittel 4, 5 og 6 sammen gjennom ett eksempel. Feltnavnene i T3 er oversatt fra Vardef-API-et (short_name, definition, comment, valid_from og valid_until, unit_types, classification_reference, measurement_type, subject_fields, owner, variable_status, contains_special_categories_of_personal_data, related_variable_definition_uris og external_reference_uri). Eksempelverdiene er hentet fra Vardok og et utkast fra 2022, og må kontrolleres. M6c i kapittel 6 viser hvordan beskrivelsen faller av på veien. T4 viser hva det gjør med de tre nivåene. Begge er scenarioer, ikke målinger.""",
     ks=["Finnes landbakgrunn i Vardef, og stemmer eksempelverdiene i T3 (klassifikasjon, relaterte definisjoner)?",
         "Er de norske feltnavnene i T3 de samme som i Vardefs eget grensesnitt?",
         "Er det riktig at en definisjonsendring som den i 2003 uttrykkes som en ny gyldighetsperiode i Vardef?",
         "Er skillet mellom felt skrevet for mennesker og felt maskiner kan lese, riktig plassert i T3?",
         "Er koblingen mellom verbene og feltene i T3 (finne, forstå, bruke, stole på) rimelig?",
         "Er T4 en rimelig anvendelse av scenario A og B i kapittel 6?"]),
]

FIGURNAVN = {}  # fylles fra SVG-ene
