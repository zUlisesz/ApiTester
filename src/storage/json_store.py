"""Lectura y escritura segura de un archivo JSON."""

import json
import os
import tempfile
from pathlib import Path
from typing import Any


class StorageError(Exception):
    """Error con un mensaje listo para mostrar al usuario."""

    def __init__(
        self,
        message: str,
    ) -> None:
        super().__init__(message)
        self.message = message


class JsonStore:
    """Un archivo JSON que solo tu usuario puede leer."""

    def __init__(
        self,
        path: Path,
    ) -> None:
        self.path = path

    def read(self) -> Any:
        """Devuelve el contenido, o None si el archivo todavía no existe."""
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None
        except (OSError, ValueError) as error:
            raise StorageError(f"No se pudo leer {self.path}: {error}") from error

    def write(
        self,
        data: object,
    ) -> None:
        """Escribe en un temporal y lo renombra: si falla, queda el anterior."""
        try:
            self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            # mkstemp crea el archivo con permisos 0600
            descriptor, temporary = tempfile.mkstemp(
                dir=self.path.parent,
                suffix=".tmp",
            )
            try:
                with os.fdopen(descriptor, "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4, ensure_ascii=False)
                os.replace(temporary, self.path)
            finally:
                Path(temporary).unlink(missing_ok=True)
        except (OSError, TypeError, ValueError) as error:
            raise StorageError(f"No se pudo guardar {self.path}: {error}") from error
