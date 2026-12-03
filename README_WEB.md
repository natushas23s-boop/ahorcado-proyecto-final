# Ahorcado - Versión Web

Juego del Ahorcado listo para correr en línea.

## Archivos
- `app.py` → Servidor Flask (lógica del juego)
- `templates/index.html` → Interfaz gráfica
- `requirements.txt` → Dependencias

## Cómo correr en Replit (recomendado)

1. Crea un nuevo Repl en [replit.com](https://replit.com)
2. Elige **Python**
3. Sube estos archivos:
   - `app.py`
   - `requirements.txt`
   - Carpeta `templates/` con `index.html`
4. En la consola ejecuta:

```bash
pip install -r requirements.txt
python app.py
```

5. Abre la URL que te da Replit (o haz clic en el botón **Open in new tab**)

## Cómo correr en tu computadora

```bash
pip install flask
python app.py
```

Luego abre: http://localhost:5000

## Características
- 4 categorías de palabras
- Dibujo del ahorcado
- Teclado virtual
- Funciona en cualquier navegador
- Se puede compartir el enlace
