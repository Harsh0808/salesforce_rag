# Salesforce RAG System

A production-ready RAG (Retrieval-Augmented Generation) system for Salesforce Knowledge Articles.

## Project Structure

- **app/**: Main application code
  - **salesforce/**: Salesforce API integration
  - **ingestion/**: Data ingestion and processing
  - **embeddings/**: Vector embeddings and storage
  - **retrieval/**: Document retrieval logic
  - **llm/**: LLM integration
  - **api/**: FastAPI endpoints
- **data/**: Data storage
- **scripts/**: Utility scripts
- **tests/**: Test suite

## Setup

1. Copy .env.example to .env and fill in your credentials
2. Install dependencies: `pip install -r requirements.txt`
3. Run with Docker: `docker-compose up`

## Usage
`ash
# Start the API server
python -m app.main

# Ingest Salesforce data
python scripts/ingest_salesforce.py

# Rebuild vector index
python scripts/rebuild_index.py
`

## API Endpoints

- POST /ask - Ask a question
- GET /health - Health check
- POST /reindex - Rebuild the index

## License

MIT
