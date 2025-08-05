# Este programa cuenta el numero de lineas, numero de clases, numero de metodos en un codigo fuente.

import os

tipo_recorrido = input("Desea recorrer un archivo o una carpeta? (A/C): ")
if tipo_recorrido.lower() == 'a':
    print("Recorriendo un archivo...")
    # Solicita al usuario la ruta del archivo
    ruta_archivo = input("Ingrese la ruta del archivo: ")

    with open(ruta_archivo, 'r') as archivo:
        contenido = archivo.read()
        print("Contenido del archivo leido correctamente.")

    # Verifica si el contenido no esta vacio
    if contenido:

        lineas = contenido.split('\n')
        clases = 0
        metodos = 0

        # Recorre cada linea para contar clases y metodos
        if len(lineas) == 0:
            print("El archivo esta vacio.")
        else:
            clases = sum(1 for linea in lineas if 'class ' in linea)
            metodos = sum(1 for linea in lineas if 'def ' in linea)
    else:
        print("El archivo esta vacio.")


    # Imprime los resultados
    print(f"El archivo contiene {len(lineas)} líneas.")
    print(f"El archivo contiene {clases} clases.")
    print(f"El archivo contiene {metodos} métodos.")


elif tipo_recorrido.lower() == 'c':
    print("Recorriendo una carpeta...")
    # Solicita al usuario la ruta de la carpeta
    ruta_carpeta = input("Ingrese la ruta de la carpeta: ")

    # Recorre todos los archivos en la carpeta
    for root, dirs, files in os.walk(ruta_carpeta):
        for nombre_archivo in files:

            # Abre cada archivo y lee su contenido
            with open(os.path.join(root, nombre_archivo), 'r') as archivo:
                contenido = archivo.read()
                print(f"Contenido del archivo {nombre_archivo} leido correctamente.")

                # Verifica si el contenido no esta vacio
                if contenido:

                    # Cuenta las lineas, clases y metodos
                    lineas = contenido.split('\n')
                    clases = 0
                    metodos = 0
                    
                    lineas = contenido.split('\n')
                    clases = sum(1 for linea in lineas if 'class ' in linea)
                    metodos = sum(1 for linea in lineas if 'def ' in linea)

                    # Imprime los resultados
                    print(f"El archivo {nombre_archivo} contiene {len(lineas)} líneas.")
                    print(f"El archivo {nombre_archivo} contiene {clases} clases.")
                    print(f"El archivo {nombre_archivo} contiene {metodos} métodos.")
                else:
                    print(f"El archivo {nombre_archivo} esta vacio.")

else:
    print("Tipo de recorrido no reconocido. Por favor, ingrese 'A' para archivo o 'C' para carpeta.")
