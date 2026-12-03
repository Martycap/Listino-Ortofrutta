# Listino Ortofrutta

Microservizio REST per l'estrazione automatica di informazioni da listini ortofrutticoli in formato PDF.

La soluzione utilizza:

- **Docling** per l'estrazione del testo e la ricostruzione delle tabelle in formato Markdown.
- **Chunking strutturale e retrieval testuale** per individuare le sezioni pertinenti del documento.
- **Qwen2.5-3B-Instruct (GGUF Q4_K_M)** per l'estrazione delle informazioni mediante inferenza locale.
- **FastAPI** per esporre il servizio tramite API REST.
- **Cache SHA-256** per evitare la riconversione dei PDF già elaborati.

## Prerequisiti

- Docker
- Connessione Internet per il download iniziale dei modelli.

## Configurazione

Le configurazioni del servizio e del modello LLM sono definite nel file `.env`.

I modelli vengono scaricati, se non già disponibili, e inizializzati automaticamente durante l'avvio dell'applicazione.

## Build dell'immagine Docker

```bash
docker build -t listino-extractor .
```

## Avvio del container

```bash
docker run -p 8000:8000 --env-file .env listino-extractor
```

## Avvio con volumi persistenti

Per mantenere i modelli scaricati e la cache documentale anche in seguito alla rimozione del container, eseguire il seguente comando:

```
docker run --rm --name listino-extractor `
  -p 127.0.0.1:8000:8000 `
  --env-file .env `
  -v listino-ortofrutta-mandorle_model-cache:/models `
  -v listino-data:/app/data `
  listino-extractor
```

## Utilizzo dell'API

La documentazione Swagger è disponibile all'indirizzo:

http://localhost:8000/docs

### POST /v1/extract

Permette di caricare un documento PDF e specificare le informazioni da estrarre.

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

## Personalizzazione

Il prompt utilizzato per l'estrazione delle informazioni è personalizzabile modificando il file `prompts/extraction.txt`.

L'intera elaborazione viene eseguita localmente nel container, senza utilizzare API di inferenza esterne.