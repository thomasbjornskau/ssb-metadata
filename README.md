# Metadata i SSB

En innføring i statistiske begreper og metadata i Statistisk sentralbyrå, med konseptfigurer og skjema for innspill til kvalitetssikringen. Publiseres med MkDocs Material på GitHub Pages.

## Struktur

- `verktoy/innhold.py` – all kapitteltekst, figurplassering, «I sammenheng» og kvalitetssikringspunktene. **Rediger her.**
- `verktoy/bygg.py` – lager `docs/*.md` og `docs/js/innspill-sporsmal.js` fra innhold.py. Kjør `cd verktoy && python bygg.py` etter endringer.
- `docs/figurer/` – SVG-figurene (1920 × 1080), navngitt etter figurkoden.
- `docs/nedlasting/` – PowerPoint og zip med alle figurene.
- `docs/js/innspill.js` – skjemaene. `docs/js/innspill-config.js` – repo og e-post for knappene «Send som sak på GitHub» og «Send på e-post». Tom verdi skjuler knappen.

## Lokalt

    pip install -r requirements.txt
    mkdocs serve

## Innspill

Svarene lagres i nettleserens localStorage under nøkkelen `metadata-i-ssb-innspill-v1`. Ingenting sendes før leseren selv velger det. Hvert felt har en stabil nøkkel (`k3.ks1.vurdering`). **Endrer du rekkefølgen på KS-punktene i innhold.py, havner allerede lagrede svar på feil spørsmål.** Legg nye punkter til nederst.
