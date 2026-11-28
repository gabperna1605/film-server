from fastapi import FastAPI, HTTPException

app = FastAPI()

film_db = [
    {"id": 1, "titolo": "Inception", "regista": "Christopher Nolan", "anno": 2010, "genere": "Fantascienza"},
    {"id": 2, "titolo": "Parasite", "regista": "Bong Joon-ho", "anno": 2019, "genere": "Drammatico"},
    {"id": 3, "titolo": "Matrix", "regista": "Wachowski", "anno": 1999, "genere": "Azione"},
]


@app.get("/film")
def get_film():
    return film_db


@app.get("/film/{film_id}")
def get_film_by_id(film_id: int):
    for f in film_db:
        if f["id"] == film_id:
            return f
    raise HTTPException(status_code=404, detail="Film non trovato")
