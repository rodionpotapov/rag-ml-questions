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

## Быстрый запуск

Клонировать проект:

```bash
git clone https://github.com/rodionpotapov/rag-ml-questions.git
cd rag-ml-questions
```

Положить PDF-файлы в папку:

```text
data/raw/
```

Запустить весь проект:

```bash
docker compose up --build
```

При первом запуске сервис автоматически:

```text
1. поднимет Qdrant
2. поднимет ClickHouse
3. поднимет Ollama
4. скачает LLM
5. распарсит PDF
6. нарежет текст на chunks
7. построит embeddings
8. загрузит embeddings в Qdrant
9. запустит FastAPI
```

API будет доступно здесь:

```text
http://127.0.0.1:8000/docs
```

Проверка:

```bash
curl http://127.0.0.1:8000/health
```

Пример запроса:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "что такое BERT?"}'
```

## API

### GET `/health`

Проверка работы сервиса.

Ответ:

```json
{
  "status": "ok"
}
```

### POST `/ask`

Body:

```json
{
  "question": "чем отличается L1 регуляризация от L2 регуляризации?"
}
```

Ответ:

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

## DVC pipeline

DVC pipeline запускается автоматически при старте контейнера `api`.

Ручной запуск:

```bash
dvc repro
```

Стадии:

```text
parse_pdf -> make_chunks -> build_embeddings -> upload_qdrant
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
- Первый запуск может быть долгим из-за скачивания модели и построения embeddings
- На машинах с 8 GB RAM полный Docker Compose может работать медленно
