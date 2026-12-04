# Når beskrivelsen møter maskinen

<p class="kapittel-meta">Tillegg B · Systemer og KI · <em>Hva må beskrivelsen tåle når en maskin leser den?</em></p>

**Ingress.** Kapittel 4 viser hvor beskrivelsene ligger, og kapittel 6 hva som skjer når maskiner leser tallene. Dette tillegget ser nærmere på én variabeldefinisjon, og bruker modellen fra [tillegg A](tillegg-a.md) på scenarioene i kapittel 6.

**Tallet.** Landbakgrunn er en kategorisk variabel i innvandringsstatistikken. Definisjonen ble endret fra 2003, da også besteforeldrenes fødeland ble trukket inn. <span class="ks">KS: endringen og årstallet</span> Et tall for landbakgrunn i 2002 og et i 2004 er derfor ikke helt det samme. Hvordan vet en leser det? Og hvordan vet en maskin det?

### En variabeldefinisjon i Vardef

<figure class="figur" id="figur-t3" markdown="span">
  [![Landbakgrunn i Vardef. Feltene i en variabeldefinisjon, og hvem de er skrevet for](figurer/T3.svg){ loading=lazy }](figurer/T3.svg)
  <figcaption>Figur T3. Landbakgrunn i Vardef · <a href="figurer/T3.svg" download>Last ned SVG</a></figcaption>
</figure>

Feltene i Vardef har to slags lesere. Definisjon og merknad er fritekst, skrevet for mennesker. Kortnavn, enhetstyper, klassifikasjonsreferanse og gyldighet er strukturert, og kan leses av en maskin uten tolkning. I Vardok sto endringen fra 2003 i en kommentar og som en lenke til forrige versjon. I Vardef kan den uttrykkes som en ny gyldighetsperiode med egen definisjon. Det er løfte 4 i [kapittel 5](kapittel-5.md), at brudd i tidsserier skal være synlige, gjort maskinlesbart.

Feltene som ikke er fylt ut, sier også noe. Noen er tomme fordi de ikke gjelder: en kategorisk variabel har ingen måletype. Andre er tomme fordi ingen har fylt dem ut. Et menneske hopper over begge. En agent kan ikke skille dem fra hverandre, med mindre beskrivelsen gjør det.

### Når agenten står mellom

[Kapittel 6](kapittel-6.md) beskriver fire scenarioer. Legger vi modellen fra tillegg A over scenario A (agenten som mellomledd) og B (statistikken som anker), flytter kvaliteten seg. Metadata blir grensesnittet agenten leser, og formidling blir rammene agenten må ta med seg.

<figure class="figur" id="figur-t4" markdown="span">
  [![Når agenten står mellom. Modellen fra tillegg A brukt på scenario A og B i kapittel 6](figurer/T4.svg){ loading=lazy }](figurer/T4.svg)
  <figcaption>Figur T4. Når agenten står mellom · <a href="figurer/T4.svg" download>Last ned SVG</a></figcaption>
</figure>

Figuren viser også noe nytt: nivå C fylles. Når en agent varsler, prioriterer eller foreslår beslutninger på grunnlag av tallene, kan handling skje uten at noen har forstått tallet. Det gjør oppgave 4 i kapittel 6, hvem som eier feilen, mer presserende. Hva SSB skal eie og stå ansvarlig for i en slik verden, er et strategisk spørsmål som ikke besvares her.

??? abstract "I sammenheng – for deg som kan mye fra før"

    Tillegg B binder kapittel 4, 5 og 6 sammen gjennom ett eksempel. Feltnavnene i T3 er oversatt fra Vardef-API-et (short_name, definition, comment, valid_from og valid_until, unit_types, classification_reference, measurement_type, subject_fields, owner, variable_status, contains_special_categories_of_personal_data, related_variable_definition_uris og external_reference_uri). Eksempelverdiene er hentet fra Vardok og et utkast fra 2022, og må kontrolleres. M6c i kapittel 6 viser hvordan beskrivelsen faller av på veien. T4 viser hva det gjør med de tre nivåene. Begge er scenarioer, ikke målinger.

## Gi innspill {#innspill}

<section class="innspill" data-kap="kB" data-tittel="Tillegg B · Når beskrivelsen møter maskinen" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Finnes landbakgrunn i Vardef, og stemmer eksempelverdiene i T3 (klassifikasjon, relaterte definisjoner)?">
<legend>Finnes landbakgrunn i Vardef, og stemmer eksempelverdiene i T3 (klassifikasjon, relaterte definisjoner)?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks1.vurdering" value="stemmer" data-k="kB.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks1.vurdering" value="stemmer-ikke" data-k="kB.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks1.vurdering" value="vet-ikke" data-k="kB.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er de norske feltnavnene i T3 de samme som i Vardefs eget grensesnitt?">
<legend>Er de norske feltnavnene i T3 de samme som i Vardefs eget grensesnitt?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks2.vurdering" value="stemmer" data-k="kB.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks2.vurdering" value="stemmer-ikke" data-k="kB.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks2.vurdering" value="vet-ikke" data-k="kB.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er det riktig at en definisjonsendring som den i 2003 uttrykkes som en ny gyldighetsperiode i Vardef?">
<legend>Er det riktig at en definisjonsendring som den i 2003 uttrykkes som en ny gyldighetsperiode i Vardef?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks3.vurdering" value="stemmer" data-k="kB.ks3.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks3.vurdering" value="stemmer-ikke" data-k="kB.ks3.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks3.vurdering" value="vet-ikke" data-k="kB.ks3.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks3.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er skillet mellom felt skrevet for mennesker og felt maskiner kan lese, riktig plassert i T3?">
<legend>Er skillet mellom felt skrevet for mennesker og felt maskiner kan lese, riktig plassert i T3?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks4.vurdering" value="stemmer" data-k="kB.ks4.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks4.vurdering" value="stemmer-ikke" data-k="kB.ks4.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks4.vurdering" value="vet-ikke" data-k="kB.ks4.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks4.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er koblingen mellom verbene og feltene i T3 (finne, forstå, bruke, stole på) rimelig?">
<legend>Er koblingen mellom verbene og feltene i T3 (finne, forstå, bruke, stole på) rimelig?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks5.vurdering" value="stemmer" data-k="kB.ks5.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks5.vurdering" value="stemmer-ikke" data-k="kB.ks5.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks5.vurdering" value="vet-ikke" data-k="kB.ks5.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks5.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er T4 en rimelig anvendelse av scenario A og B i kapittel 6?">
<legend>Er T4 en rimelig anvendelse av scenario A og B i kapittel 6?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks6.vurdering" value="stemmer" data-k="kB.ks6.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks6.vurdering" value="stemmer-ikke" data-k="kB.ks6.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks6.vurdering" value="vet-ikke" data-k="kB.ks6.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks6.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="kB.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="T3">T3 Landbakgrunn i Vardef</option><option value="T4">T4 Når agenten står mellom</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="kB.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="kB.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="kB.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
