*[Read in English](README.en.md)*

# La casa, en dades

Comprar un pis costa molt més que el preu de l'anunci: ITP, notaria, registre, gestoria,
IBI, taxa de residus… i, amb hipoteca, cal tenir en efectiu prop d'**un terç del preu**.
Aquest sistema, fet amb [Claude](https://claude.ai), fa visibles aquests costos amagats per
a qualsevol pis de Catalunya, a qualsevol preu. Després t'ajuda a puntuar-lo amb els teus
criteris, a desar-lo en una taula de Notion i, si vols, a rebre cada vespre un correu amb
els pisos nous de les teves alertes. No cal saber programar.

> **In English.** A Claude-based toolkit that makes the hidden costs of buying a home in
> Catalonia visible (purchase tax, notary, IBI, the ~1/3 of the price needed in cash), at
> any price. One skill works out everything a flat or house really costs in any Catalan
> town and can add a personal 0–100 fit score. A second skill keeps every flat you look at
> in one Notion table (paste listings, or let it read your portal alert emails in Gmail),
> and an optional evening task emails you the new ones. No coding needed.
> [Full README in English](README.en.md).

```mermaid
flowchart LR
  A[Anuncis o alertes] --> B[Cost real]
  B --> C[Puntuació]
  C --> D[Taula de Notion]
  D --> E[Correu del vespre]
```

## Cinc passos, i pots parar a qualsevol

Cada pas s'afegeix a l'anterior. Fes només els que et facin falta: el primer ja és útil
sol.

| Pas | Què hi guanyes | Què et cal | Temps |
|---|---|---|---|
| [1 · El cost real](#1--el-cost-real-de-cada-pis) | Un informe amb tot el que costa cada pis | Claude, qualsevol pla | 5 min |
| [2 · La puntuació](#2--la-teva-puntuació) | Una puntuació de 0 a 100 amb els teus criteris | Res més | 10 min |
| [3 · La taula](#3--tots-els-pisos-en-una-taula) | Tots els pisos en una taula de Notion | Notion (el gratuït serveix) | 10 min |
| [4 · Les alertes](#4--les-alertes-dels-portals) | Claude llegeix les alertes dels portals | Gmail | 10 min |
| [5 · El correu del vespre](#5--el-correu-del-vespre) | Cada vespre, els pisos nous al teu correu | Un pla amb tasques programades | 5 min |

Instal·la-ho des d'un ordinador: pujar skills des del mòbil encara és complicat. Un cop
instal·lat, ho pots fer servir també des del mòbil.

Ja ho tenies instal·lat d'abans? Ves a [Actualitzar](#ja-ho-tenies-actualitza).

## 1 · El cost real de cada pis

Li dones un preu i un municipi (o enganxes un anunci, o uns quants) i et torna un informe
amb **tot el que costa comprar**: l'efectiu per tancar (entrada, ITP, notaria, registre,
gestoria, taxació), el cost mensual de tenir-lo, la hipoteca a 30 i a 20 anys, com canvia
la quota si el tipus puja o baixa, i una llista de comprovacions abans de signar.

👉 **[Mira un informe d'exemple](https://fauscynthia.github.io/la-casa-en-dades/example-report.html)**
(«289.000 € a Girona», un pis inventat, amb la puntuació d'una parella d'exemple).

Ho fa una *skill*: un paquet d'instruccions que li ensenya a Claude a fer una feina
concreta.

**Abans d'instal·lar-la: comprova-la tu**

La skill és només text: unes instruccions per a Claude i una plantilla d'informe, sense cap
programa. No es connecta a cap compte teu (ni Gmail, ni Notion, ni el banc). L'únic que
fa és buscar a internet els tipus municipals i obrir els anuncis que li passes, i et
deixa l'informe en un fitxer. No cal que te'n refiïs de paraula: demana a Claude que la
revisi. Descarrega el `.zip` (pas 1 de més avall), puja'l a un xat normal i escriu:

> «Abans d'instal·lar aquesta skill, llegeix tots els fitxers i explica'm en paraules
> senzilles què fa, si accedeix a res més del que diu i si hi veus res sospitós.»

Les instruccions són en anglès, però Claude et respondrà en català. Cap revisió no és una
garantia absoluta, però així no et cal fiar-te de mi. I fes-ho amb qualsevol skill que
instal·lis, no només amb aquesta.

**Passos**

1. Descarrega `catalonia-house-cost.zip` de la
   [pàgina de descàrregues](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
   **No el descomprimeixis.**
2. A Claude, ves a **Configuración → Capacidades** (en anglès, **Settings → Capabilities**)
   i comprova que *Crear y editar archivos* (*Create and edit files*) està activat (les
   skills ho necessiten).
3. Puja la skill: **Plugins → Skills → Añadir → Subir plugin → Subir** (en anglès,
   **Plugins → Skills → Add → Upload plugin → Upload**), i tria el `.zip`. Instal·la-la
   pujant el `.zip` sencer: no deixis que Claude la recreï a partir del text, perquè li
   faltarien la plantilla de l'informe i el perfil de criteris.
4. Obre un xat nou i escriu, per exemple: **«Quant costa un pis de 300.000 € a Girona?»**,
   o enganxa l'enllaç d'un anunci. La skill s'activa sola; no cal esmentar-la.
5. Obre l'informe i revisa tots els números.

## 2 · La teva puntuació

La mateixa skill, un cop li expliquis què busques, afegeix a l'informe de cada anunci una
**puntuació d'encaix de 0 a 100** amb els teus criteris: imprescindibles, criteris amb pes
i penalitzacions que només resten. La puntuació és teva i prou: no diu si el preu és just
i no toca cap número del cost. Fins que no configuris els teus criteris, la skill no
puntua: et recorda la frase per configurar-los.

**Passos**

1. En un xat nou, escriu **«configura els meus criteris»** i respon les preguntes.
2. Claude et torna `catalonia-house-cost.skill`, el mateix en `.zip`, i `scoring-profile.md`.
3. A Claude, ves a **Plugins → Skills**, obre *catalonia-house-cost* i tria **Subir nueva
   versión** (en anglès, **Upload new version**) per pujar-hi el `.skill`. Si no hi veus
   aquesta opció, esborra la skill i instal·la el `.zip` com al pas 1.
4. **Desa't el `scoring-profile.md`.** Si instal·les una versió nova de la skill, els
   criteris tornen a ser els d'exemple; amb aquest fitxer no et caldrà respondre-ho tot de nou.
5. En un xat nou, enganxa un anunci: l'informe porta ara la **puntuació d'encaix**.

Per canviar de criteris, torna a escriure «configura els meus criteris».

## 3 · Tots els pisos en una taula

Una segona skill, **property-alerts-digest**, desa tots els pisos que mires en una sola
taula de Notion, **«Seguiment de pisos»**: una fila per pis, amb l'informe de costos i la
puntuació d'encaix a dins. Salta els pisos que ja hi són i el mateix pis publicat en un
altre portal o per una altra agència. Les columnes **Estat** i **Notes** són teves: Claude
no les toca.

**Abans d'instal·lar-la: comprova-la tu.** Aquesta skill sí que es connecta a comptes teus:
escriu a la teva taula de Notion i, si arribes al pas 4, llegeix les alertes dels portals al
teu Gmail. Fes la mateixa revisió que al pas 1: puja el `.zip` a un xat normal i demana a
Claude que t'expliqui què fa i a què accedeix.

**Passos**

1. Descarrega `property-alerts-digest.zip` de la
   [pàgina de descàrregues](https://github.com/fauscynthia/la-casa-en-dades/releases/latest)
   i instal·la-la com al pas 1 (**pujant el `.zip` sencer**).
2. A Claude, connecta **Notion** (**Configuración → Conectores**; en anglès, **Settings →
   Connectors**).
3. En un xat nou, escriu **«crea el meu seguiment de pisos»**. Claude et pregunta on la vols
   i crea la taula.
4. Enganxa uns quants anuncis (enllaços o text, fins a 10 alhora) i escriu **«afegeix
   aquests pisos al seguiment»**.

Pots quedar-te aquí: només amb Notion, la taula ja funciona. Connecta Gmail quan hagis vist
com funciona.

## 4 · Les alertes dels portals

Si connectes Gmail, Claude llegeix les alertes d'idealista, habitaclia i fotocasa i en
desa els pisos a la taula. Tu escrius **«processa les alertes»**.

**Gmail, només de lectura.** La skill només busca i llegeix els correus d'alerta dels tres
portals: no envia, no esborra, no etiqueta i no toca cap altre correu. A la configuració del
connector de Gmail pots triar quines eines pot fer servir Claude: desactiva totes les que
envien o modifiquen correu, i Claude només podrà llegir.

Pas a pas (crear les alertes als portals i connectar Gmail):
**[docs/configurar-alertes.md](docs/configurar-alertes.md)**.

## 5 · El correu del vespre

Una tasca programada de Claude processa les alertes cada vespre i t'envia un correu amb els
pisos nous i els que han baixat de preu. Programa-la quan te'n refiïs.

Cal un pla de Claude que permeti tasques programades. Si el teu no ho permet, enganxa el
mateix text a mà en un xat cada vespre.

Per enviar-te el correu, la tasca necessita l'eina d'enviar de Gmail: deixa activada només
aquesta (les altres que envien o modifiquen correu, desactivades), i que et demani permís.
Desa la tasca en mode automàtic (Auto): així pot enviar quan s'executa. Envia un sol correu, a l'adreça que
tu hi posis.

Pas a pas: **[docs/tasca-programada.md](docs/tasca-programada.md)**.

## Ja ho tenies? Actualitza

**La skill de costos.** L'última versió aplica l'ITP del 7% a la compra d'un habitatge de
protecció oficial (VPO/HPO) de segona mà i et tracta de «tu».

1. Descarrega `catalonia-house-cost.skill` de la
   [pàgina de descàrregues](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
2. Puja'l amb **Subir nueva versión**, com al pas 2.
3. Els criteris tornen a ser els d'exemple. Escriu «configura els meus criteris», adjunta
   el `scoring-profile.md` que et vas desar i escriu **«fes servir aquests valors»**.
   Claude et torna la skill amb els teus criteris: torna-la a pujar.

Si no tens el `scoring-profile.md`, respon les preguntes de nou.

**La taula, les alertes i el correu** (passos 3 a 5) són nous: segueix-los tal com són.

## Què pots demanar

Claude respon en l'idioma en què li escriguis (català, castellà o anglès).

**Costos i puntuació**

- «Quant costa un pis de 320.000 € a Girona?»
- Enganxa l'enllaç o el text d'un anunci → l'informe complet.
- Enganxa **diversos anuncis o preus** alhora (fins a 10) → primer una taula resum, un pis
  per fila, i després tria de quins vols l'informe complet.
- «I amb un 30% d'entrada?» (refà l'informe amb l'entrada que diguis)
- «Comprar o llogar? El lloguer seria de 1.100 € al mes.»
- «Què he de comprovar abans de signar les arres?»
- «configura els meus criteris»

**La taula**

- «afegeix aquests pisos al seguiment» (amb enllaços o text enganxats)
- «processa les alertes», «processa les alertes d'ahir», «… d'aquesta setmana»
- «quantes alertes tinc?» (només compta, no toca res)
- «reprocessa 112757423» (refà un pis concret)

## Límits

- Calcula costos; no diu si el preu és just ni si et pots permetre la hipoteca amb els
  teus ingressos.
- Els tipus municipals (IBI, taxa de residus) només estan verificats per als municipis de
  la taula de la skill. Per a la resta, Claude els busca a les ordenances fiscals i en cita
  la font. Si no els troba, ho diu, dona una estimació marcada com a tal i et demana el
  rebut de l'IBI del venedor per donar-te el número exacte. **Mai s'inventa un tipus.**
- Si Claude no pot obrir l'enllaç d'un anunci, enganxa'n el text: funciona igual.
- La puntuació només es fa amb anuncis (o descripcions), no amb un preu i un municipi sols.
  Temps a peu i en cotxe, llum i obres són estimacions de l'anunci, marcades **(est.)**:
  comprova-les a la visita.
- **Habitaclia** no deixa obrir els seus anuncis des dels correus d'alerta, i Claude ho
  respecta. Aquests pisos queden com a «Cal enganxar» fins que enganxis l'enllaç del
  navegador.
- **No canviïs el nom de les columnes** de la taula: la skill les busca pel nom.
- Els pisos repetits es detecten per municipi, preu i m² (±5). Pot fallar algun cop:
  revisa els «Duplicat».

> **Avís.** És una estimació per planificar, no assessorament financer, fiscal ni legal, i
> no substitueix la gestoria. Les dades municipals es van verificar el 2026 i poden canviar.
> Confirma sempre les xifres amb una gestoria, la notaria o el teu banc.

## Les receptes

El sistema es va publicar recepta a recepta, al costat de la sèrie **«La casa, en dades»**.
Cada recepta explica una peça: què calcula, per què, i com fer-ho també en paper.

| | Recepta | Passos |
|---|---|---|
| 00 | [**Cada vespre m'arriben una pila d'alertes de pisos. Ja no les llegeixo.**](https://cyncuriosia.substack.com/p/filtrar-alertes-pisos-ia) · el problema, i com és el sistema | Res per instal·lar |
| 01 | [**El preu del pis no és el preu del pis**](https://cyncuriosia.substack.com/p/quant-costa-comprar-un-pis-catalunya) · el cost real de cada pis | 1 |
| 02 | [**Com puntuar un pis**](https://cyncuriosia.substack.com/p/com-puntuar-un-pis-ia) · els teus criteris | 2 |
| 03 | [**Tots els pisos en un sol lloc**](https://cyncuriosia.substack.com/p/seguiment-pisos-alertes-ia) · la taula de seguiment i la tasca del vespre | 3–5 |

## Contribuir

Saps el tipus d'IBI o la taxa de residus del teu municipi, amb la font oficial? Mira
[CONTRIBUTING.md](CONTRIBUTING.md). Per construir i provar el projecte: `python3 build.py`
i `node --test tests/*.test.mjs`.

## Llicència

[MIT](LICENSE): fes-ne el que vulguis, citant-ne l'origen.
