import csv # importo csv
import os # importamos os

"""
Guarda la lista de los productos en un archivo csv
Si lista se encuentra vacio, creamos un CSV con solo los encabezados Nombre, Precio, Cantidad.
SI hay productos los escribe en. el csv con sus valores correespondientes s
"""
ARCHIVO = "productos.csv" #  creamos una costante que almacena la ruta
def guardar_productos_csv(productos): # creo una funcion con parametro para luego utlizarlo
   if not productos: # si el producto no existe
     with open(ARCHIVO, 'w', newline='', encoding='utf-8') as f: # Creamos un archivo en modo escritura
        escritor = csv.writer(f)
        escritor.writerow(['Nombre', 'Precio','Cantidad']) # Escribimos los encabezados
     print(f'INVENTARIO GUARDADO EN LA RUTA: {ARCHIVO}')
     return
   
   with open(ARCHIVO, 'w', newline='', encoding='utf-8') as f:
       escritor = csv.DictWriter(f, fieldnames=productos[0].keys())
       escritor.writeheader() #Escribimos los encabezados desde las claves de los diccionarios
       escritor.writerows(productos) # Escribimos todos los productos
   print(f'INVENTARIO GUARDADO EN LA RUTA: {ARCHIVO}')

   """
   Carga los productos desde un archivo csv
   y devuelve una lista de dicionarios
   Si no existe devuelve una lista vacia, 
   pero si si existe devuelve cada fila como diccionario clave, es decir Nombre, Valor y Precio
   """
def cargar_productos_csv():
   if not os.path.exists(ARCHIVO): # Verificamos que el archivo existan
      print('no existe')
      return []

   with open(ARCHIVO, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader) # Devuelve la lista de los productos