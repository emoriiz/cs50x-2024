# Passendes Python-Image (für Raspberry Pi, verwende armv7-Images)
FROM python:3.9-slim

# Setze build-time Argumente für User und Group ID
ARG UID=1000
ARG GID=1000

# Erstelle eine Gruppe und einen Benutzer mit den übergebenen UID und GID
RUN groupadd -g ${GID} appgroup && \
    useradd -m -u ${UID} -g appgroup appuser

# Setze das Arbeitsverzeichnis im Container
WORKDIR /app

# Kopiere die requirements.txt in den Container
COPY requirements.txt requirements.txt

# Installiere alle Abhängigkeiten
RUN pip install -r requirements.txt

# Installiere poppler-utils
RUN apt-get update && apt-get install -y poppler-utils

# Kopiere den Rest der App in den Container
COPY . .

# Stelle sicher, dass der Benutzer appuser auf das Logs-Verzeichnis zugreifen kann
RUN mkdir -p /container_data/logs && chown -R appuser:appgroup /container_data/logs

# Ändere die Eigentümerschaft der App-Dateien auf den neuen Benutzer
RUN chown -R appuser:appgroup /app

# Exponiere den Port, auf dem Flask läuft
EXPOSE 5000

# Wechsel zu dem neuen Benutzer
USER appuser

# Starte die Flask-App
CMD ["python", "app.py"]
