# La casa, en dades

Comprar un pis costa molt més que el preu de l'anunci: ITP, notaria, registre, gestoria,
IBI, taxa de residus… i, amb hipoteca, cal tenir en efectiu prop d'**un terç del preu**.
Aquest sistema, fet amb [Claude](https://claude.ai), fa visibles aquests costos amagats per
a qualsevol pis de Catalunya, a qualsevol preu. Després us ajuda a puntuar-lo amb els vostres
criteris i a desar-lo en una taula de Notion. No cal saber programar.

Es publica per capítols, un cada setmana, al costat de la sèrie **«La casa, en dades»**.
Cada capítol afegeix una peça que funciona amb les anteriors.

> **In English.** A Claude-based toolkit that makes the hidden costs of buying a home in
> Catalonia visible (purchase tax, notary, IBI, the ~1/3 of the price needed in cash), at
> any price. Released one chapter a week alongside a Catalan newsletter series. Chapter 01 is a skill
> that works out everything buying a flat or house really costs in any Catalan town: cash to close,
> monthly cost, mortgage on 30 vs 20 years, rate sensitivity. Works on any Claude plan,
> including the free one. No accounts to connect, no coding needed.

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
| 02 | Com puntuar un pis · els vostres criteris | Properament |
| 03 | Tots els pisos en un sol lloc · la vostra taula de seguiment | Properament |
| 04 | Ja no cal que les llegiu · tot plegat, cada vespre | Properament |

El capítol 00 no té res per instal·lar: explica el problema i ensenya el sistema funcionant.

## Capítol 01 · El cost real de cada pis

📖 [Recepta 01](https://cyncuriosia.substack.com/p/quant-costa-comprar-un-pis-catalunya)

**Què fa**

Li doneu un preu i un municipi (o enganxeu un anunci, o uns quants) i us torna un informe
amb **tot el que costa comprar**:

- l'**efectiu que necessiteu per tancar**: entrada (20%), ITP (a Catalunya, per a segona mà,
  un 10% fins a 600.000 € i més per trams a partir d'aquí, sobre el preu o sobre el valor
  de referència del Cadastre si és més alt), i notaria,
  registre, gestoria i taxació. En un pis de 300.000 € amb hipoteca, uns **92.400 €**: un
  terç del preu. A més, recomana un **coixí d'un 2–3%** per a imprevistos;
- el **cost mensual** de tenir-lo: hipoteca, IBI, taxa de residus, comunitat, assegurança de
  la llar i una reserva per al manteniment, separant el que surt del compte cada mes dels
  rebuts anuals i els diners que convé apartar;
- amb un 20% d'**entrada** (o la que li digueu), la hipoteca a **30 i a 20 anys**, una al
  costat de l'altra amb els interessos totals, i com canvia la quota si el **tipus
  d'interès** puja o baixa;
- una **llista de comprovacions** abans de signar res.

L'informe és un fitxer que obriu al navegador.

👉 **[Mireu un informe d'exemple](https://fauscynthia.github.io/la-casa-en-dades/example-report.html)**
(«289.000 € a Girona», un pis inventat). Inclou la puntuació d'encaix d'una parella
d'exemple; la vostra arriba al capítol 02.

**Ingredients**

- **Claude**, amb qualsevol pla (també el gratuït), al web, a l'escriptori o al mòbil. Res
  més: cap compte per connectar.
- La skill de càlcul de costos, d'aquest repositori. Una *skill* és un paquet d'instruccions
  que li ensenya a Claude a fer una feina concreta.
- Un preu i un municipi, o un anunci sencer (o uns quants alhora).

**Abans d'instal·lar-la: comproveu-la vosaltres**

La skill és només text: unes instruccions per a Claude i una plantilla d'informe, sense cap
programa. No es connecta a cap compte vostre (ni Gmail, ni Notion, ni el banc). L'únic que
fa és buscar a internet els tipus municipals i obrir els anuncis que li passeu, i us
deixa l'informe en un fitxer. No cal que us en refieu de paraula: demaneu a Claude que la
revisi. Descarregueu el `.zip` (pas 1 de més avall), pugeu-lo a un xat normal i escriviu:

> «Abans d'instal·lar aquesta skill, llegeix tots els fitxers i explica'm en paraules
> senzilles què fa, si accedeix a res més del que diu i si hi veus res sospitós.»

Les instruccions són en anglès, però Claude us respondrà en català. Cap revisió no és una
garantia absoluta, però així no us cal fiar-vos de mi. I feu-ho amb qualsevol skill que
instal·leu, no només amb aquesta.

**Passos (5 minuts)**

Instal·leu-la des d'un ordinador. Pujar skills des del mòbil encara és complicat. Un cop
instal·lada, la podeu fer servir també des del mòbil.

1. Descarregueu `catalonia-house-cost.zip` de la
   [pàgina de descàrregues](https://github.com/fauscynthia/la-casa-en-dades/releases/latest).
   **No el descomprimiu.**
2. A Claude, aneu a **Configuración → Capacidades** (en anglès, **Settings → Capabilities**)
   i comproveu que *Crear y editar archivos* (*Create and edit files*) està activat (les
   skills ho necessiten).
3. Pugeu la skill: **Plugins → Skills → Añadir → Subir plugin → Subir** (en anglès,
   **Plugins → Skills → Add → Upload plugin → Upload**), i trieu el `.zip`. Instal·leu-la
   pujant el `.zip` sencer: no deixeu que Claude la recreï a partir del text, perquè li
   faltarien la plantilla de l'informe i el perfil de criteris.
4. Obriu un xat nou i escriviu, per exemple: **«Quant costa un pis de 300.000 € a Girona?»**,
   o enganxeu l'enllaç d'un anunci. La skill s'activa sola; no cal esmentar-la.
5. Obriu l'informe i reviseu tots els números.

**Què podeu demanar**

- «Quant costa un pis de 320.000 € a Girona?»
- Enganxeu l'enllaç o el text d'un anunci → l'informe complet.
- Enganxeu **diversos anuncis o preus** alhora (fins a 10) → primer una taula resum, un pis
  per fila, i després trieu de quins voleu l'informe complet.
- «I amb un 30% d'entrada?» (refà l'informe amb l'entrada que digueu)
- «Comprar o llogar? El lloguer seria de 1.100 € al mes.»
- «Què he de comprovar abans de signar les arres?»

Claude respon en l'idioma en què li escriviu (català, castellà o anglès).

**Límits**

- Calcula costos; no diu si el preu és just ni si us podeu permetre la hipoteca amb els
  vostres ingressos.
- Els tipus municipals (IBI, taxa de residus) només estan verificats per als municipis de
  la taula de la skill. Per a la resta, Claude els busca a les ordenances fiscals i en cita
  la font. Si no els troba, ho diu, dona una estimació marcada com a tal i us demana el
  rebut de l'IBI del venedor per donar-vos el número exacte. **Mai s'inventa un tipus.**
- Si Claude no pot obrir l'enllaç d'un anunci, enganxeu-ne el text: funciona igual.

> **Avís.** És una estimació per planificar, no assessorament financer, fiscal ni legal, i
> no substitueix la gestoria. Les dades municipals es van verificar el 2026 i poden canviar.
> Confirmeu sempre les xifres amb una gestoria, la notaria o el vostre banc.

## Contribuir

Sabeu el tipus d'IBI o la taxa de residus del vostre municipi, amb la font oficial? Mireu
[CONTRIBUTING.md](CONTRIBUTING.md). Per construir i provar el projecte: `python3 build.py`
i `node --test tests/*.test.mjs`.

## Llicència

[MIT](LICENSE): feu-ne el que vulgueu, citant-ne l'origen.
