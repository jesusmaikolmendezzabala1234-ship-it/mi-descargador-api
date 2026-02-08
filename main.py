from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp

app = FastAPI()

# Esto permite que tu página de Netlify se conecte con este servidor
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/descargar")
async def descargar_video(url: str):
    try:
        # Configuración para buscar el mejor formato (HD)
        ydl_opts = {
            'format': 'bestvideo+bestaudio/best',
            'quiet': True,
            'no_warnings': True,
            'format_sort': ['res:1080', 'ext:mp4:m4a'], # Prioriza 1080p y MP4
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            # Buscamos la URL directa del video
            return {
                "titulo": info.get('title', 'Video Pro'),
                "url_directa": info.get('url'),
                "thumbnail": info.get('thumbnail'),
                "plataforma": info.get('extractor_key')
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail="No se pudo procesar este link.")

@app.get("/")
async def root():
    return {"mensaje": "Servidor de descarga activo 🚀"}