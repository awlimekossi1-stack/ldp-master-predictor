
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from main import analyser_match

app = FastAPI(
    title="LDP MASTER PREDICTOR",
    version="1.0.0"
)

class MatchRequest(BaseModel):
    equipe1: str
    equipe2: str
    cote1: float = Field(gt=1)
    cote_nul: float = Field(gt=1)
    cote2: float = Field(gt=1)

@app.get("/")
def accueil():
    return {
        "application": "LDP MASTER PREDICTOR",
        "statut": "Serveur actif"
    }

@app.post("/analyser")
def analyser(donnees: MatchRequest):
    try:
        return analyser_match(
            donnees.equipe1,
            donnees.equipe2,
            donnees.cote1,
            donnees.cote_nul,
            donnees.cote2
        )
    except ValueError as erreur:
        raise HTTPException(
            status_code=400,
            detail=str(erreur)
        )
