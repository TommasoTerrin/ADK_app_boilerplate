import os
from dotenv import load_dotenv
import logging

# Carica le variabili dal file .env se presente
load_dotenv()

# --- Impostazioni dell'Applicazione ---
# Nome dell'applicazione, utilizzato per il namespacing delle sessioni.
# Ha un valore di default se non specificato nel file .env.
APP_NAME = os.getenv("APP_NAME", "default-adk-app")

# --- Impostazioni del Modello Google ---
# La chiave API per accedere ai modelli di Google.
# IMPORTANTE: Questo valore è obbligatorio. Se non viene fornito, sarà None
# e causerà errori durante l'inizializzazione del modello.
MODEL_API_KEY = os.getenv("MODEL_API_KEY")

# Il nome del modello da utilizzare.
# Ha un valore di default se non specificato.
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-1.5-flash")

# Aggiungiamo un controllo per la chiave API per aiutare nel debug
if not MODEL_API_KEY:
    logging.warning("ATTENZIONE: La variabile d'ambiente MODEL_API_KEY non è impostata. L'applicazione potrebbe non funzionare correttamente.")