from fastapi import FastAPI

app = FastAPI(title="PennyLessTrack API")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
