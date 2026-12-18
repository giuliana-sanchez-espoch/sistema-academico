import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista en memoria con los estudiantes ingresados (no usa archivos del computador)
estudiantes = []


def evaluar(asistencia, medio, fin, recuperacion=None):
    """Aplica las mismas reglas del algoritmo.
    Devuelve (resultado, aprueba) o None si falta la nota de recuperación."""
    if asistencia < 75:
        return "Reprueba por faltas", False
    promedio = (medio + fin) / 2
    if promedio < 4:
        return "Reprueba por notas", False
    if promedio >= 7:
        return "Aprueba", True
    # Entre 4 y 6.99: prueba de recuperación
    if recuperacion is None:
        return None
    promedio_rec = (promedio + recuperacion) / 2
    if promedio_rec >= 7:
        return "Aprueba con recuperación", True
    return "Reprueba por notas con recuperación", False


def leer_nota(texto, maximo, etiqueta):
    valor = float(texto)
    if valor < 0 or valor > maximo:
        raise ValueError(f"{etiqueta} debe estar entre 0 y {maximo}.")
    return valor


@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    pendiente = False
    datos = {}

    if request.method == "POST":
        if request.form.get("accion") == "limpiar":
            estudiantes.clear()
            return redirect(url_for("index"))

        datos = request.form
        try:
            nombre = datos.get("nombre", "").strip()
            if not nombre:
                raise ValueError("Ingrese el nombre del estudiante.")
            medio = leer_nota(datos.get("medio", ""), 10, "La nota de medio ciclo")
            fin = leer_nota(datos.get("fin", ""), 10, "La nota de fin de ciclo")
            asistencia = leer_nota(datos.get("asistencia", ""), 100, "La asistencia")
            rec_texto = datos.get("recuperacion", "").strip()
            rec = leer_nota(rec_texto, 10, "La nota de recuperación") if rec_texto else None

            resultado = evaluar(asistencia, medio, fin, rec)
            if resultado is None:
                pendiente = True  # pedir la nota de recuperación
            else:
                texto, aprueba = resultado
                estudiantes.append({
                    "nombre": nombre, "medio": medio, "fin": fin,
                    "asistencia": asistencia, "recuperacion": rec,
                    "resultado": texto, "aprueba": aprueba,
                })
                return redirect(url_for("index"))
        except ValueError as e:
            msg = str(e)
            error = msg if "debe estar" in msg or "Ingrese el nombre" in msg \
                else "Ingrese solo números válidos en las notas y la asistencia."

    total = len(estudiantes)
    aprobados = sum(1 for e in estudiantes if e["aprueba"])
    return render_template(
        "index.html", estudiantes=estudiantes, total=total,
        aprobados=aprobados, reprobados=total - aprobados,
        error=error, pendiente=pendiente, datos=datos,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
