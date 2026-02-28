FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /challenge

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY flag.txt .
COPY app/ ./app/

RUN useradd -m ctfuser && \
    chown -R ctfuser:ctfuser /challenge && \
    chmod 444 flag.txt

WORKDIR /challenge/app/src

USER ctfuser
EXPOSE 5002

CMD ["python", "app.py"]
