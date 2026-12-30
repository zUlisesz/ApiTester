# API Tester

Un Postman ligero para probar tus APIs sin curl ni scripts, hecho con Python,
Flet y `requests`.

## Instalar y abrir

Necesita Python 3.13.

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/main.py
```

## Uso

### Enviar una petición

1. Elige el método y escribe la URL. Si no pones esquema, se usa `http://`.
2. Completa lo que necesites en las pestañas:
    - **Params** y **Headers:** filas que puedes activar, desactivar o borrar.
    - **Auth:** Bearer, Basic o API key (en un header o en la URL).
    - **Body:** JSON (se valida al escribir y se puede formatear), formulario o
      texto.
    - **Opciones:** timeout y verificación del certificado SSL.
3. Pulsa **Enviar**, `Enter` en la URL o `Cmd+Enter` (`Ctrl+Enter` fuera de
   macOS).

La respuesta muestra estado, tiempo, tamaño, headers y el cuerpo, con el JSON
indentado. **Copiar** se lleva el cuerpo completo al portapapeles.

Las cookies que devuelva el servidor se reenvían mientras la app siga abierta.

### Guardados e historial

- El botón del disquete guarda la petición con un nombre. Si ya estaba guardada,
  puedes actualizarla o guardar una copia.
- El historial conserva los últimos 100 envíos, también los que fallaron por
  timeout, conexión o SSL.
- Al abrir otra petición, la app pregunta antes si vas a perder cambios.

### Entornos y variables

Con el botón junto a **Entorno** creas entornos, cada uno con sus variables. Escribe
`{{base_url}}` en la URL, los params, los headers, la auth o el body y se
sustituirá por su valor en el entorno elegido.

### Tema

Hay dos temas: **Brasa** (oscuro, negro y naranja) y **Orquídea** (claro, morado
y rosa). El botón inferior de la barra lateral alterna entre automático (el del
sistema), claro y oscuro. La elección no se recuerda al cerrar.

## API de práctica

Si no tienes una API a mano, el repositorio trae una de libros y autores (FastAPI
y SQLite) en `demo_api/`. Desde la raíz del proyecto:

```bash
.venv/bin/pip install -r requirements-api.txt
.venv/bin/python -m demo_api
```

Escucha en `http://127.0.0.1:8000` y se detiene con `Ctrl+C`. Con el puerto
ocupado, usa `--port 8001`. La primera vez crea `demo_api/demo.db` con 8 autores
y 30 libros; tus cambios se conservan hasta que arranques con `--reset`. La lista
completa de endpoints está en <http://127.0.0.1:8000/docs>.

### Primeros pasos en la app

Crea un entorno con `base_url` = `http://127.0.0.1:8000` y `token` =
`demo-token`, y prueba:

| Método y URL | Qué completar |
| --- | --- |
| `GET {{base_url}}/books` | Params opcionales: `q`, `genre`, `author_id`, `available`, `limit`, `offset` |
| `GET {{base_url}}/authors/2/books` | Nada |
| `POST {{base_url}}/auth/login` | Body formulario: `username` y `password`. Devuelve el token |
| `POST {{base_url}}/books` | Auth Bearer `{{token}}` y el body JSON de abajo |
| `PUT {{base_url}}/books/1` | Auth Bearer y el libro completo |
| `PATCH {{base_url}}/books/1` | Auth Bearer y solo lo que cambie, como `{"price": 9.5}` |
| `DELETE {{base_url}}/books/1` | Auth Bearer |
| `GET {{base_url}}/me` | Auth Basic |
| `GET {{base_url}}/stats` | Auth API key, en header o en la URL |
| `POST {{base_url}}/demo/echo` | Cualquier body: responde con lo que recibió |
| `GET {{base_url}}/demo/slow?seconds=5` | En Opciones, un timeout de 2 s para ver el error |

```json
{
  "title": "Mi libro",
  "author_id": 1,
  "genre": "cuento",
  "year": 2026,
  "pages": 120,
  "price": 9.5
}
```

Las credenciales son de mentira y solo sirven para esta API:

- **Login y Basic:** usuario `demo`, contraseña `demo`.
- **Bearer:** `demo-token`.
- **API key:** `demo-key`, en el header `X-API-Key` o en el param `api_key`.

## Tus datos

Todo se guarda en `~/.apitester/`, fuera del repositorio: `saved_requests.json`,
`history.json` y `environments.json`.

- Los tokens y contraseñas quedan **en texto plano**, en archivos que solo tu
  usuario puede leer.
- El historial guarda `{{token}}` y no su valor, así que usa variables para los
  secretos.
- Si un archivo está dañado, la app avisa y no lo sobrescribe. La excepción es
  **Borrar historial**, que sirve también para recuperar uno roto.

Para usar otra carpeta:

```bash
APITESTER_DATA_DIR=/ruta/a/otra/carpeta .venv/bin/python src/main.py
```

## Fuera de alcance

Subida de archivos, OAuth2, scripts, WebSockets, importar de Postman y cancelar
una petición en curso.

## Desarrollo

```bash
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/ruff format && .venv/bin/ruff check
.venv/bin/mypy
.venv/bin/python -m pytest
```

El código va en capas, y solo las dos primeras conocen Flet:

| Carpeta | Responsabilidad |
| --- | --- |
| `src/ui` | Componentes, estilos y atajos de teclado |
| `src/state` | Lo que se muestra y las acciones que lo cambian |
| `src/services` | El recorrido completo de un envío |
| `src/storage` | Archivos JSON |
| `src/core` | Modelos, variables, petición HTTP y formato |

La API de práctica (`demo_api/`) va aparte: ni la app la importa ni ella a la app.

**Cambiar el diseño:** cada componente de `src/ui/components` lee su apariencia de
la clase que lleva su nombre en `src/ui/styles.py` (`SendButton` usa
`SendButtonStyle`). Los colores, espacios y tipografías comunes están en
`src/ui/theme.py`. No hace falta tocar los componentes.

Los colores de cada tema se cambian en `BRASA` (oscuro) y `ORQUIDEA` (claro), en
`theme.py`. Cada uno es un `ColorScheme` de Flet, y `Palette` dice para qué se usa
cada una de sus ranuras.
