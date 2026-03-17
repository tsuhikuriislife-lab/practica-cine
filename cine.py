import os
os.system('cls' if os.name == 'nt' else 'clear')

pelis = ["los increibles","matrix","el conjuro"]
salas = ["sala 1","sala 2","sala 3"]
sillas_ocupadas = {}
indice_fila = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print("Bienvenido al cine Las Estrellas!")
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Lista de peliculas:\n1.Los Increibles\n2.Matrix\n3.El conjuro\n4.Salir")
    peli = input("Seleccione la pelicula: ").lower().strip()
    if peli == "4" or peli == "salir":
        print("Hasta la proxima!")
        break
    elif peli in pelis:
        while True:
            sala = input(("Seleccione la sala:\n1. Sala 1\n2. Sala 2\n3. Sala 3\n4.Salir\n--- ")).lower().strip()
            if sala == "4" or sala == "salir":
                break
            elif sala in salas:
                llave = f"{peli}_{sala}"
                if llave not in sillas_ocupadas:
                    sillas_ocupadas[llave] = []
                while True:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print(f"Disponibilidad de sillas: ")
                    print("  1  2  3  4  5     6  7  8  9  10    11 12 13 14 15")
                    for fila in range (20):
                        print(f"{indice_fila[fila]} ", end="")
                        for columna in range (15):
                            if columna % 5 == 0 and columna != 0:
                                print("   ", end="")
                            nombre_silla = f"{indice_fila[fila]}{columna+1}"
                            if nombre_silla in sillas_ocupadas[llave]:
                                print("[O]", end="")
                            else:
                                print("[#]", end="")
                        print()
                    silla_escogida = input("Ingrese la silla que desea escoger (Ej. A1): ").upper().strip().replace(" ","")
                    if silla_escogida in sillas_ocupadas[llave]:
                        print("Esta silla esta ocupada...")
                    elif silla_escogida not in sillas_ocupadas[llave]:
                        sillas_ocupadas[llave].append(silla_escogida)
                        print(f"Silla {silla_escogida} reservada con exito!")
                    input("\nPresiona Enter para ver el mapa actualizado...")
            else:
                print("Ingrese una opcion valida...")
    else:
        print("Ingrese una opcion valida...")
