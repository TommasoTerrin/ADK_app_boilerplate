# ==============================================================================
# Fase 1: Build - Installa le dipendenze
# ==============================================================================
FROM python:3.13-slim as builder

# Imposta variabili d'ambiente per Python
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Installa le dipendenze di sistema necessarie per compilare alcune librerie Python
RUN apt-get update && apt-get install -y --no-install-recommends gcc

# Crea un ambiente virtuale
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copia solo il file delle dipendenze e installale
# Questo sfrutta la cache di Docker: le dipendenze vengono reinstallate solo se requirements.txt cambia
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ==============================================================================
# Fase 2: Production - Crea l'immagine finale
# ==============================================================================
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Copia l'ambiente virtuale con le dipendenze dalla fase di build
COPY --from=builder /opt/venv /opt/venv

# Copia il codice sorgente dell'applicazione
# Copy all necessary source code directories
COPY ./agent_service ./agent_service
COPY ./api ./api
COPY ./db ./db

# Imposta il path per usare l'ambiente virtuale
ENV PATH="/opt/venv/bin:$PATH"

# Esponi la porta su cui Uvicorn sarà in ascolto
EXPOSE 8000

# Command to start the application with Uvicorn
# The FastAPI 'app' instance is in 'api/v1.0/routes.py'
CMD ["uvicorn", "api.v1_0.routes:app", "--host", "0.0.0.0", "--port", "8000"]