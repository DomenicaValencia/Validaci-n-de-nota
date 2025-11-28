nota = float(input("Ingrese la nota final del estudiante (0 a 20): "))

if nota < 0 or nota > 20:
    print("Nota fuera de rango")
    exit()
categoria = ""
if nota >= 18 and nota <= 20:
    categoria = "Sobresaliente"
if nota >= 16 and nota < 18:
    categoria = "Muy bueno"
if nota >= 14 and nota < 16:
    categoria = "Bueno"
if nota >= 12 and nota < 14:
    categoria = "Suficiente"
if nota >= 0 and nota < 12:
    categoria = "Insuficiente"
print("Categoría:", categoria)
if categoria == "Insuficiente" and nota < 8:
    print("Debe asistir a tutorías obligatorias")
if categoria == "Sobresaliente" and nota >= 19.5:
    print("¡Felicitaciones! Obtuvo una calificación excepcional.")