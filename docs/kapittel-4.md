# I våre systemer

<p class="kapittel-meta">Kapittel 4 · Systemer · <em>Hvor ligger dette, og hva gjør jeg?</em></p>

**Ingress.** Hvor ligger beskrivelsene i dag, hva gjør du som statistiker, og hvor er vi på vei? Systemene er bunnen av U-en. De er der begrepene får et fysisk hjem, og der endringen skjer.

**Tallet.** Datasettet med sysselsatte dokumenteres i Datadoc. Variabelen peker på en definisjon i Vardef. Koden for kommune og næring hentes fra Klass. Tallet publiseres i Statistikkbanken.

<figure class="figur" id="figur-s1" markdown="span">
  [![SSBs metadatasystemer. Hvilke systemer finnes, hva slags metadata de holder, og hvordan de henger sammen](figurer/S1.svg){ loading=lazy }](figurer/S1.svg)
  <figcaption>Figur S1. SSBs metadatasystemer · <a href="figurer/S1.svg" download>Last ned SVG</a></figcaption>
</figure>

### Systemene

De felles metadatasystemene deler seg i to. **Datasettmetadata** beskriver dataene: Datadoc for datasett og variabelforekomster, Vardef for variabeldefinisjoner og Klass for klassifikasjoner og kodelister. De peker på hverandre. Datadoc henter blant annet kodeverk fra Klass. **Produktmetadata** beskriver statistikken: Statreg, Om statistikken (Enonic), Kudoc og et kvalitetssystem under arbeid. Dataportal samler definisjoner fra Vardef og kodeverk fra Klass og gjør dem søkbare. <span class="ks">KS: om presisert variabel dokumenteres i Vardef eller Datadoc</span>

<figure class="figur" id="figur-s2" markdown="span">
  [![Begrepene i systemene. Hvor hvert begrep fra de konseptuelle figurene dokumenteres i SSB i dag](figurer/S2.svg){ loading=lazy }](figurer/S2.svg)
  <figcaption>Figur S2. Begrepene i systemene · <a href="figurer/S2.svg" download>Last ned SVG</a></figcaption>
</figure>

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

<figure class="figur" id="figur-m4a" markdown="span">
  [![Fem datatilstander, fem sett med krav. Hva som må være dokumentert når data går fra kilde til publisering](figurer/M4a.svg){ loading=lazy }](figurer/M4a.svg)
  <figcaption>Figur M4a. Fem datatilstander, fem sett med krav · <a href="figurer/M4a.svg" download>Last ned SVG</a></figcaption>
</figure>

### Hva du gjør

*Kommer: en kort, konkret sjekkliste per datatilstand – hvilket verktøy, hvilke felt, hvem som godkjenner. Skrives sammen med Dapla-teamet, med Dapla-manualens kapitler om Datadoc, Vardef og standarder som kilde.*

### Fra AS IS til TO BE

Dagens bilde er et sett systemer som delvis henger sammen. SSBs veikart peker ut retningen: en datakatalog først, klassifikasjonene og produktmetadataene over på Dapla, og felles metadata som mål etter 2027. Figuren under er et forslag til hvordan tiltakene på veikartet kan leses som et målbilde for metadata.

<figure class="figur" id="figur-m4b" markdown="span">
  [![Fra AS IS til TO BE: metadata på veikartet. Tiltakene i SSBs veikart som handler om metadata, sortert etter hva de gjelder](figurer/M4b.svg){ loading=lazy }](figurer/M4b.svg)
  <figcaption>Figur M4b. Fra AS IS til TO BE: metadata på veikartet · <a href="figurer/M4b.svg" download>Last ned SVG</a></figcaption>
</figure>

??? abstract "I sammenheng – for deg som kan mye fra før"

    Systemene er vendepunktet i U-en, og kapittelet skal være kort og konkret. Poenget for den erfarne leseren er todelt. For det første: hvert begrep fra kapittel 2 og hver ansvarsrolle fra kapittel 3 har et systemhjem, og S2 viser hvor. For det andre: verktøyene byttes ut, begrepene består. Vardok og Stabas er erstattet, men variabelen og klassifikasjonen er de samme. Datatilstandene er SSBs egen konkretisering av GSBPM-fasene.

## Gi innspill {#innspill}

<section class="innspill" data-kap="k4" data-tittel="Kapittel 4 · I våre systemer" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Dokumenteres presisert variabel i Vardef, i Datadoc eller begge steder?">
<legend>Dokumenteres presisert variabel i Vardef, i Datadoc eller begge steder?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks1.vurdering" value="stemmer" data-k="k4.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks1.vurdering" value="stemmer-ikke" data-k="k4.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks1.vurdering" value="vet-ikke" data-k="k4.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvor dokumenteres populasjon og enhetstype i dag?">
<legend>Hvor dokumenteres populasjon og enhetstype i dag?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks2.vurdering" value="stemmer" data-k="k4.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks2.vurdering" value="stemmer-ikke" data-k="k4.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks2.vurdering" value="vet-ikke" data-k="k4.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Stemmer formuleringene om datatilstandene med notatet (M4a)?">
<legend>Stemmer formuleringene om datatilstandene med notatet (M4a)?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks3.vurdering" value="stemmer" data-k="k4.ks3.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks3.vurdering" value="stemmer-ikke" data-k="k4.ks3.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks3.vurdering" value="vet-ikke" data-k="k4.ks3.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks3.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hører Kudoc og kvalitetssystemet hjemme under produktmetadata (S1)?">
<legend>Hører Kudoc og kvalitetssystemet hjemme under produktmetadata (S1)?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks4.vurdering" value="stemmer" data-k="k4.ks4.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks4.vurdering" value="stemmer-ikke" data-k="k4.ks4.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks4.vurdering" value="vet-ikke" data-k="k4.ks4.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks4.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvordan henger Git (produsere) og GitHub (finne og koble), og Enonic og «Om stat», sammen (S1)?">
<legend>Hvordan henger Git (produsere) og GitHub (finne og koble), og Enonic og «Om stat», sammen (S1)?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks5.vurdering" value="stemmer" data-k="k4.ks5.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks5.vurdering" value="stemmer-ikke" data-k="k4.ks5.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks5.vurdering" value="vet-ikke" data-k="k4.ks5.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks5.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er veikartet vedtatt eller et utkast, og stemmer plasseringen i tid (M4b)?">
<legend>Er veikartet vedtatt eller et utkast, og stemmer plasseringen i tid (M4b)?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks6.vurdering" value="stemmer" data-k="k4.ks6.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks6.vurdering" value="stemmer-ikke" data-k="k4.ks6.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks6.vurdering" value="vet-ikke" data-k="k4.ks6.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks6.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvem bør skrive sjekklisten «Hva du gjør»?">
<legend>Hvem bør skrive sjekklisten «Hva du gjør»?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks7.vurdering" value="stemmer" data-k="k4.ks7.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks7.vurdering" value="stemmer-ikke" data-k="k4.ks7.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks7.vurdering" value="vet-ikke" data-k="k4.ks7.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks7.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="k4.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="S1">S1 SSBs metadatasystemer</option><option value="S2">S2 Begrepene i systemene</option><option value="M4a">M4a Fem datatilstander, fem sett med krav</option><option value="M4b">M4b Fra AS IS til TO BE: metadata på veikartet</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="k4.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="k4.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="k4.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
