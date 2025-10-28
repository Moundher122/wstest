FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -v --progress-bar on \
    --default-timeout=1000 \
    --retries 10 \
    -i https://pypi.tuna.tsinghua.edu.cn/simple \
    -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

CMD ["bash", "entryponit.sh"]
