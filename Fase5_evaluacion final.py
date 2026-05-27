""""Fase 5 _ Evaluacion Final POA
    curso: fundamentos de Programacion
    Tutor: Flor de Maria Hernandez Perez
    Alumna: Valentina Sulez Calambas
    Solucion al Problema 4: Videoteca Digital"""

def contar_titulos_criterios(matriz_videoteca, umbral_calificacion, anio_limite):
    """Cuenta el numero de titulos que cumplen con los criterios de calificacion y anio.
    Args:
        matriz_videoteca (list): Matriz que contiene la informacion de los titulos.
        umbral_calificacion (float): Calificacion minima para contar un titulo.
        anio_limite (int): Anio minimo para contar un titulo.
    Returns:
        int: Numero de titulos que cumplen con los criterios.
    """
    contador = 0
    for pelicula in matriz_videoteca:
        titulo = pelicula[0]      # Suponiendo que el titulo esta en la columna 0
        genero = pelicula[1]     # Suponiendo que el genero esta en la columna
        calificacion = pelicula[2]  # Suponiendo que la calificacion esta en la columna 2
        anio = pelicula[3]          # Suponiendo que el anio esta en la columna 3

        
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            print(f" Coincide: {titulo}, Genero: {genero}, Calificacion: {calificacion}, Anio: {anio}")
            contador += 1  # Incrementa el contador si cumple con los criterios
        else:
            print(f"No coincide: {titulo}, Genero: {genero}, Calificacion: {calificacion}, Anio: {anio}")
    return contador


def main():
    # [INICIALIZACION DE LA MATRIZ DE VIDEOTECA]
    # Se crea y almacena la estructura de datos de la videoteca, con 7 titulos y sus respectivas calificaciones y anios.
    matriz_videoteca = [
        ["Parasite", "Drama/suspenso", 8.6, 2019],
        ["Interstellar", "Ciencia Ficcion", 8.6, 2014],
        ["Spider-Man: Into the Spider-Verse", "Animacion", 8.4, 2018],
        ["The Matrix", "Ciencia Ficcion", 8.7, 1999],
        ["Dune: Part One", "Ciencia Ficcion", 8.0, 2022],
        ["Inception", "Ciencia Ficcion", 8.8, 2010],
        ["Everything Everywhere All at Once", "Aventura/Comedia", 8.0, 2022]
    ]

    print("============================================")
    print("     BIENVENIDO A LA VIDEOTECA DIGITAL      ")
    print("============================================")
    print(f"Total de peliculas registradas en catalogo base: {len(matriz_videoteca)}")

    # [CAPTURA DE PARAMETROS DE BUSQUEDA]
    try:
        umbral_calificacion = float(input("Ingrese la calificacion minima (umbral): "))
        anio_limite = int(input("Ingrese el anio minimo: "))
    except ValueError:
        print("Error: Por favor, ingrese valores validos.")
        return
    
    # Llamado al modulo pasandole los parametros de busqueda y la matriz de videoteca para obtener el resultado.
    total_coincidencias = contar_titulos_criterios(matriz_videoteca, umbral_calificacion, anio_limite)

    print("\n============================================")
    print("            INFORME DE RESULTADOS           ")
    print("============================================")

    # [EJECUCION DE LA BUSQUEDA]
    print(f"\nNumero de titulos que cumplen con los criterios: {total_coincidencias}")
if __name__ == "__main__":
    main()