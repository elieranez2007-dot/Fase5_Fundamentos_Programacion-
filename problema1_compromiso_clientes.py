# UNAD - Fundamentos de Programacion | Fase 5
# Estudiante: Elier David Anez Padilla | Grupo: 213022A_2204

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def mostrar_informe(sesiones):
    print("\nINFORME DE COMPROMISO DE SESIONES")
    print("{:<15} {}".format("ID del cliente", "Clasificacion"))
    print("-" * 35)
    for sesion in sesiones:
        cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        print("{:<15} {}".format(cliente, nivel))

def main():
    # [ID del cliente, duracion en segundos, numero de clics]
    sesiones = [
        ["CLI001", 240, 12],
        ["CLI002", 45, 5],
        ["CLI003", 120, 2],
        ["CLI004", 150, 6],
        ["CLI005", 200, 7]
    ]
    mostrar_informe(sesiones)

if __name__ == "__main__":
    main()
