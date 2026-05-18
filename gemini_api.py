import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

class GeminiAnalyzer:
    def __init__(self):
        # 환경 변수에서 API 키 로드
        api_key = os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=api_key)
        
        # 시도할 모델 우선순위 리스트 (보내주신 리스트 중 가장 안정적인 모델들)
        self.model_priority = [
            "gemini-2.5-flash",       # 1순위: 최신 성능
            "gemini-1.5-flash-latest" # 2순위: 높은 안정성
        ]

    def analyze(self, image_path):
        """
        이미지를 분석합니다. 1순위 모델 실패 시 자동으로 다음 모델을 시도합니다.
        """
        # 이미지 데이터 읽기
        try:
            with open(image_path, "rb") as f:
                image_data = f.read()
            
            image_parts = [
                {"mime_type": "image/jpeg", "data": image_data}
            ]
        except Exception as e:
            return f"❌ 이미지 파일을 읽는 중 오류 발생: {str(e)}"

        # 프롬프트 설정
        prompt = """
        이 이미지는 쇼핑몰에 등록할 상품 사진입니다. 다음 정보를 추출해서 한국어로 답변해주세요:
        1. 핵심 키워드 5개 (쉼표로 구분)
        2. 쇼핑몰 등록용 상품명 (브랜드와 특징 포함, 20자 이내)
        3. 상품의 주요 특징 요약 (2~3문장)
        """

        last_error = ""
        
        # 모델 리스트를 순회하며 분석 시도
        for model_id in self.model_priority:
            try:
                print(f"🔄 {model_id} 모델로 분석을 시도합니다...")
                model = genai.GenerativeModel(model_id)
                response = model.generate_content([prompt, image_parts[0]])
                
                # 성공 시 결과 반환
                return response.text
                
            except Exception as e:
                last_error = str(e)
                print(f"⚠️ {model_id} 실패: {last_error}")
                # 다음 모델로 넘어감 (Continue)
                continue

        # 모든 모델이 실패했을 경우
        return f"❌ 모든 모델 분석 실패. 최종 오류: {last_error}"

if __name__ == "__main__":
    # 테스트 코드
    analyzer = GeminiAnalyzer()
    # 실제 테스트할 때는 존재하는 이미지 경로를 넣어주세요.
    # print(analyzer.analyze("test_image.jpg"))