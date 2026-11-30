# I en KI-støttet verden

<p class="kapittel-meta">Kapittel 6 · Verden (samfunnet) · <em>Hva skjer når maskiner leser tallene?</em></p>

**Ingress.** Hva skjer når det ikke lenger er mennesker, men maskiner, som leser tallene våre først? Dette er materialets mest åpne kapittel. Det gir ikke svar, men beskriver hva som skjer, tegner noen scenarioer og ber leseren tenke selv.

**Tallet.** Noen spør en KI-assistent hvor mange som jobber i kommunen. Assistenten finner et tall og svarer kort og trygt. Hvilket tall? Bosted eller arbeidssted? Hvilket år? Fotnotene ble ikke med.

<figure class="figur" id="figur-m6a" markdown="span">
  [![Samme tall, to lesere. Hva et menneske og en KI-agent trenger for å bruke tallet riktig](figurer/M6a.svg){ loading=lazy }](figurer/M6a.svg)
  <figcaption>Figur M6a. Samme tall, to lesere · <a href="figurer/M6a.svg" download>Last ned SVG</a></figcaption>
</figure>

### Hva som skjer nå

De store KI-selskapene bygger infrastruktur for at språkmodeller skal hente data fra kilder i stedet for å gjette ut fra treningsdata.

- **Model Context Protocol (MCP)** ble lansert av Anthropic i slutten av 2024 som en åpen standard for å koble KI-assistenter til eksterne data og verktøy. I desember 2025 ble protokollen gitt til en ny stiftelse under Linux Foundation, Agentic AI Foundation, som Anthropic, Block og OpenAI etablerte med støtte fra blant andre Google og Microsoft.
- **Google Data Commons** lanserte i september 2025 en MCP-tjeneste med offentlig statistikk. Det uttalte målet er å bruke statistikk fra virkeligheten som anker for å redusere at språkmodeller finner på svar.
- **Statistikkfellesskapet** følger etter. UNECEs høynivågruppe for modernisering (HLG-MOS) har et eget prosjekt om generativ KI i offisiell statistikk. Eurostat har gitt ut en innføring i språkmodeller for statistikkbyråer, og det europeiske AIML4OS-prosjektet tester språkmodeller blant annet til metadatahåndtering.

Poenget er enkelt. Offisiell statistikk er i ferd med å bli råstoff for KI-tjenester. Om tallene brukes riktig, avhenger av om beskrivelsen følger med, i en form maskinen kan lese. <span class="ks">KS: om SSB har en egen MCP-tjeneste eller annen KI-tilgang til Statistikkbanken</span>

<figure class="figur" id="figur-m6c" markdown="span">
  [![Der beskrivelsen faller av. Tallets vei fra Statistikkbanken til et svar fra en KI-tjeneste](figurer/M6c.svg){ loading=lazy }](figurer/M6c.svg)
  <figcaption>Figur M6c. Der beskrivelsen faller av · <a href="figurer/M6c.svg" download>Last ned SVG</a></figcaption>
</figure>

### Fire scenarioer

Scenarioene er ikke spådommer. De er verktøy for å tenke.

| Scenario | Hva skjer | Styrke | Risiko |
| --- | --- | --- | --- |
| A Agenten som mellomledd | De fleste møter SSB-tall gjennom en KI-assistent, ikke på ssb.no | Tallene når mange flere | SSB mister kontakten med brukeren og kontrollen over konteksten |
| B Statistikken som anker | KI-tjenester henter offisiell statistikk direkte, med metadata, for å begrunne svarene sine | SSB blir en kilde maskinene stoler på | Krever maskinlesbare metadata av høy kvalitet. Ellers velges andre kilder |
| C KI som medprodusent | KI hjelper statistikere å skrive definisjoner, dokumentere datasett og finne avvik | Mer og jevnere dokumentasjon | Plausibel, men feil dokumentasjon. Ansvaret må være tydelig |
| D Stille forvitring | Tall sirkulerer mellom modeller og tjenester, og beskrivelsen faller av på veien | Ingen | Feil tolkning blir vanlig, og tilliten til statistikk svekkes |

Scenarioene utelukker ikke hverandre. Det mest sannsynlige er en blanding, og hvilken blanding avhenger delvis av hva SSB gjør.

<figure class="figur" id="figur-m6b" markdown="span">
  [![Fire scenarioer: plasser dem selv. Hvor sannsynlige er de, og hva betyr de for SSB?](figurer/M6b.svg){ loading=lazy }](figurer/M6b.svg)
  <figcaption>Figur M6b. Fire scenarioer: plasser dem selv · <a href="figurer/M6b.svg" download>Last ned SVG</a></figcaption>
</figure>

Til øvelsen finnes en [PowerPoint-foil der kortene A–D kan flyttes](nedlasting/M6b_arbeidsflate-med-kort.pptx) og en [tom arbeidsflate](figurer/M6b-tom.svg) til utskrift.

### Oppgaver og øvelser

1. **Spør en chatbot.** Still et spørsmål om sysselsatte i din kommune. Sammenlign svaret med Statistikkbanken. Hvilke metadata forsvant på veien?
2. **Skriv for en maskin.** Ta én variabeldefinisjon og skriv den om slik at en KI-agent kan bruke den riktig uten å lese noe annet. Hva måtte du legge til?
3. **Plasser scenarioene.** Plasser A–D på arbeidsflaten etter sannsynlighet og konsekvens for SSB. Diskuter der dere er uenige.
4. **Hvem eier feilen?** En KI-tjeneste presenterer et SSB-tall feil. Hvem har ansvaret: SSB, KI-selskapet eller brukeren? Hva kunne SSB ha gjort annerledes?

??? abstract "I sammenheng – for deg som kan mye fra før"

    Kapittel 6 speiler kapittel 2. Der handlet det om hvordan statistikkprodusenter skaper et felles språk for å forstå hverandre; her handler det om hvordan statistikken skal forstås av maskiner. MCP og Data Commons er KI-feltets svar på samme problem som GSIM og SDMX løste for statistikkfeltet. Løfte 5 fra kapittel 5 (åpent for maskiner) blir her et strategisk spørsmål. Kapittelet bør oppdateres oftere enn resten av materialet.

## Gi innspill {#innspill}

<section class="innspill" data-kap="k6" data-tittel="Kapittel 6 · I en KI-støttet verden" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Har SSB en egen MCP-tjeneste eller annen tilrettelagt KI-tilgang til Statistikkbanken?">
<legend>Har SSB en egen MCP-tjeneste eller annen tilrettelagt KI-tilgang til Statistikkbanken?</legend>
<div class="valg">
<label><input type="radio" name="k6.ks1.vurdering" value="stemmer" data-k="k6.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k6.ks1.vurdering" value="stemmer-ikke" data-k="k6.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="k6.ks1.vurdering" value="vet-ikke" data-k="k6.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k6.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er de fire scenarioene dekkende, eller mangler det et viktig scenario?">
<legend>Er de fire scenarioene dekkende, eller mangler det et viktig scenario?</legend>
<div class="valg">
<label><input type="radio" name="k6.ks2.vurdering" value="stemmer" data-k="k6.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k6.ks2.vurdering" value="stemmer-ikke" data-k="k6.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="k6.ks2.vurdering" value="vet-ikke" data-k="k6.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k6.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er illustrasjonen av hvor beskrivelsen faller av rimelig (M6c)?">
<legend>Er illustrasjonen av hvor beskrivelsen faller av rimelig (M6c)?</legend>
<div class="valg">
<label><input type="radio" name="k6.ks3.vurdering" value="stemmer" data-k="k6.ks3.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k6.ks3.vurdering" value="stemmer-ikke" data-k="k6.ks3.vurdering"> Må rettes</label>
<label><input type="radio" name="k6.ks3.vurdering" value="vet-ikke" data-k="k6.ks3.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k6.ks3.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er beskrivelsen av MCP, Data Commons og statistikkfellesskapets arbeid riktig og oppdatert?">
<legend>Er beskrivelsen av MCP, Data Commons og statistikkfellesskapets arbeid riktig og oppdatert?</legend>
<div class="valg">
<label><input type="radio" name="k6.ks4.vurdering" value="stemmer" data-k="k6.ks4.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k6.ks4.vurdering" value="stemmer-ikke" data-k="k6.ks4.vurdering"> Må rettes</label>
<label><input type="radio" name="k6.ks4.vurdering" value="vet-ikke" data-k="k6.ks4.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k6.ks4.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="k6.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="M6a">M6a Samme tall, to lesere</option><option value="M6b">M6b Fire scenarioer: plasser dem selv</option><option value="M6c">M6c Der beskrivelsen faller av</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="k6.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="k6.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="k6.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
