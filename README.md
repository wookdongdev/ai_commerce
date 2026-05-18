# ai_commerce

# 🛒 AI Commerce - 상품 자동 분석 서버

이미지를 업로드하면 대형 AI 모델(Gemini)을 활용하여 쇼핑몰 등록에 필요한 핵심 정보를 자동으로 추출해 주는 API 서버입니다.

## 🌐 API 배포 주소
* **Swagger UI:** http://13.193.172.235/docs

## 🚀 주요 기능
1. **이미지 전처리 (`utils.py`):** 업로드된 이미지 바이너리 데이터를 PIL 객체로 변환 및 최적화
2. **AI 분석 (`gemini_api.py`):** Gemini API를 연동하여 이미지 기반 태그 및 마케팅 문구 생성
3. **엔드포인트 (`app.py`):** FastAPI 기반의 고성능 비동기 이미지 분석 API 제공

## 🛠 실행 방법 (Docker)
```bash
# 1. 도커 이미지 빌드
docker build -t ai-analysis-server:latest .

# 2. 도커 컨테이너 실행
docker run -d -p 80:80 --env-file .env --name my-ai-server ai-analysis-server:latest