from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from sqlalchemy import create_engine, text

app = FastAPI(docs_url="/", redoc_url=None)

# Connexion à PostgreSQL (les variables correspondent au docker-compose)
DB_USER = "postgres"
DB_PASSWORD = "postgres"
DB_HOST = "db"   # Nom du service Docker
DB_PORT = "5432"
DB_NAME = "mydatabase"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)


# Endpoint racine avec message HTML
@app.get("/", response_class=HTMLResponse)
def root():
    return """
    <html>
        <head>
            <title>FastAPI Docker</title>
        </head>
        <body>
            <h1>Hello Docker !</h1>
            <p>Bienvenue sur mon FastAPI avec Docker.</p>
        </body>
    </html>
    """

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/users")
def get_users():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM users"))
        users = [dict(row) for row in result]
    return users