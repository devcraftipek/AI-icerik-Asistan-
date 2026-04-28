from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from extractor import KeywordExtractor
from pydantic import BaseModel


app = FastAPI(
    title="API Content Analyzer API",
    description="Metin analizi, SEO kelimelerini ve Hastag üretimi için servis",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

try:
    extractor_service = KeywordExtractor()
    print("AI servisi başarıyla yüklendi.")
except Exception as ex:
    print(f"Hata: {ex}")

class AnalayzeRequest(BaseModel):
    text: str 

@app.get("/")
def home():
    return {"message": "API Çalışıyor. Dokümantasyon için /docs adresini ziyaret edin."}

@app.post("/api/hastags")
def get_hashtags(request: AnalayzeRequest):
    cleaned_text = validate_text(request.text)


    return {"hastags": extractor_service.extract_hastags(cleaned_text)}


@app.post("/api/keywords")
def get_keywords(request: AnalayzeRequest):

    cleaned_text = validate_text(request.text)

    return {"keywords": extractor_service.extract_keywords(cleaned_text)}



def validate_text(text: str):
    cleaned_text = text.strip()
    if not cleaned_text:
        raise HTTPException(status_code=400, detail="Metin alanı boş olamaz.")
   
    if len(cleaned_text) < 10:
        raise HTTPException(status_code=400, detail="Metin analizi için metin çok kısa")
    
    return cleaned_text
   