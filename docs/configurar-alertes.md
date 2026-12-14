*[Read in English](setup-alerts.en.md)*

# Configurar el seguiment de pisos

Amb la skill **property-alerts-digest**, tots els pisos que mires van a una sola taula de
Notion, cadascun amb el seu informe de costos i la puntuació d'encaix. Hi ha dues maneres
d'omplir-la:

- **Enganxant anuncis** (enllaços o text): no cal Gmail.
- **Amb les alertes dels portals** (opcional): Claude llegeix les alertes d'idealista,
  habitaclia i fotocasa del teu Gmail. Tu només escrius «processa les alertes».

## El que necessites

- Un compte de **Claude** amb les dues skills instal·lades: `catalonia-house-cost.zip` i
  `property-alerts-digest.zip` (mira el [README](../README.md), passos 1 i 3).
- Un compte de **Notion** (el gratuït ja serveix).
- Només per a les alertes: un compte de **Gmail** on les rebràs.

## Pas 1 — Connecta Notion a Claude

A Claude, ves a **Configuración → Conectores** (en anglès, **Settings → Connectors**) i
connecta **Notion** (et demanarà permís al teu compte). Gmail no cal encara: arriba al pas 5.

## Pas 2 — Crea la taula de seguiment

Obre un xat nou i escriu:

> **crea el meu seguiment de pisos**

Claude et preguntarà on la vols (en una pàgina de Notion o privada) i crearà la base de
dades **«Seguiment de pisos»** amb totes les columnes. Et donarà l'enllaç.

## Pas 3 — (Recomanat) Configura els teus criteris

Perquè cada pis tingui una puntuació d'encaix, escriu **«configura els meus criteris»** i
segueix les instruccions (et tornarà la skill actualitzada per pujar). Sense això, la taula
s'omple igualment però sense puntuació.

## Pas 4 — Afegeix els pisos que ja mires

Enganxa els enllaços (o el text de l'anunci) al xat, fins a 10 alhora, i escriu:

> **afegeix aquests pisos al seguiment**

Per a cada pis, Claude fa l'informe i crea una fila amb l'informe interactiu dins. Si un pis
ja hi és, o és el mateix pis publicat per una altra agència, no el repeteix. Si havies
afegit una fila a mà amb només l'enllaç, la completa.

## Pas 5 — (Opcional) Les alertes dels portals

Quan la taula ja et funcioni amb anuncis enganxats, connecta **Gmail** a
**Configuración → Conectores**, amb el compte on reps les alertes.

**Gmail, només de lectura.** La skill només busca i llegeix els correus d'alerta dels tres
portals: no envia, no esborra, no etiqueta i no toca cap altre correu. A la configuració del
connector de Gmail pots triar quines eines pot fer servir Claude: desactiva totes les que
envien o modifiquen correu i Claude només podrà llegir. (Si després fas el pas 6, hi
tornaràs a activar només la d'enviar.)

Per què només lectura: per provar el sistema no cal donar-li res més, i el que no pot fer
no ho pot fer per error.

1. A cada portal que facis servir, fes una cerca amb els teus filtres (zona, preu, m²…) i
   desa-la amb **avisos per correu**, enviats al Gmail connectat a Claude:
   - **idealista**: fes la cerca → «Guardar búsqueda» → activa els avisos per email.
   - **fotocasa**: fes la cerca → «Guardar búsqueda» / «Crear alerta».
   - **habitaclia**: fes la cerca → «Crear alerta».

   Com més ajustats els filtres, menys soroll.
2. Quan vulguis, escriu:

   > **processa les alertes**

   Claude llegeix les alertes des de l'última vegada que les va processar (la primera
   vegada, els últims 7 dies), salta els pisos que ja tens, i per a cada pis nou o rebaixat
   crea (o actualitza) una fila. Al final et dona una taula resum ordenada per puntuació.

També pots dir «processa les alertes d'ahir», «… d'aquesta setmana» o «reprocessa
112757423» per refer un pis concret. Per saber quantes en tens sense tocar res: «quantes
alertes tinc?».

## Pas 6 — (Opcional) Cada vespre, sense fer res

Quan ja te'n refiïs, una tasca programada de Claude pot processar les alertes cada vespre
i enviar-te un correu amb els pisos nous: **[tasca-programada.md](tasca-programada.md)**.
És l'únic pas que fa servir l'eina d'enviar de Gmail: activa només aquesta, i que et demani
permís. La tasca, en mode automàtic (Auto), pot enviar el resum quan s'executa.

## Coses a saber

- **Habitaclia: hauràs d'enganxar l'enllaç.** Habitaclia no permet l'accés automàtic als
  seus anuncis des dels correus (ho indica al seu `robots.txt`) i Claude ho respecta.
  Aquests pisos queden com a «Cal enganxar»: obre l'enllaç que et dona Claude, copia
  l'adreça del navegador i enganxa-la al xat (en pots enganxar diverses alhora).
- **Pisos repetits.** El mateix pis sovint surt en diversos portals o agències. Si
  coincideixen municipi, preu i m² (±5), es marca com a «Duplicat» i no es repeteix
  l'informe.
- **No canviïs el nom de les columnes** de la taula. La skill les busca pel nom. Les
  columnes **Estat** i **Notes** són teves: Claude només posa «Nou» quan crea la fila i no
  les toca mai més.
- **Ús responsable.** La skill només obre els anuncis que li dones o que t'arriben per
  alerta, un per un, com faries tu. Respecta les condicions d'ús de cada portal.

## Si alguna cosa falla

| Missatge | Què fer |
|---|---|
| «No trobo la taula» | Escriu «crea el meu seguiment de pisos», o comprova que la base de dades es diu exactament «Seguiment de pisos». |
| «Falten columnes: …» | Torna-les a anomenar com eren a Notion. |
| «Cal el connector de Notion» | Pas 1. |
| «No tinc accés a Gmail» | Només cal per a les alertes: connecta'l (pas 5) o enganxa els anuncis (pas 4). |
| «Cal la skill catalonia-house-cost» | Instal·la `catalonia-house-cost.zip`. |
| Un pis d'idealista queda «Cal enganxar» | El portal ha bloquejat la lectura aquell cop; enganxa l'enllaç o el text de l'anunci, o torna-ho a provar més tard. |
