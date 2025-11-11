from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Agregar middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas las origines, ajusta según necesites
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)    

# Servir archivos estáticos (modelo.glb, texturas, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return {"mensaje": "Servidor FastAPI funcionando 🚀. Ve a /interfaz para ver el modelo 3D."}


@app.get("/interfaz", response_class=HTMLResponse)
async def interfaz():
    with open("templates/interfaz.html", "r", encoding="utf-8") as f:
        html = f.read()
    return HTMLResponse(content=html)
