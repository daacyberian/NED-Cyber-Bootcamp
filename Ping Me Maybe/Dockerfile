FROM python:3.11-slim

WORKDIR /challenge

RUN apt update && apt install -y iputils-ping && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN chmod 444 flag.txt

WORKDIR /challenge/app/src

EXPOSE 5000
CMD ["python", "app.py"]
