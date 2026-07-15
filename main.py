from fastapi import FastAPI

app = FastAPI(title="linker-fastapi")


@app.get("/health")
def health():
    return {"status": "ok"}
