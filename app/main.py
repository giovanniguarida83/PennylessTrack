from fastapi import FastAPI

app = FastAPI(title="PennilessTrack")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
