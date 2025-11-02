# Text-Analyze API

## Project Overview  
This project builds a micro service using Django and MongoDB. It allows you to:  
- Fetch a paragraph of 50 sentences from an external service, store it.  
- Tokenize and store words per paragraph, and maintain global word frequency.  
- Search stored paragraphs by multiple words using either “AND” or “OR” logic.  
- Retrieve the definitions of the top 10 most frequent words across all paragraphs.

## Code Structure  
project_root/
├── README.md
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── manage.py
├── project/ # Django project folder
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
└── api/ # Main application
├── init.py
├── db.py # MongoDB connection initialization
├── urls.py # Route definitions
├── controllers/ # Django view handlers (endpoints)
├── services/ # Business logic layer
├── repositories/ # Data access layer (MongoEngine models / queries)
├── models/ # MongoEngine Document definitions
└── utils/ # Utilities (e.g., text tokenization)

### Layer Responsibilities  
- **Models**: Define the MongoDB schema (Paragraph, Token, ParagraphToken).  
- **Repositories**: Encapsulate database operations, bulk inserts, searches.  
- **Services**: Implement business workflows (fetch & store paragraph, search logic, dictionary lookups).  
- **Controllers**: Expose HTTP endpoints for clients.  
- **db.py**: Initializes the MongoEngine connection at startup.

## System Setup  

### Prerequisites  
- Docker & Docker Compose.  
- Python 3.11 (or equivalent).  
- MongoDB (via Docker or remote URI).

### Setup Instructions  
1. Clone the repository.  
2. Configure environment variables if needed (e.g., `MONGO_URI`, `MONGO_DB`).  
3. Run the system using Docker:  
   ```bash
   docker compose up --build

### For local development without Docker:
python -m venv .venv
.venv\Scripts\activate     # On Windows
pip install -r requirements.txt
python manage.py runserver 0.0.0.0:8000

API Endpoints
Endpoint	Method	Description
/fetch/	POST	Fetches a paragraph (~50 sentences) from the external API, stores it, and returns it.
/search/	POST	Accepts JSON: `{"words": ["one","two"], "operator": "and"
/dictionary/	GET	Returns the top 10 words by frequency and their definitions.