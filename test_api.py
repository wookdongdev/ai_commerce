import os
from google import genai
from dotenv import load_dotenv

def find_and_test_models():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("❌ 에러: .env 파일에서 GEMINI_API_KEY를 찾을 수 없습니다.")
        return

    # 2026 최신 SDK 클라이언트 생성
    client = genai.Client(api_key=api_key)

    print("🔍 1. 현재 계정에서 사용 가능한 모델 리스트 조회 중...")
    try:
        available_models = []
        # 최신 SDK에서는 모델 객체의 구조를 직접 참조하거나 name만 가져옵니다.
        for model in client.models.list():
            # 모델 식별자 저장 (예: 'gemini-2.0-flash')
            available_models.append(model.name)
        
        if not available_models:
            print("❌ 사용 가능한 모델이 없습니다. API 키의 권한 혹은 결제 상태를 확인하세요.")
            return

        print(f"✅ 총 {len(available_models)}개의 모델을 찾았습니다.")
        print(f"📋 발견된 모델들: {', '.join(available_models[:5])} ...")

    except Exception as e:
        print(f"🔥 모델 리스트 조회 실패: {e}")
        print("💡 팁: API 키가 유효한지, 혹은 네트워크 연결을 확인해 주세요.")
        return

    print("\n🚀 2. 조회된 모델로 실제 통신 테스트 시작...")
    
    # 조회된 리스트 중 상위 5개 모델에 대해 텍스트 생성 테스트
    for model_id in available_models[:5]:
        try:
            print(f"📡 시도 중: {model_id}...", end=" ", flush=True)
            
            # 테스트 메시지 전송
            response = client.models.generate_content(
                model=model_id,
                contents="test"
            )
            
            if response.text:
                print(f"👉 ✨ [최종 성공!] {model_id}")
                print(f"\n✅ 확인 완료! 앞으로 모든 AI 로직에 이 모델명을 사용하세요.")
                return 
                
        except Exception as e:
            # 에러 메시지 간략화 출력
            err_msg = str(e).split('.')[0]
            print(f"❌ 실패 ({err_msg})")

    print("\n❗ 결론: 모델 리스트는 조회되나 통신에 실패했습니다. 구글 클라우드 콘솔에서 결제 카드가 정상인지 확인이 필요합니다.")

if __name__ == "__main__":
    find_and_test_models()