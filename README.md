# Listino Ortofrutta

Microservizio REST per l'estrazione automatica di informazioni da listini ortofrutticoli in formato PDF.

La soluzione utilizza:

- **Docling** per l'estrazione del testo e la ricostruzione delle tabelle in formato Markdown.
- **Chunking strutturale e retrieval testuale** per individuare le sezioni pertinenti del documento.
- **Qwen2.5-3B-Instruct (GGUF Q4_K_M)** per l'estrazione delle informazioni mediante inferenza locale.
- **FastAPI** per esporre il servizio tramite API REST.
- **JSON Schema** per la generazione di risposte strutturate.
- **Cache SHA-256** per evitare la riconversione dei PDF già elaborati.

## Prerequisiti

- Docker.
- Connessione Internet per il download iniziale dei modelli.

## Struttura del progetto

Il codice sorgente è organizzato nei seguenti package:

| Package | Responsabilità |
|---|---|
| `api` | Endpoint REST e gestione del ciclo di vita dell'applicazione |
| `models` | Download e caricamento dei modelli |
| `services` | Estrazione ed elaborazione documentale |
| `processing` | Chunking, retrieval e costruzione del prompt |
| `storage` | Gestione della cache documentale |

## Configurazione

Le configurazioni applicative sono centralizzate nel file `src/listino_extractor/config.py` e possono essere sovrascritte mediante variabili d'ambiente.

Il download e l'inizializzazione dei modelli sono gestiti automaticamente attraverso il lifespan di FastAPI.

## Build dell'immagine Docker

```bash
docker build -t listino-extractor .
```

## Avvio del container

```bash
docker run -p 8000:8000 listino-extractor
```

## Avvio con volumi persistenti

Per mantenere i modelli scaricati e la cache documentale anche in seguito alla rimozione del container, eseguire il seguente comando (PowerShell):

```powershell
docker run --rm --name listino-extractor `
  -p 127.0.0.1:8000:8000 `
  -v listino-ortofrutta-mandorle_model-cache:/models `
  -v listino-data:/app/data `
  listino-extractor
```

I volumi consentono di conservare:

- `/models`: modelli Docling e LLM.
- `/app/data`: documenti PDF e Markdown generati.


## Utilizzo dell'API

La documentazione Swagger è disponibile all'indirizzo:

http://localhost:8000/docs

### POST /v1/extract

Permette di caricare un documento PDF e specificare le informazioni da estrarre.

Content-Type: `multipart/form-data`

| Parametro | Descrizione |
|---|---|
| `file` | Documento PDF |
| `product` | Prodotto da ricercare |
| `fields` | Elenco delle chiavi da estrarre |

**Esempio di richiesta:**

- product: `massa dolce originaria`
- fields: `min`, `max`

**Esempio di risposta:**

```json
{
  "min": "8.400,00",
  "max": "8.700,00"
}
```

### GET /health

Permette di verificare lo stato del servizio.

## Cache documentale

Ogni PDF caricato viene identificato mediante il calcolo del suo hash SHA-256.

Se il Markdown associato è già presente nella cache, viene riutilizzato senza eseguire nuovamente Docling.

## Personalizzazione

Il prompt utilizzato per l'estrazione delle informazioni è personalizzabile modificando il file `prompts/extraction.txt`.

Il modello LLM e i parametri di inferenza sono configurabili attraverso il file `config.py` oppure mediante variabili d'ambiente.

L'intera elaborazione viene eseguita localmente nel container, senza utilizzare API di inferenza esterne.