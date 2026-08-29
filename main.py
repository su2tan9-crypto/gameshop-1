from fastapi import FastAPI,Request,Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static",StaticFiles(directory="static"),name="static")

games = []

@app.get("/")
def home(request:Request):
    return templates.TemplateResponse(
        "index.html",{"request":request, "games":games}
    )

@app.get("/game/{game_id}")
def item(request:Request, game_id:int):
    for game in games:
        if game["id"] == game_id:
            return templates.TemplateResponse(
                "game.html",{"request":request, "game":game}
            )

@app.post("/game")
def create(name:str=Form(...),image:str=Form(...),file:str=Form(...)):      
    new_m = {
        "id": len(games)+1,
        "name":name,
        "image":image,
        "file":file
    }  
    games.append(new_m)
    return RedirectResponse("/",status_code=303)

@app.delete("/game/{game_id}")
def delete(game_id:int):
    for game in games:
        if game["id"] == game_id:
            games.remove(game)
            return {"message":"delete"}
    return {"error": "not found"}

    