"""Arranque: python -m demo_api [--reset] [--port 8000]."""

import argparse

import uvicorn

from demo_api.app import create_app
from demo_api.database import DEFAULT_DB_PATH

HOST = "127.0.0.1"


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="python -m demo_api",
        description="API de práctica para API Tester.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="puerto local (8000 por defecto)",
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="borra los cambios y vuelve a cargar los datos de ejemplo",
    )
    args = parser.parse_args()

    app = create_app(
        DEFAULT_DB_PATH,
        reset=args.reset,
    )
    uvicorn.run(
        app,
        host=HOST,
        port=args.port,
    )


if __name__ == "__main__":
    main()
