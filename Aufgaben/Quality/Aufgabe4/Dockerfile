# Vorgegebenes Dockerfile mit typischen Maengeln.
# Aufgabe: Maengel benennen und eine verbesserte Fassung schreiben.

FROM python:3.12
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
ENV OPENAI_API_KEY="sk-REPLACEME"
CMD python alarmdienst.py
