"""${{ values.name }}: a small web API created from the Backstage template."""
from fastapi import FastAPI

app = FastAPI(title="${{ values.name }}")


@app.get("/")
def root():
    return {"service": "${{ values.name }}", "status": "ok"}


@app.get("/healthz")
def healthz():
    return {"status": "healthy"}
