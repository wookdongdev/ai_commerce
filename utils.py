import io
from PIL import Image

def preprocess_image(image_bytes, *args, **kwargs):
    """
    FastAPI로부터 받은 이미지의 바이너리(bytes) 데이터를 읽어서
    AI 모델이나 저장이 용이하도록 PIL 이미지 객체로 변환하고 리턴합니다.
    """
    # 1. 들어온 데이터가 진짜 바이너리(bytes)인지 검증
    if isinstance(image_bytes, str):
        raise TypeError("utils.py: 텍스트(str)가 들어왔습니다. 바이너리(bytes) 데이터가 필요합니다.")
        
    # 2. 바이트 데이터를 읽어서 PIL 이미지 객체로 생성
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    
    # 3. 추가적인 이미지 리사이즈나 전처리 로직이 필요하다면 여기서 수행합니다.
    return image