# Contributing

*(Català: les contribucions més útils són tipus d'IBI i taxes de residus municipals amb
font oficial. Pots obrir una issue en català amb el municipi, la xifra, l'enllaç a
l'ordenança i l'any.)*

## Municipal tax data (most useful)

The skill's accuracy depends on the **Municipal data table** in
`skills/catalonia-house-cost/SKILL.md`. To add or fix a town:

1. Find the current-year *Ordenances Fiscals*. See
   [docs/verifying-municipal-data.md](docs/verifying-municipal-data.md) for where to look
   and the traps (wrong-town PDFs are common).
2. Open an issue with: municipality, comarca, urban IBI rate, domestic waste tax, a link
   to the official source, and the year on the document.
3. **No source, no number.** Leave `—` rather than an estimate. Mark anything approximate
   `(est.)` and say why in the Notes column.

## Pull requests

Pull requests aren't merged here. This repository is published from a separate working
copy, so a merged change would be overwritten by the next chapter. Open an issue instead
(bug, wrong number, unclear step) and I'll add the change with its source.
