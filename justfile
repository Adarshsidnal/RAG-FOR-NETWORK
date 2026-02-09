run:
    uvicorn app.main:app --reload

ingest:
    python -m app.ingestion.run

eval:
    python app/eval/run_eval.py
