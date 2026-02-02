import csv
from datetime import datetime

# EXTRACT
with open("data_raw/usuarios_web.csv", newline="", encoding="utf-8") as f:
    usuarios = list(csv.DictReader(f))

with open("data_raw/resultados_ia.csv", newline="", encoding="utf-8") as f:
    resultados = list(csv.DictReader(f))

# TRANSFORM
for u in usuarios:
    u["fecha_registro"] = datetime.strptime(u["fecha_registro"], "%Y-%m-%d")

resultado_por_usuario = {r["id_usuario"]: r for r in resultados}

datos_finales = []
for u in usuarios:
    if str(u["id_usuario"]) in resultado_por_usuario:
        r = resultado_por_usuario[str(u["id_usuario"])]
        datos_finales.append({
            "id_usuario": u["id_usuario"],
            "nombre": u["nombre"],
            "correo": u["correo"],
            "fecha_registro": u["fecha_registro"].strftime("%Y-%m-%d"),
            "resultado": r["resultado"],
            "confianza": r["confianza"]
        })

# LOAD
with open("data_processed/datos_limpios.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["id_usuario", "nombre", "correo", "fecha_registro", "resultado", "confianza"]
    )
    writer.writeheader()
    writer.writerows(datos_finales)

print("ETL ejecutado correctamente")
