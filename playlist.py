# festival_playlist.py

# Listas para guardar las canciones
nombres = []
artistas = []
duraciones = []
popularidades = []

while True:
    print("\n--- Menu del Festival Playlist ---")
    print("1. Agregar canciones")
    print("2. Ver reportes")
    print("3. Buscar canciones")
    print("4. Playlist recomendada")
    print("5. Salir")
    
    opcion = input("Elige una opcion (1-5): ")
    
    if opcion == "1":
        num_canciones = int(input("Cuantas canciones deseas agregar? "))
        for i in range(num_canciones):
            print(f"Canción {i+1}:")
            nombre = input("Nombre de la canción: ")
            artista = input("Artista: ")
            duracion = float(input("Duración en minutos: "))
            popularidad = int(input("Popularidad (1-100): "))
            
            nombres.append(nombre)
            artistas.append(artista)
            duraciones.append(duracion)
            popularidades.append(popularidad)
        print("Canciones agregadas!")
    
    elif opcion == "2":
        if not nombres:
            print("No hay canciones.")
        else:
            total_canciones = len(nombres)
            duracion_total = sum(duraciones)
            promedio_pop = sum(popularidades) / len(popularidades)
            
            max_pop = max(popularidades)
            idx_max = popularidades.index(max_pop)
            cancion_mas_popular = f"{nombres[idx_max]} de {artistas[idx_max]}"
            
            min_pop = min(popularidades)
            idx_min = popularidades.index(min_pop)
            cancion_menos_popular = f"{nombres[idx_min]} de {artistas[idx_min]}"
            
            print(f"Total de canciones: {total_canciones}")
            print(f"Duración total: {duracion_total} minutos")
            print(f"Canción más popular: {cancion_mas_popular} (Pop: {max_pop})")
            print(f"Canción menos popular: {cancion_menos_popular} (Pop: {min_pop})")
            print(f"Promedio de popularidad: {promedio_pop}")
    
    elif opcion == "3":
        if not nombres:
            print("No hay canciones.")
        else:
            print("1. Por artista")
            print("2. Por rango de popularidad")
            sub_opcion = input("Elige (1 o 2): ")
            
            if sub_opcion == "1":
                artista_buscar = input("Artista: ").lower()
                for i in range(len(nombres)):
                    if artistas[i].lower() == artista_buscar:
                        print(f"- {nombres[i]} - {duraciones[i]} min - Pop: {popularidades[i]}")
            
            elif sub_opcion == "2":
                min_pop = int(input("Popularidad minima: "))
                max_pop = int(input("Popularidad maxima: "))
                for i in range(len(nombres)):
                    if min_pop <= popularidades[i] <= max_pop:
                        print(f"- {nombres[i]} de {artistas[i]} - {duraciones[i]} min - Pop: {popularidades[i]}")
    
    elif opcion == "4":
        if not nombres:
            print("No hay canciones.")
        else:
            promedio = sum(popularidades) / len(popularidades)
            print(f"Playlist recomendada (Pop > {promedio}):")
            for i in range(len(nombres)):
                if popularidades[i] > promedio:
                    print(f"- {nombres[i]} de {artistas[i]} - {duraciones[i]} min - Pop: {popularidades[i]}")
    
    elif opcion == "5":
        print("Adios!")
        break
    
    else:
        print("Opcion invalida.")
