"""Point d'entrée Uvicorn avec journaux JSON dès le démarrage."""

import uvicorn

from app.logging_config import LOGGING_CONFIG


def main() -> None:
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, log_config=LOGGING_CONFIG)


if __name__ == "__main__":
    main()
