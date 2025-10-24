from collections import UserDict
from typing import Any, List, Optional, Dict

class UserProfileDict(UserDict):
    """
    Wrapper per il profilo utente salvato nello stato ADK.
    Tiene i campi obbligatori `name`, `email`, `token`, e opzionali extras.
    Inoltre mantiene un contatore di tentativi per la raccolta dati.
    """

    REQUIRED_FIELDS = ["name", "email", "token"]
    MAX_ATTEMPTS = 5

    def __init__(self, initial: Optional[Dict[str, Any]] = None):
        super().__init__(initial or {})
        # inizializza extra se mancante
        if "extras" not in self.data or not isinstance(self.data.get("extras"), dict):
            self.data["extras"] = {}
        # contatore di tentativi
        if "attempts" not in self.data:
            self.data["attempts"] = 0
        # stato della fase (es: “asking”, “confirming”, “done”)
        if "phase" not in self.data:
            self.data["phase"] = None

    def missing_fields(self) -> List[str]:
        """Ritorna la lista di campi obbligatori mancanti o vuoti."""
        missing = []
        for f in self.REQUIRED_FIELDS:
            val = self.data.get(f)
            # consideriamo mancante se non presente o stringa vuota
            if val is None or (isinstance(val, str) and val.strip() == ""):
                missing.append(f)
        return missing

    def update_fields(self, d: Dict[str, Any]) -> None:
        """Aggiorna i campi obbligatori se presenti in d."""
        for f in self.REQUIRED_FIELDS:
            if f in d:
                self.data[f] = d[f]

    def increment_attempts(self) -> None:
        self.data["attempts"] = int(self.data.get("attempts", 0)) + 1

    def attempts_exceeded(self) -> bool:
        return int(self.data.get("attempts", 0)) >= self.MAX_ATTEMPTS

    def set_phase(self, phase: Optional[str]) -> None:
        """phase può essere: None, 'asking', 'confirming', 'done'."""
        self.data["phase"] = phase

    def get_phase(self) -> Optional[str]:
        return self.data.get("phase")

    def as_dict(self) -> Dict[str, Any]:
        """Ritorna il dict primario per salvarlo nello state ADK."""
        return self.data.copy()