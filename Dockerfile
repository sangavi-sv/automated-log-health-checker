FROM python:3.11-slim

WORKDIR /app

COPY analyzer/ analyzer/

COPY reports/ reports/

RUN mkdir -p reports

CMD ["python", "analyzer/main.py"]
