from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import shutil
import os
import uuid

# 우리가 만든 모듈 불러오기
from utils import preprocess_image
from gemini_api import GeminiAnalyzer

app = FastAPI(title="AI 상품 분석 API 서버")
analyzer = GeminiAnalyzer()

# 임시 저장용 폴더
UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs("data/preprocessed", exist_ok=True)

@app.post("/analyze")
async def analyze_product(file: UploadFile = File(...)):
    try:
        # 1. 파일 저장
        file_id = str(uuid.uuid4())[:8]
        ext = os.path.splitext(file.filename)[1]
        raw_path = os.path.join(UPLOAD_DIR, f"{file_id}{ext}")
        
        # 원본 파일 저장 (로그 기록 및 백업용)
        with open(raw_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # 2. 전처리 (utils.py 활용)
        # 중요: utils.py가 bytes를 요구하므로 파일 데이터를 바이트로 읽습니다.
        await file.seek(0)
        file_bytes = await file.read()
        
        # 전처리 함수 호출 (바이너리 데이터를 직접 전달)
        processed_image = preprocess_image(file_bytes)
        
        # 전처리된 PIL 이미지 객체를 파일로 저장합니다.
        prepped_path = os.path.join("data/preprocessed", f"{file_id}_ready.jpg")
        processed_image.save(prepped_path, "JPEG")

        # 3. Gemini 분석 (gemini_api.py 활용)
        analysis_result = analyzer.analyze(prepped_path)

        # 4. 결과 반환
        return JSONResponse(content={
            "status": "success",
            "file_id": file_id,
            "analysis": analysis_result
        })

    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})

@app.get("/")
def read_root():
    return {"message": "AI 분석 서버가 가동 중입니다!"}