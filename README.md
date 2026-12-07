# La casa, en dades

Comprar un pis costa molt més que el preu de l'anunci: ITP, notaria, registre, gestoria,
IBI, taxa de residus… i, amb hipoteca, cal tenir en efectiu prop d'**un terç del preu**.
Aquest sistema, fet amb [Claude](https://claude.ai), fa visibles aquests costos amagats per
a qualsevol pis de Catalunya, a qualsevol preu. Després t'ajuda a puntuar-lo amb els teus
criteris i a desar-lo en una taula de Notion. No cal saber programar.

Es publica per capítols, un cada setmana, al costat de la sèrie **«La casa, en dades»**.
Cada capítol afegeix una peça que funciona amb les anteriors.

> **In English.** A Claude-based toolkit that makes the hidden costs of buying a home in
> Catalonia visible (purchase tax, notary, IBI, the ~1/3 of the price needed in cash), at
> any price. Released one chapter a week alongside a Catalan newsletter series. Chapter 01 is a skill
> that works out everything buying a flat or house really costs in any Catalan town: cash to close,
> monthly cost, mortgage on 30 vs 20 years, rate sensitivity. Chapter 02 switches on a
> personal 0–100 fit score in the same skill: a short interview about your criteria, then
> every pasted listing is scored against them. Works on any Claude plan, including the
> free one. No accounts to connect, no coding needed.

```mermaid
flowchart LR
  A[Anuncis] --> B[Cost real]
  B --> C[Puntuació]
  C --> D[Taula de Notion]
```

## Capítols

| | Capítol | |
|---|---|---|
| 00 | **Cada vespre m'arriben una pila d'alertes de pisos. Ja no les llegeixo.** · el problema, i com és el sistema | 📖 [Recepta 00](https://cyncuriosia.substack.com/p/filtrar-alertes-pisos-ia) |
| 01 | **El preu del pis no és el preu del pis** · el cost real de cada pis | ✅ [Recepta 01](https://cyncuriosia.substack.com/p/quant-costa-comprar-un-pis-catalunya) |
| 02 | **Com puntuar un pis** · els teus criteris | ✅ [Recepta 02](https://cyncuriosia.substack.com/p/com-puntuar-un-pis-ia) |
| 03 | Tots els pisos en un sol lloc · la teva taula de seguiment | Properament |
| 04 | Ja no cal que les llegeixis · tot plegat, cada vespre | Properament |

El capítol 00 no té res per instal·lar: explica el problema i ensenya el sistema funcionant.

## Capítol 01 · El cost real de cada pis

📖 [Recepta 01](https://cyncuriosia.substack.com/p/quant-costa-comprar-un-pis-catalunya)

**Què fa**

Li dones un preu i un municipi (o enganxes un anunci, o uns quants) i et torna un informe
amb **tot el que costa comprar**: l'efectiu per tancar (entrada, ITP, notaria, registre,
gestoria, taxació), el cost mensual de tenir-lo, la hipoteca a 30 i a 20 anys, com canvia
la quota si el tipus puja o baixa, i una llista de comprovacions abans de signar. La
[Recepta 01](https://cyncuriosia.substack.com/p/quant-costa-comprar-un-pis-catalunya)
explica cada partida.

👉 **[Mira un informe d'exemple](https://fauscynthia.github.io/la-casa-en-dades/example-report.html)**
(«289.000 € a Girona», un pis inventat, amb la puntuació d'una parella d'exemple).

**Ingredients**

- **Claude**, amb qualsevol pla (també el gratuït), al web, a l'escriptori o al mòbil. Res
  més: cap compte per connectar.
- La skill de càlcul de costos, d'aquest repositori. Una *skill* és un paquet d'instruccions
  que li ensenya a Claude a fer una feina concreta.
- Un preu i un municipi, o un anunci sencer (o uns quants alhora).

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

**Passos (5 minuts)**

Instal·la-la des d'un ordinador. Pujar skills des del mòbil encara és complicat. Un cop
instal·lada, la pots fer servir també des del mòbil.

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

**Què pots demanar**

- «Quant costa un pis de 320.000 € a Girona?»
- Enganxa l'enllaç o el text d'un anunci → l'informe complet.
- Enganxa **diversos anuncis o preus** alhora (fins a 10) → primer una taula resum, un pis
  per fila, i després tria de quins vols l'informe complet.
- «I amb un 30% d'entrada?» (refà l'informe amb l'entrada que diguis)
- «Comprar o llogar? El lloguer seria de 1.100 € al mes.»
- «Què he de comprovar abans de signar les arres?»

Claude respon en l'idioma en què li escriguis (català, castellà o anglès).

**Límits**

- Calcula costos; no diu si el preu és just ni si et pots permetre la hipoteca amb els
  teus ingressos.
- Els tipus municipals (IBI, taxa de residus) només estan verificats per als municipis de
  la taula de la skill. Per a la resta, Claude els busca a les ordenances fiscals i en cita
  la font. Si no els troba, ho diu, dona una estimació marcada com a tal i et demana el
  rebut de l'IBI del venedor per donar-te el número exacte. **Mai s'inventa un tipus.**
- Si Claude no pot obrir l'enllaç d'un anunci, enganxa'n el text: funciona igual.

> **Avís.** És una estimació per planificar, no assessorament financer, fiscal ni legal, i
> no substitueix la gestoria. Les dades municipals es van verificar el 2026 i poden canviar.
> Confirma sempre les xifres amb una gestoria, la notaria o el teu banc.

## Capítol 02 · Com puntuar un pis

📖 [Recepta 02](https://cyncuriosia.substack.com/p/com-puntuar-un-pis-ia)

**Què fa**

La mateixa skill del capítol 01, un cop li expliquis què busques, afegeix a l'informe de
cada anunci una **puntuació d'encaix de 0 a 100** amb els teus criteris: imprescindibles,
criteris amb pes i penalitzacions que només resten. La puntuació és teva i prou: no diu
si el preu és just i no toca cap número del cost. La
[Recepta 02](https://cyncuriosia.substack.com/p/com-puntuar-un-pis-ia) explica el mètode, i com fer-ho en paper.

Fins que no configuris els teus criteris, la skill no puntua: et recorda la frase per
configurar-los.

**Passos (10 minuts, des d'un ordinador)**

1. **Si ja tenies la skill del capítol 01, actualitza-la.** Descarrega
   `catalonia-house-cost.skill` de la
   [pàgina de descàrregues](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
   A Claude, ves a **Plugins → Skills**, obre *catalonia-house-cost* i tria **Subir nueva
   versión** (en anglès, **Upload new version**) per pujar-hi el `.skill`. Si no hi veus
   aquesta opció, esborra la skill i instal·la el `.zip` com al capítol 01.
2. En un xat nou, escriu **«configura els meus criteris»** i respon les preguntes.
3. Claude et torna `catalonia-house-cost.skill`, el mateix en `.zip`, i `scoring-profile.md`.
   Puja el `.skill` com al pas 1.
4. **Desa't el `scoring-profile.md`.** Si instal·les una versió nova de la skill, els
   criteris tornen a ser els d'exemple; amb aquest fitxer no et caldrà respondre-ho tot de nou.
5. En un xat nou, enganxa un anunci: l'informe porta ara la **puntuació d'encaix**.

Per canviar de criteris, torna a escriure «configura els meus criteris».

**Límits**

- Només puntua anuncis (o descripcions), no un preu i un municipi sols.
- Temps a peu i en cotxe, llum i obres són estimacions de l'anunci, marcades **(est.)**.
  Comprova-les a la visita.

## Contribuir

Saps el tipus d'IBI o la taxa de residus del teu municipi, amb la font oficial? Mira
[CONTRIBUTING.md](CONTRIBUTING.md). Per construir i provar el projecte: `python3 build.py`
i `node --test tests/*.test.mjs`.

## Llicència

[MIT](LICENSE): fes-ne el que vulguis, citant-ne l'origen.
