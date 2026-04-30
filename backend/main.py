from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil
from services import ai_service
from pydantic import BaseModel

app = FastAPI(title="PDF Chatbot API")

# Configuration CORS pour permettre au Frontend React de communiquer avec l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("temp_uploads", exist_ok=True)

class ChatRequest(BaseModel):
    message: str

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Route pour uploader un PDF et l'analyser"""
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Seuls les fichiers PDF sont autorisés")
        
    file_path = f"temp_uploads/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # Traitement du PDF
        chunks_count = ai_service.process_pdf(file_path)
        os.remove(file_path) # Nettoyage
        return {"message": "PDF analysé et mémorisé avec succès !", "chunks": chunks_count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'analyse du PDF: {str(e)}")

@app.post("/chat")
async def chat(request: ChatRequest):
    """Route pour poser une question à l'IA"""
    try:
        answer = ai_service.ask_question(request.message)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur avec l'IA: {str(e)}. Avez-vous démarré Ollama ?")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
