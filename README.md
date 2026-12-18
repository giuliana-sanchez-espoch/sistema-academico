# Sistema académico

Aplicación web en Flask que procesa las notas de varios estudiantes (ciclo mientras) e indica si aprueban, reprueban por faltas, reprueban por notas o dan recuperación.

**Autor:** (Giuliana Sanchez)

**Aplicación en Render:** https://sistema-academico-xczi.onrender.com/

## Reglas
- Asistencia < 75: reprueba por faltas
- Promedio (medio + fin) / 2 < 4: reprueba por notas
- Promedio >= 7: aprueba
- Entre 4 y 7: recuperación; (promedio + recuperación) / 2 >= 7 aprueba

## Probar en local
```
pip install -r requirements.txt
python app.py
```
Abrir http://localhost:5000

## Render
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
