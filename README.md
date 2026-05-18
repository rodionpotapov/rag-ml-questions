# RAG ML Questions

RAG-сервис для ответов на вопросы по PDF-конспектам по ML/DL.

## Что делает проект

Проект строит базу знаний из PDF-файлов и отвечает на вопросы по найденным фрагментам.

Пайплайн:

```text
PDF -> parsing -> chunks -> embeddings -> Qdrant -> retrieval -> Ollama LLM -> answer
```

## Стек

- Python
- FastAPI
- PyMuPDF
- sentence-transformers
- Qdrant
- Ollama
- ClickHouse
- DVC
- Docker Compose

## Основные компоненты

- `app/rag/pdf_parser.py` - парсинг PDF по страницам
- `app/rag/chunker.py` - нарезка текста на chunks
- `app/rag/embedder.py` - построение embeddings
- `app/rag/vector_store.py` - работа с Qdrant
- `app/rag/retriever.py` - поиск релевантных chunks
- `app/rag/generator.py` - генерация ответа через Ollama
- `app/rag/pipeline.py` - общий RAG pipeline
- `app/logging/clickhouse_logger.py` - логирование запросов в ClickHouse

## Запуск локально

Поднять инфраструктуру:

```bash
docker compose up -d qdrant clickhouse ollama
```

Скачать LLM:

```bash
docker exec -it rag_ollama ollama pull qwen2.5:1.5b-instruct
```

Запустить API локально:

```bash
PYTHONPATH=. python -m uvicorn app.main:app --reload
```

Проверка:

```bash
curl http://127.0.0.1:8000/health
```

Запрос:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "что такое BERT?"}'
```

## DVC pipeline

Запуск полного пайплайна обработки данных:

```bash
dvc repro
```

Стадии:

```text
parse_pdf -> make_chunks -> build_embeddings -> upload_qdrant
```

## Docker Compose

Полный запуск всех сервисов:

```bash
docker compose up --build
```

На машинах с 8 GB RAM полный запуск может быть тяжёлым. Для разработки лучше запускать API локально, а Qdrant/ClickHouse/Ollama через Docker.

## API

### GET `/health`

Проверка работы сервиса.

### POST `/ask`

Пример body:

```json
{
  "question": "чем отличается L1 регуляризация от L2 регуляризации?"
}
```

Пример ответа:

```json
{
  "answer": "...",
  "sources": [
    {
      "file_name": "конспект по курсу.pdf",
      "page_number": 29,
      "score": 0.67
    }
  ]
}
```

## Логи

Запросы логируются в ClickHouse в таблицу `rag_logs`.

Проверка логов:

```bash
curl "http://localhost:8123/?user=default&password=password&query=SELECT%20timestamp,question,status,latency_ms%20FROM%20rag_logs%20ORDER%20BY%20timestamp%20DESC%20LIMIT%205"
```

## Ограничения

- Картинки из PDF не обрабатываются
- Качество ответа зависит от качества найденных chunks
- Локальная LLM `qwen2.5:1.5b-instruct` лёгкая, но может ошибаться
- На слабых машинах генерация может быть медленной
