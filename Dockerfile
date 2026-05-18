cat <<EOF > Dockerfile
FROM python:3.12-slim

WORKDIR /app

# 모든 설치 과정을 하나의 RUN으로 묶어서 용량 낭비를 최소화합니다.
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    && pip install --upgrade pip \
    && COPY requirements.txt . \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get purge -y --auto-remove build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY . .

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "80"]
EOF