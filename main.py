import os
import sys
from dotenv import load_dotenv
from utils import preprocess_image
from gemini_api import GeminiAnalyzer

def main():
    load_dotenv()
    
    target_file = sys.argv[1] if len(sys.argv) > 1 else "1.jpg"
    file_base = os.path.splitext(target_file)[0]
    
    # 경로 설정
    raw_path = f"data/raw/{target_file}"
    preprocessed_path = f"data/preprocessed/{file_base}_ready.jpg" # 전처리 확인용 경로
    result_path = f"data/results/{file_base}_analysis.txt"

    # 1. 전처리 단계 (배경 제거 및 리사이징)
    print(f"🎨 {target_file} 이미지 전처리를 시작합니다...")
    if preprocess_image(raw_path, preprocessed_path):
        print(f"✅ 전처리 완료! 결과물 확인: {preprocessed_path}")
    else:
        print("⚠️ 전처리 실패. 원본 이미지를 사용합니다.")
        preprocessed_path = raw_path

    # 2. AI 분석 단계
    print(f"📡 상품 분석을 시작합니다...")
    try:
        analyzer = GeminiAnalyzer()
        # 전처리된 이미지를 AI에게 보냅니다.
        result = analyzer.analyze(preprocessed_path)

        # 3. 결과 출력 및 저장
        print("\n" + "="*50)
        print(result)
        print("="*50)

        with open(result_path, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"\n✅ 분석 텍스트 저장됨: {result_path}")

    except Exception as e:
        print(f"❌ 오류 발생: {e}")

if __name__ == "__main__":
    main()