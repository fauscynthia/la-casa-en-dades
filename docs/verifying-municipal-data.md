# Verifying municipal tax data

How to fill or refresh rows of the **Municipal data table** in
`skills/catalonia-house-cost/SKILL.md`. Two numbers per town:

1. **Urban IBI rate**: the *tipus de gravamen* for *béns immobles urbans*, a percentage
   (e.g. `0,88 %`). Ignore the rústica and "característiques especials" lines.
2. **Domestic waste tax**: the annual € for a normal *habitatge / domicili particular*
   (*taxa de residus / escombraries*). If tiered by cadastral value or dwelling size,
   record the range low → high.

## The rule

**Never invent or assume a rate.** Only write a figure with its **source and year**. If it
can't be confirmed, leave `—`: the skill then searches at runtime or asks the user for the
seller's IBI receipt. A wrong number that looks authoritative is worse than a blank.

## Where to look

- Larger towns (Girona, Sabadell, Terrassa…) publish their *Ordenances Fiscals* on their own
  site.
- Many small towns publish at
  `seu-e.cat/ca/web/<municipi>/govern-obert-i-transparencia/accio-de-govern-i-normativa/normativa-plans-i-programes/ordenances-fiscals`.
- IBI: *Ordenança fiscal núm. 1* → "Tipus de gravamen". Waste: the *residus /
  escombraries* ordinance → "Quota tributària" → habitatge.

## Gotchas

- **seu-e.cat "Tipus impositius" pages are JavaScript-rendered** (from the MUNICAT
  registry). A static fetch shows "0 registres carregats". Open them in a browser, or read
  the ordinance PDF.
- **Web search misattributes seu-e.cat PDFs.** Document IDs are shared across towns, so
  search confidently returns another municipality's ordinance (real cases: a "Matadepera
  IBI" PDF was Badalona's; an "Altafulla waste tax" PDF was Viladecans'). **Always confirm
  the municipality name printed inside the PDF.**
- Some council sites have TLS certificate errors that block automated fetching; a browser
  can click through.
- **Idescat** publishes IBI base/quota/receipts per municipality but not the rate.
- Full ordinance PDFs are long; reading two numbers off the page in a browser is quicker.

## Still pending (as of 2026)

Both IBI and waste `—`: Sarrià de Ter, Quart, Vilablareix, Fornells de la Selva, Sant Julià
de Ramis, Sant Gregori, Celrà, Juià (Gironès); Badia del Vallès, Polinyà (Vallès Occidental).

Partial: Salt (waste), Sant Quirze del Vallès (waste), Barberà del Vallès (waste),
Castellar del Vallès (IBI is a 2024 press figure; waste), Terrassa (full waste tariff by
property type), Altafulla (IBI is an estimate; waste), Matadepera and Bellaterra/Cerdanyola
(confirm against the current ordinance text).
