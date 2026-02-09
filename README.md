You need 3 models:

Embedding model
BAAI/bge-large-en-v1.5

Re-ranker (critical)
BAAI/bge-reranker-large

LLM
GPT / Claude / local — doesn’t matter now


Should do now:

RUN BM25
docker run -p 9200:9200 -e "discovery.type=single-node" elasticsearch:8.12.0

Step 10 — justfile (developer quality of life)

Create justfile:

run:
    uvicorn app.main:app --reload

ingest:
    python app/ingestion/run.py

eval:
    python app/eval/run_eval.py