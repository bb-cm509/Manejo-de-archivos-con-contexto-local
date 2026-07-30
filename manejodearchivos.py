conteo = {"disponible": 0, "en mantenimiento": 0}

archivo = open("equipos_intep.txt", "r", encoding="utf-8")

for linea in archivo:
    partes = linea.strip().split(",")
    estado = partes[2]
    if estado in conteo:
        conteo[estado] += 1

archivo.close()

reporte = open("reporte_intep.txt", "w", encoding="utf-8")
reporte.write(f"Equipos disponibles: {conteo['disponible']}\n")
reporte.write(f"Equipos en mantenimiento: {conteo['en mantenimiento']}\n")
reporte.close()

print(f"Equipos disponibles: {conteo['disponible']}")
print(f"Equipos en mantenimiento: {conteo['en mantenimiento']}")