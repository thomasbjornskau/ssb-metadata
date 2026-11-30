# I statistikkproduksjon

<p class="kapittel-meta">Kapittel 2 · Verden (faget) · <em>Hvordan gjør statistikkbyråer dette ordnet?</em></p>

**Ingress.** Hvordan klarer statistikkbyråer over hele verden å beskrive virkeligheten på måter som kan sammenlignes? Svaret er et felles fagspråk som er bygd opp over flere tiår, og som ingen enkelt organisasjon eier.

**Tallet.** «Sysselsatt» er en variabel. «Kommune» og «næring» er klassifikasjoner med versjoner. «Personer 15–74 år bosatt i Norge» er en populasjon. Hvert av disse begrepene har en presis betydning i faget. <span class="ks">KS: aldersavgrensningen</span>

Statistikkproduksjon er håndverk, og som alle håndverk har det sitt eget språk. Når en statistiker sier *variabel*, *klassifikasjon* eller *populasjon*, betyr det noe ganske bestemt. Noen av skillene virker små, men det er der feilene oppstår.

**Variabelen har tre lag.** «Alder» er et begrep. «Alder i hele år» og «alder i femårsgrupper» er to måter å uttrykke det på. Kolonnen «alder» i et bestemt datasett er en tredje ting. I SSB kaller vi lagene *variabel*, *presisert variabel* og *variabelforekomst*.

<figure class="figur" id="figur-k2" markdown="span">
  [![Variabelens tre lag. Hvorfor «alder» ikke er én ting: fra begrep via presisering til kolonnen i et datasett](figurer/K2.svg){ loading=lazy }](figurer/K2.svg)
  <figcaption>Figur K2. Variabelens tre lag · <a href="figurer/K2.svg" download>Last ned SVG</a></figcaption>
</figure>

**Klassifikasjoner har versjoner.** En klassifikasjon, som næringsstandarden eller kommuneinndelingen, deler virkeligheten i kategorier som ikke overlapper og som til sammen dekker alt. Men klassifikasjoner endres. Kommuner slås sammen, næringer deles. Derfor bruker vi alltid en bestemt versjon, og vi trenger tabeller som viser hvordan versjonene henger sammen.

<figure class="figur" id="figur-k3" markdown="span">
  [![Klassifikasjon, versjon og kodeliste. Hvorfor kodene endrer seg over tid, og hvorfor ikke alle kodelister er klassifikasjoner](figurer/K3.svg){ loading=lazy }](figurer/K3.svg)
  <figcaption>Figur K3. Klassifikasjon, versjon og kodeliste · <a href="figurer/K3.svg" download>Last ned SVG</a></figcaption>
</figure>

**Populasjonen er et valg.** Den gruppen vi vil si noe om, og den gruppen vi faktisk har data om, er sjelden helt den samme. Avviket kalles dekningsfeil.

<figure class="figur" id="figur-k4" markdown="span">
  [![Populasjon og enheter. Hvem tallene handler om, hvem som rapporterer, og hva opplysningene gjelder](figurer/K4.svg){ loading=lazy }](figurer/K4.svg)
  <figcaption>Figur K4. Populasjon og enheter · <a href="figurer/K4.svg" download>Last ned SVG</a></figcaption>
</figure>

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

<figure class="figur" id="figur-m2a" markdown="span">
  [![Standardlandskapet: hva modellene beskriver. Felles referansemodeller gir begrepene, tekniske standarder gir formatene](figurer/M2a.svg){ loading=lazy }](figurer/M2a.svg)
  <figcaption>Figur M2a. Standardlandskapet: hva modellene beskriver · <a href="figurer/M2a.svg" download>Last ned SVG</a></figcaption>
</figure>

GSBPM og GSIM er laget for å brukes sammen. GSBPM sier *hva vi gjør*, GSIM sier *hva vi gjør det med*. Hver delprosess i GSBPM tar inn og leverer GSIM-objekter: variabler, klassifikasjoner, datasett, regler.

<figure class="figur" id="figur-m2c" markdown="span">
  [![Metadata i hver fase. Hvilke informasjonsobjekter som skapes og brukes i de åtte fasene i GSBPM](figurer/M2c.svg){ loading=lazy }](figurer/M2c.svg)
  <figcaption>Figur M2c. Metadata i hver fase · <a href="figurer/M2c.svg" download>Last ned SVG</a></figcaption>
</figure>

Det viktigste med modellene er ikke detaljene, men at de finnes. Når SSB, Statistics Canada og Eurostat bruker de samme begrepene, kan vi dele metoder, verktøy og data uten å oversette alt på nytt. Og når et tall fra Norge sammenlignes med et tall fra Sverige, er det fordi noen har sørget for at «sysselsatt» betyr omtrent det samme begge steder.

<figure class="figur" id="figur-m2b" markdown="span">
  [![Standardlandskapet: hvor i løpet modellene brukes. De samme standardene plassert langs fasene i GSBPM](figurer/M2b.svg){ loading=lazy }](figurer/M2b.svg)
  <figcaption>Figur M2b. Standardlandskapet: hvor i løpet modellene brukes · <a href="figurer/M2b.svg" download>Last ned SVG</a></figcaption>
</figure>

??? abstract "I sammenheng – for deg som kan mye fra før"

    Kapittelet er materialets faglige fundament, og det eneste som er uavhengig av SSB. Det speiles av kapittel 6: der dette kapittelet handler om hvordan statistikkprodusenter forstår hverandre, handler kapittel 6 om hvordan maskiner skal forstå statistikken. Begge er spørsmål om felles språk. GSIM-objektene som introduseres her (Conceptual, Represented og Instance Variable, Statistical Classification, Population, Unit Type), får sine norske navn og systemhjem i kapittel 3 og 4. Kvalitetsdimensjonene kommer tilbake i kapittel 7 som tillit.

## Gi innspill {#innspill}

<section class="innspill" data-kap="k2" data-tittel="Kapittel 2 · I statistikkproduksjon" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Er aldersavgrensningen 15–74 år riktig for sysselsettingsstatistikken?">
<legend>Er aldersavgrensningen 15–74 år riktig for sysselsettingsstatistikken?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks1.vurdering" value="stemmer" data-k="k2.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks1.vurdering" value="stemmer-ikke" data-k="k2.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks1.vurdering" value="vet-ikke" data-k="k2.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvilke versjoner av GSIM, CSDA, SDMX og DDI gjelder i dag?">
<legend>Hvilke versjoner av GSIM, CSDA, SDMX og DDI gjelder i dag?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks2.vurdering" value="stemmer" data-k="k2.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks2.vurdering" value="stemmer-ikke" data-k="k2.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks2.vurdering" value="vet-ikke" data-k="k2.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er de norske GSBPM-fasenavnene (Spesifisere behov, Utforme, Bygge, Samle inn, Bearbeide, Analysere, Formidle, Evaluere) SSBs offisielle?">
<legend>Er de norske GSBPM-fasenavnene (Spesifisere behov, Utforme, Bygge, Samle inn, Bearbeide, Analysere, Formidle, Evaluere) SSBs offisielle?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks3.vurdering" value="stemmer" data-k="k2.ks3.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks3.vurdering" value="stemmer-ikke" data-k="k2.ks3.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks3.vurdering" value="vet-ikke" data-k="k2.ks3.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks3.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er SN-versjonsrekken (SN94, SN2002, SN2007, SN2025) og navnet SN2025 riktig (K3)?">
<legend>Er SN-versjonsrekken (SN94, SN2002, SN2007, SN2025) og navnet SN2025 riktig (K3)?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks4.vurdering" value="stemmer" data-k="k2.ks4.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks4.vurdering" value="stemmer-ikke" data-k="k2.ks4.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks4.vurdering" value="vet-ikke" data-k="k2.ks4.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks4.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Tilsvarer GSIMs Represented Variable det SSB kaller presisert variabel (K2)?">
<legend>Tilsvarer GSIMs Represented Variable det SSB kaller presisert variabel (K2)?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks5.vurdering" value="stemmer" data-k="k2.ks5.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks5.vurdering" value="stemmer-ikke" data-k="k2.ks5.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks5.vurdering" value="vet-ikke" data-k="k2.ks5.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks5.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Stemmer plasseringen av CSPA, SDMX og DDI langs GSBPM-løpet (M2b)?">
<legend>Stemmer plasseringen av CSPA, SDMX og DDI langs GSBPM-løpet (M2b)?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks6.vurdering" value="stemmer" data-k="k2.ks6.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks6.vurdering" value="stemmer-ikke" data-k="k2.ks6.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks6.vurdering" value="vet-ikke" data-k="k2.ks6.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks6.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Stemmer fordelingen av metadata som skapes og brukes per fase (M2c)?">
<legend>Stemmer fordelingen av metadata som skapes og brukes per fase (M2c)?</legend>
<div class="valg">
<label><input type="radio" name="k2.ks7.vurdering" value="stemmer" data-k="k2.ks7.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k2.ks7.vurdering" value="stemmer-ikke" data-k="k2.ks7.vurdering"> Må rettes</label>
<label><input type="radio" name="k2.ks7.vurdering" value="vet-ikke" data-k="k2.ks7.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k2.ks7.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="k2.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="K2">K2 Variabelens tre lag</option><option value="K3">K3 Klassifikasjon, versjon og kodeliste</option><option value="K4">K4 Populasjon og enheter</option><option value="M2a">M2a Standardlandskapet: hva modellene beskriver</option><option value="M2b">M2b Standardlandskapet: hvor i løpet modellene brukes</option><option value="M2c">M2c Metadata i hver fase</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="k2.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="k2.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="k2.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
