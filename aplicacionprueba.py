def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: solo se permiten números enteros.")


def distancia(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    return (dx**2 + dy**2) ** 0.5


def longitud_carretera(puntos):
    total = 0
    for i in range(len(puntos) - 1):
        total += distancia(puntos[i], puntos[i + 1])
    return total


while True:
    cantidad = pedir_entero("\n¿Cuántos puntos tiene la carretera? ")

    puntos = []

    for i in range(cantidad):
        x = pedir_entero(f"Punto {i+1} - X: ")
        y = pedir_entero(f"Punto {i+1} - Y: ")
        puntos.append((x, y))

    longitud = longitud_carretera(puntos)

    print(f"\nLongitud total de la carretera: {longitud:.2f}")

    while True:
        opcion = input("\n¿Desea medir otra carretera? (S/N): ").strip().upper()

        if opcion in ("S", "N"):
            break

        print("Error: ingrese únicamente S o N.")

    if opcion == "N":
        print("Programa finalizado.")
        break