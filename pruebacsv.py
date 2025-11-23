import csv # importamos el csv
prod_subidos = [ # Productos quemados para la prueba de fusión
    {'nombre': 'Manzana', 'precio': 2000, 'cantidad': 20},
    {'nombre': 'Bananas', 'precio': 1500, 'cantidad': 20},
    {'nombre': 'Leche', 'precio': 4000, 'cantidad': 5},
    {'nombre': 'Pan', 'precio': 2500, 'cantidad': 15},
    {'nombre': 'Huevos', 'precio': 3000, 'cantidad': 20},
]


"""
Creamos la función para el archivo csv que luego va a ser utilizado
Escribe los productos en prueba.csv con los encabezados, si se crea correctamente 
devuelve la lista de los productos
si hay error devuelve una lista vacia
"""

def pruebacsv(): 

    archivo = 'prueba.csv' # creamos la ruta del archivo csv

    try: # validamos con try y execp
        with open(archivo, 'w', newline='', encoding='utf-8') as f: # creamos el archivo en modo escritura
            escritor = csv.DictWriter(f, fieldnames=prod_subidos[0].keys())
            escritor.writeheader() # Escribimos el encabezado
            escritor.writerows(prod_subidos) # Escriimos los productos
            print(f'creado con exito{archivo}')
        return prod_subidos
    except FileNotFoundError: # detectamos el error
        print('error')
        return []


pruebacsv()