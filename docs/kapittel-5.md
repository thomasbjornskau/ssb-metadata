# Når SSB formidler

<p class="kapittel-meta">Kapittel 5 · Organisasjon (utover) · <em>Hva lover vi dem som bruker tallene?</em></p>

**Ingress.** Hva lover SSB dem som bruker tallene? Hver tabell, hver fotnote og hvert API-svar er et løfte om at tallet kan forstås, kontrolleres og sammenlignes. Kapittelet beskriver løftene vi gir i dag, og en visjon for hvordan de kan holdes bedre.

**Tallet.** Tallet står i Statistikkbanken. Brukeren ser en verdi, en tabelltittel, noen fotnoter og en lenke til Om statistikken. Det meste av beskrivelsen fra kapittel 4 er usynlig for henne.

En bruker trenger ikke vite hva Datadoc er. Men hun trenger svar på de samme spørsmålene vi stilte i inngangen: hva tallet betyr, hvem som er med, hvordan det er laget og om det kan sammenlignes over tid. Formidling er å gjøre disse svarene tilgjengelige der hun er, i den formen hun trenger.

<figure class="figur" id="figur-m5a" markdown="span">
  [![Hva brukeren ser, og hva som ligger bak. Ett tall i Statistikkbanken og lagene av beskrivelse som gir det mening](figurer/M5a.svg){ loading=lazy }](figurer/M5a.svg)
  <figcaption>Figur M5a. Hva brukeren ser, og hva som ligger bak · <a href="figurer/M5a.svg" download>Last ned SVG</a></figcaption>
</figure>

I dag ligger svarene spredt. Tabellen er ett sted, teksten om statistikken et annet, definisjonene et tredje og kodene et fjerde. En erfaren bruker finner fram. En ny bruker gir opp, eller gjetter.

<figure class="figur" id="figur-s3" markdown="span">
  [![Fra tall til definisjon. Slik sporer du et publisert tall tilbake til definisjonene og kodene bak det](figurer/S3.svg){ loading=lazy }](figurer/S3.svg)
  <figcaption>Figur S3. Fra tall til definisjon · <a href="figurer/S3.svg" download>Last ned SVG</a></figcaption>
</figure>

### Fem løfter

1. **Sporbart.** Fra ethvert publisert tall skal det være en vei tilbake til definisjonen, populasjonen og kodeverket.
2. **Forklart.** Det som er viktig for tolkningen, står ved tallet, ikke tre klikk unna.
3. **Versjonert.** Når et tall revideres eller en klassifikasjon endres, skal brukeren kunne se det.
4. **Sammenlignbart.** Brudd i tidsserier skal være synlige, ikke noe brukeren må oppdage selv.
5. **Åpent for maskiner.** Det mennesker kan lese, skal maskiner også kunne lese, gjennom åpne API-er og standardformater.

<span class="ks">KS: om løftene samsvarer med SSBs formidlingsstrategi og -politikk</span>

### Visjon: skriv én gang, vis overalt

I dag skrives mye av det samme flere ganger: i Datadoc, i Om statistikken, i fotnoter og i tabelltekster. Visjonen er at beskrivelsen skrives én gang, der dataene lages, og følger tallet ut til alle kanaler: Statistikkbanken, ssb.no, API-ene, Microdata og KI-tjenester. Da blir formidling et spørsmål om å *vise* metadata godt, ikke om å *skrive dem på nytt*.

<figure class="figur" id="figur-m5b" markdown="span">
  [![Skriv én gang, vis overalt. Beskrivelsen lages der dataene lages, og følger tallet ut i alle kanaler](figurer/M5b.svg){ loading=lazy }](figurer/M5b.svg)
  <figcaption>Figur M5b. Skriv én gang, vis overalt · <a href="figurer/M5b.svg" download>Last ned SVG</a></figcaption>
</figure>

<figure class="figur" id="figur-m5c" markdown="span">
  [![I dag og i morgen. Svarene på brukerens spørsmål: spredt i dag, samlet ved tallet i morgen](figurer/M5c.svg){ loading=lazy }](figurer/M5c.svg)
  <figcaption>Figur M5c. I dag og i morgen · <a href="figurer/M5c.svg" download>Last ned SVG</a></figcaption>
</figure>

??? abstract "I sammenheng – for deg som kan mye fra før"

    Kapittel 5 speiler kapittel 3: der kapittel 3 handlet om ansvar innover, handler dette om løfter utover. Systemene (Statistikkbanken, ssb.no, Microdata, Dataportal) er beskrevet i kapittel 4; her er spørsmålet hva de skal oppnå for brukeren. Løfte 5 er broen til kapittel 6. Visjonen «skriv én gang, vis overalt» er den formidlingsmessige konsekvensen av datatilstandene: beskrivelsen som kreves for klargjorte data og statistikk, er den samme brukeren trenger.

## Gi innspill {#innspill}

<section class="innspill" data-kap="k5" data-tittel="Kapittel 5 · Når SSB formidler" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Samsvarer de fem løftene med SSBs formidlingsstrategi?">
<legend>Samsvarer de fem løftene med SSBs formidlingsstrategi?</legend>
<div class="valg">
<label><input type="radio" name="k5.ks1.vurdering" value="stemmer" data-k="k5.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k5.ks1.vurdering" value="stemmer-ikke" data-k="k5.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="k5.ks1.vurdering" value="vet-ikke" data-k="k5.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k5.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Lenker Statistikkbanken i dag til definisjonen i Vardef og kodeverket i Klass (M5a)?">
<legend>Lenker Statistikkbanken i dag til definisjonen i Vardef og kodeverket i Klass (M5a)?</legend>
<div class="valg">
<label><input type="radio" name="k5.ks2.vurdering" value="stemmer" data-k="k5.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k5.ks2.vurdering" value="stemmer-ikke" data-k="k5.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="k5.ks2.vurdering" value="vet-ikke" data-k="k5.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k5.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er visjonen «skriv én gang, vis overalt» realistisk, og hvem bør eie den (M5b)?">
<legend>Er visjonen «skriv én gang, vis overalt» realistisk, og hvem bør eie den (M5b)?</legend>
<div class="valg">
<label><input type="radio" name="k5.ks3.vurdering" value="stemmer" data-k="k5.ks3.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k5.ks3.vurdering" value="stemmer-ikke" data-k="k5.ks3.vurdering"> Må rettes</label>
<label><input type="radio" name="k5.ks3.vurdering" value="vet-ikke" data-k="k5.ks3.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k5.ks3.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvor mye beskrivelse bør stå ved tallet, og hva kan ligge ett klikk unna (M5c)?">
<legend>Hvor mye beskrivelse bør stå ved tallet, og hva kan ligge ett klikk unna (M5c)?</legend>
<div class="valg">
<label><input type="radio" name="k5.ks4.vurdering" value="stemmer" data-k="k5.ks4.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k5.ks4.vurdering" value="stemmer-ikke" data-k="k5.ks4.vurdering"> Må rettes</label>
<label><input type="radio" name="k5.ks4.vurdering" value="vet-ikke" data-k="k5.ks4.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k5.ks4.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="k5.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="S3">S3 Fra tall til definisjon</option><option value="M5a">M5a Hva brukeren ser, og hva som ligger bak</option><option value="M5b">M5b Skriv én gang, vis overalt</option><option value="M5c">M5c I dag og i morgen</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="k5.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="k5.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="k5.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
