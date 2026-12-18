# NET — La pioggia che accende la rete

Installazione per un pannello 16:9 montato **in verticale**: il fotogramma è
1080×1920. Il pezzo è un **processo continuo**: le gocce cadono a caso, e dove
ogni goccia tocca il suolo apre una radicazione nuova e un processo di vita in
quel punto preciso. I processi si sommano: il terreno si riempie, la rete madre
si carica, e l'albero emerge dalla carica. Non c'è un inizio su nero e non c'è
un ciclo che si chiude: la pioggia continua.

## La goccia e l'impatto

La goccia che cade è **l'immagine data dall'autore**, incorporata nel file come
data URI: nessuna dipendenza esterna, nessuna richiesta di rete. Dalla PNG
originale (`assets/goccia-originale.png`) sono stati ricavati due pezzi:

- **il corpo** (`assets/goccia.png`), nella **posizione naturale**: il bulbo in basso
  che guida la caduta, la punta in alto che è la coda. Una goccia non può cadere
  con la punta: il punto di contatto col suolo è il fondo del bulbo. 271×430 px,
  quantizzato a 96 colori (5 KB);
- la **scala nel disegno**: nel fotogramma la goccia è piccola, 25 px all'inizio
  della caduta e 47 px all'impatto (il 2–4% della larghezza). L'impatto, l'onda
  e lo spruzzo sono ridotti con lei;
- **i tre trattini di scia** (`assets/scia1-3.png`), ritagliati dalla stessa
  immagine: durante la caduta restano indietro, a distanze crescenti dal corpo
  della goccia, e sbiadiscono con la distanza.

Lo script che genera tutto questo è `src/build-sprite.py`; l'HTML li riceve
come `data:image/png;base64`, quindi il file resta autonomo.

**L'impatto è la fase che apre il processo**, e ha una struttura sua:

| tempo dall'impatto | cosa succede |
|---|---|
| 0,00 s | il punto d'impatto si accende: alone radiale sulla superficie del suolo |
| 0,00–0,55 s | il lampo: anelli concentrici sul piano del suolo, e un lampo bianco in tutto il fotogramma |
| 0,00–1,35 s | l'onda: due anelli che si aprono sul piano del suolo |
| 0,00–1,40 s | lo spruzzo: le gocce rilanciate dal punto d'impatto |
| 0,45 s in poi | la fronte di bagnatura scende nella radicazione, e comincia il ciuffo di vita |

### Le foglie d'oro

Sulle cime degli alberi madre, e solo lì, comincia una crescita lenta: le
foglie d'oro appaiono una dopo l'altra, si allungano, e scendono dalla chioma
verso il basso.

- il colore è oro: `#e8b33c` e `#f8de9b`, la coppia più vicina all'oro puro
  che regga sulla superficie additiva del pezzo;
- la crescita è legata alla **carica della rete** (`kt`), non a un orologio: le
  foglie compaiono quando il ramo che le sostiene è già nato, e **quelle più in
  alto hanno sempre la precedenza** — la crescita parte dalle cime e scende;
- ogni foglia è una curva stilizzata (da 10 a 40 px) con la punta ricadente, e i
  ciuffi delle cime ne contengono dieci: circa 800 foglie in scena, disegnate con
  l'accumulatore di tratti, costano 0,25 ms per fotogramma.

### La luminescenza

La goccia non è un oggetto colorato: è una **sorgente di luce**.

- **in caduta**: un alone a due strati (largo, turchese e azzurro; stretto, quasi
  bianco) attorno al corpo, più un riflesso chiaro in alto sul gocciolone. Il
  tutto in composizione additiva, quindi la luce si somma a quella della rete.
- **all'impatto**: il centro brucia per mezzo secondo, l'alone si apre fino a
  100 px e l'onda sul piano del suolo esce in bianco-azzurro.
- **nella radicazione**: per 1,8 secondi la luce scende lungo i capillari appena
  nati, in bianco, e la fronte di bagnatura porta i colori della luminescenza
  (ambra, azzurro, viola, verde) verso l'esterno.
- **nello spruzzo**: le gocce rilanciate sono piccole luci che sfuggono al suolo.

### L'audio

Due suoni, non musica — e sono generati dal vivo dalla Web Audio API: nessun
file audio, il pezzo resta un file unico.

- **la caduta**: una nota (re minore pentatonico, scelta a caso) che scende
  insieme alla goccia e arriva a terra con lei, nel punto esatto dell'impatto;
  la durata del glide è la durata della caduta, `FALL`;
- **l'impatto**: un colpo morbido, rumore filtrato più un tonfo che scende;
- **la crescita delle radici**: grani brevi a caso — uno scricchiolio
  filtrato, e ogni tanto una nota di germoglio — che seguono la fronte di
  bagnatura, dai 0,1 ai 2,4 secondi dopo l'impatto;
- **le lucciole**: un campanello acuto al lampo, con una coda lunga — un suono
  del tutto diverso da quello delle gocce, che lì scende e qui suona;
- **il letto**: un drone basso che si carica come la rete, e una riverberazione
  generata sull'atto.

Ogni suono è casuale: la nota, il timbro, la posizione nello stereo. Ma è
sincronizzato: nasce con la goccia, e la crescita suona dove si vede crescere.

Il suono è **attivo per default**: parte da solo appena il browser lo
consente. Se non basta un tocco (è la regola dei browser, non del pezzo), il
pulsante **♪** nel cartiglio pulsa piano per dirti che manca un clic: un
tocco e il suono parte. Da lì in poi non serve più toccare nulla — il pezzo
suona da solo, e il ♪ lo spegne e lo riaccende (anche col tasto `A`).

### La boscaglia

La parte alta non resta mai vuota: è un sottobosco che si ispessisce a ogni
goccia, fino a diventare una boscaglia fitta.

- **felci** (42%): un foglione che si curva, con le foglioline ai due lati che
  si accorciano verso la punta;
- **fiori** (28%): un gambo e una corolla di cinque o sei petali, bianca o
  violetto pallido, con il cuore acceso;
- **rametti** (18%): arbusti con due rami e un germoglio;
- **erba** (12%): ciuffi sottili.

Ogni pianta ha la sua soglia: compare quando la rete ha ricevuto abbastanza
carica, e si sviluppa in un paio di gocce. Le 220 piante sono disposte a caso
ma in modo deterministico (seme fisso), quindi il pezzo resta identico e
riproducibile. Dopo la quarantesima goccia la boscaglia si ispessisce ancora,
fino a una volta e mezza.

### Le luminescenze della notte

Sopra la boscaglia galleggiano **80 luci**, metà verdi e metà rosse, a caso:
piccole, con un alone, e pulsanti con tempi diversi. Ognuna ha una
profondità propria — le lontane sono più grandi e più deboli, le vicine
piccole e luminose — e sono loro a dare il rilievo alla notte.

La caduta dura **1,7 secondi** (un altro 30% più lenta: in tutto il 50% più lenta
di quando la goccia era grande): la goccia viene rilasciata dal bordo alto del
fotogramma e accelera (moto quadratico), arrivando al suolo col bulbo in basso e
l'alone che si stringe. I tre trattini dell'asset restano dietro, sopra la coda. Ogni caduta è schedulata 0,85 secondi prima del suo
impatto, così il processo è davvero continuo e ogni impatto accende un punto
preciso, mai lo stesso.

## File

| file | cosa è |
|---|---|
| `index.html` | **la versione di installazione**: verticale 1080×1920, processo continuo |
| `NET-originale.html` | l'originale 16:9 in orizzontale, intatto (riferimento) |
| `src/serve.py` | server statico con supporto HTTP Range + endpoint `POST /_save` |
| `src/build-sprite.py` | ricava goccia e scia dalla PNG originale e produce i data URI |
| `assets/` | la PNG originale, gli sprite derivati e i data URI in JSON |
| `stills/` | fotogrammi del processo, 1080×1920 |
| `docs/contact-sheet.png` | provino di quattro momenti del processo |
| `docs/seq-caduta.png` | sei fotogrammi della goccia che cade |
| `docs/seq-foglie.png` | la crescita delle foglie d'oro sulle cime |
| `docs/seq-boscaglia.png` | il sottobosco che si infittisce: 60 s, 120 s, 240 s, 420 s, 600 s |
| `docs/seq-avvio.png` | l'avvio: nero, la goccia al centro, l'impatto, le prime radici |
| `docs/zoom-lucciole.png` | le lucciole tra i rami, ravvicinate |
| `docs/seq-impatto.png` | cinque fotogrammi dell'impatto, ravvicinati |

## Come si usa

```bash
cd NET && python3 src/serve.py 8732
# http://127.0.0.1:8732/NET.html
```

Il file si apre anche direttamente con un doppio clic: nessuna libreria, nessuna dipendenza.

| tasto | effetto |
|---|---|
| `P` | ferma e riprende il processo (nel cartiglio si vede PLAY o STOP) |
| `R` | ricomincia da capo, come RELOAD |
| `A` | accende e spegne il suono, come il pulsante ♪ (il suono è attivo per default) |
| `F` | schermo intero |

**PLAY**, **STOP** e **RELOAD** nel cartiglio sono cliccabili. PLAY e STOP
fermano e riprendono il processo: il comando attivo è illuminato, l'altro è
spento. Il fermo è un vero fermo: l'orologio del processo si arresta, e alla
ripresa tutto continua esattamente da dove si era interrotto, senza salti.

**RELOAD** ricomincia: cancella le generazioni, la carica e la boscaglia, e
torna al nero con una goccia che scende al centro. Il pezzo è deterministico,
quindi il riavvio dà sempre la stessa sequenza.

### Le lucciole

Tra i rami degli alberi volano **18 lucciole**: non seguono traiettorie, ma
somme di seni con fasi diverse — cioè un volo disordinato, diverso per ognuna,
che le porta a girare attorno al loro ramo senza mai fermarsi.

- **il lampo**: ogni lucciola pulsa con un ritmo proprio (3,5–7 secondi) e
  accende un nucleo giallo-verde con un alone morbido, disegnato una volta sola
  e poi riusato: così resta morbido e costa niente;
- **il suono**: al lampo corrisponde un **campanello** — una nota acuta (re
  minore, sopra l'ottava) con una coda lunga, a caso nell'intonazione e nello
  stereo. È un suono completamente diverso da quello delle gocce: lì scende,
  qui suona.

Le lucciole entrano nella scena gradualmente, come la boscaglia: compaiono
quando la rete ha ricevuto abbastanza carica.

### Il cartiglio

Sotto la riga restano tre cose e nient'altro: il titolo **NET**, i due comandi
**PLAY | STOP**, e la legenda dei nomi scientifici. Ogni testo scala con il
canvas (variabile `--k`), così il cartiglio resta proporzionato a qualunque
proiezione:

| elemento | corpo |
|---|---|
| `NET` | 25 px, Bodoni 72 Book, maiuscolo, spaziatura .44em |
| `BY ANDAREXGIARDINI 2027` | 11,5 px, la firma, a capo del titolo |
| `PLAY \| STOP \| RELOAD \| ♪` | 14 px, Georgia, spaziatura .22em |
| legenda | 14 px, maiuscolo; i nomi scientifici in corsivo, maiuscoletto spento |

La legenda sta su una riga sola e resta leggibile a distanza.

Parametri nell'indirizzo:

| parametro | effetto |
|---|---|
| `?t=23` | il processo parte dal secondo 23 |
| `?still=90` | un solo fotogramma fermo al secondo 90 (per stampa e verifica) |

## Come funziona

Un file unico, sei sezioni commentate.

1. **impianto** — `VW/VH` il fotogramma 1080×1920, `SS=2` il fattore di risoluzione
   interna (mai oltre 3840×2160 di pixel), la scala CSS `fit()` che adatta il canvas
   alla finestra mantenendo il 9:16 e scala anche il cartiglio.
2. **palette** — i colori in un oggetto `C`, identici a quelli dell'originale, più `LUM`,
   la tavolozza della luminescenza, e il **caso deterministico**: una sequenza pseudo
   casuale con seme fisso, così il pezzo è sempre identico e le stampe sono
   riproducibili.
3. **generazione** — `branch()` disegna lo scheletro delle radici madri con curve di
   Bezier; `grow()` genera la rete capillare centrale (tre generazioni); `initInk()`
   costruisce l'asse verticale e la scala di profondità.
4. **tracciato** — l'accumulatore `Path2D`: i tratti con lo stesso colore, spessore e
   opacità vengono raccolti e tracciati una volta sola.
5. **gocce** — `genera()` crea una caduta: `radicazione()` genera i capillari che
   nascono sotto il punto d'impatto, `ciuffo()` la vegetazione che nasce sopra,
   `spruzzo()` le gocce che l'impatto rilancia. `disegna()` disegna la generazione al
   tempo corrente: la goccia che cade (sprite e scia), l'impatto (alone, lampo, onda,
   spruzzo), la fronte di bagnatura che scende nella radicazione, il ciuffo che cresce
   e si dissolve lentamente.
6. **loop** — il ciclo infinito, la tastiera, il ridimensionamento.

### L'avvio

Il pezzo comincia sul **nero**. La prima goccia cade **al centro** del fotogramma
e impatta al secondo 1,7; la rete madre dorme fino a quel momento — la linea
del suolo, gli scheletri, la scala di profondità e le radici si accendono solo
dopo, e si svegliano in un secondo. Da lì comincia tutto: la radicazione, il
ciuffo, poi la boscaglia, poi l'albero, e i processi si sommano.

### Il ritmo

- Una goccia ogni **2,4–6,0 secondi**: la prima al centro, le altre in un punto
  casuale del fotogramma. La pioggia è fitta, e con lei la rete si carica prima,
  la boscaglia si infittisce prima e il sottobosco è più vivo.
- La caduta dura **1,7 secondi**, e l'impatto apre il processo.
- Ogni generazione vive **40 secondi**: 18 pieni, poi si dissolve in 22.
- Ogni generazione ha una radicazione propria (una rete di capillari che scende dal
  punto d'impatto) e un ciuffo proprio (alghe, muschi, steli, felci, un fungo).
- La rete madre non muore mai: si bagna sempre di più (`ink()` segue il numero di
  gocce cadute) e l'albero madre emerge dalla carica accumulata.

### La luminescenza della rete

Le radici non sono più di un colore: la luce le percorre a **bandi alternati**
(ambra, azzurro, viola, verde) che camminano verso l'esterno, nelle radici madri
e nelle radicazioni nuove.

## Il respiro e l'equilibrio

Tre correzioni, misurate, perché un'opera che gira per ore non si fermi.

**Il tempo.** La composizione cresce e si satura: misurato, la chioma si
blocca dopo 2 minuti, la boscaglia dopo 10, la copertura del fotogramma dopo
5. Da sola, la crescita-arresto rende il pezzo statico. Per questo il campo
**respira**: un'onda di quattro minuti attraversa la boscaglia, le foglie
d'oro, la rete madre e il sotterraneo, e ogni pianta, ogni ciuffo e ogni
ramo ha la sua fase, così il movimento passa a ondate e non tutti insieme.
Ogni generazione, inoltre, muore da sola dopo 48 secondi: il terreno non si
accumula senza fine. Nessun reset, nessun taglio — il processo continua.

**La caduta.** Il punto d'impatto non è più un punto a caso. Una goccia non
cade dove è appena caduta un'altra (30 px di respiro, per i 40 secondi in cui
una generazione è ancora viva) e le 9 zone della larghezza si riempiono a
turno: la zona in ritardo vince sempre. Prima: 13% delle coppie di gocce in
un minuto a meno di 60 px, zone sbilanciate di 11 impatti, bande vuote di
420 px. Ora: 8,8%, zone entro ±3, bande di 218 px.

**Senza JavaScript.** La pagina è un canvas: senza script resta il cartiglio.
Ora c'è anche un testo — titolo, firma, due righe sull'opera — in un blocco
`noscript` che si vede solo se lo script non parte, più una meta description
e un `h1` vero nel cartiglio. Chi arriva dal link e chi cerca il pezzo
trova il contesto.

## Stabilità (le tre cose che mandavano in crash il Mac)

1. **Niente ombre diffuse.** `shadowBlur` su centinaia di punti per fotogramma, con
   composizione additiva `lighter`, saturava la CPU: il watchdog di macOS faceva
   scattare il panic. Il bagliore è ora un secondo cerchio traslucido, e gli aloni
   sono gradienti radiali, non ombre.
2. **Il ridimensionamento non ricostruisce più nulla a ogni evento.** `fit()` scala
   subito, la geometria si ricostruisce 250 ms dopo che la finestra si è fermata, e la
   superficie del canvas non viene riaperta se le dimensioni non cambiano.
3. **Risoluzione interna fissa e limitata.** Non dipende dal `devicePixelRatio` (su un
   Retina il canvas era 4× più grande del previsto) e non supera mai 3840×2160.
4. **Il caso delle gocce è a 32 bit esatti.** Il vecchio generatore moltiplicava
   per 1103515245: il prodotto (4,7×10¹⁸) superava la precisione esatta del
   double, i bit bassi si perdevano e la sequenza finiva in un ciclo di due
   valori — le gocce cadevano sempre nello stesso punto a destra. Ora è uno
   xorshift32 (periodo 2³²−1) e la rete madre usa `Math.imul`, che moltiplica
   esattamente a 32 bit.

Costo misurato nel browser integrato: **2,19 ms per fotogramma** a processo pieno
(10 minuti: 176 gocce cadute, 15 generazioni vive, boscaglia al massimo,
lucciole accese), contro un limite di 16,7 ms.

## Stampe e fotogrammi

```bash
cd NET && python3 src/serve.py 8732 &
for T in 12 40 90 180; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
    --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=1080,1920 --virtual-time-budget=5000 \
    --screenshot="stills/t$T.png" \
    "http://127.0.0.1:8732/NET.html?still=$T"
done
```

I tempi delle cadute sono deterministici (`src/times.js` esegue il codice del
pezzo e restituisce l'elenco degli impatti e delle posizioni): il 1° impatto è
al secondo 1,70, e ogni goccia cade in un punto diverso, mai due volte lo
stesso a lungo andare.

## Installazione

- Il pannello è un 16:9 montato in verticale: il file proietta **1080×1920**.
- Risoluzione interna 2160×3840: copre la proiezione con margine per i tratti fini.
- Il processo non ha fine: si lascia girare nel browser in schermo intero. Se serve
  un video per un proiettore, conviene esportare un tratto lungo (10 minuti o più) e
  farlo girare in loop: il taglio è tanto meno visibile quanto più lungo è il tratto.
- Se serve un master in orizzontale per il montaggio: `ffmpeg -i verticale.mp4 -vf
  transpose=1 master_cw.mp4` (`transpose=2` per il verso opposto).
- Il cartiglio è in Bodoni 72 Book, scalato insieme al canvas.

## Uso su WordPress

`NET.html` è **autonomo**: nessuna libreria, nessun file esterno, audio generato
dal vivo. Si può quindi caricare su qualsiasi hosting e farlo girare dal suo
indirizzo.

**1. Carica il file.** WordPress → *Media → Aggiungi nuovo → Carica file* →
`NET.html`. Oppure via FTP/SFTP in `wp-content/uploads/2026/12/`. WordPress non
tocca i file .html caricati come media: non lo aprirà in anteprima, va bene.
Alternativa più pulita: caricalo in una sottocartella del tema o in
`/net/` alla radice del sito.

**2. Incorporalo.** Non incollandolo nel testo della pagina (l'HTML viene
filtrato e il `position:fixed` dello stage coprirebbe tutto il sito): usa un
blocco **HTML personalizzato** con un `iframe`.

<!-- Blocco "HTML personalizzato" (Aspetto → "HTML personalizzato") -->
<div style="max-width:560px;margin:0 auto;aspect-ratio:9/16;overflow:hidden;background:#000">
  <iframe src="https://tuosito.it/wp-content/uploads/2026/12/NET.html"
          style="width:100%;height:100%;border:0;display:block"
          loading="lazy" allow="autoplay" title="NET — installazione generativa"></iframe>
</div>

Per una **sala installazione a piena pagina** (il pezzo è pensato per essere
proiettato): `width:100vw; height:100vh; aspect-ratio:auto;` e l'iframe a
`position:fixed; inset:0;`.

**3. Note tecniche.**

- Lo stage è `position:fixed; inset:0` **relativo all'iframe**: dentro l'iframe
  funziona come in standalone, fuori coprirebbe la pagina.
- Il canvas si adatta con `fit()` tenendo il rapporto **9:16**
  (`min(innerWidth/1080, innerHeight/1920)`): l'iframe deve avere proporzioni
  verticali, altrimenti restano bande nere.
- **Audio**: nessun browser lo avvia da solo. All'ingresso l'audio è
  "sospeso" e il pulsante **♪** pulsa; il primo clic dentro l'iframe sblocca
  l'audio, poi **♪** lo spegne e lo riaccende. Se serve l'audio fin dalla
  prima interazione, aggiungi `allow="autoplay"` (già presente nell'esempio).
- **Performance**: la risoluzione interna è 2160×3840 (fattore 2). Su desktop
  regge; su telefono è pesante — per una versione mobile copia `NET.html` e
  porta `SS=2` a `SS=1`.
- Il seme è fisso (20261218): la prima goccia cade sempre al centro e la
  sequenza è identica a ogni visita. **RELOAD** (tasto `R`) ricomincia da capo.

**4. Materiali per il sito.** In `stills/` ci sono 28 fotogrammi 1080×1920
(`t*.png` = tratti del processo, `a*.png` = avvio, `g*.png` = boscaglia,
`m*.png` = miscandoli) e in `docs/` le tavole di lavoro: servono come
immagini del post, locandina o anteprima in formato verticale.
