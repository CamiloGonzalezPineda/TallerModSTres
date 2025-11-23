# importamos las funciones que necesitamos utilizar
from persistenciaCsv import cargar_productos_csv, guardar_productos_csv
from estadisticas import estadisticas_producto
from fucionar import fucionar_archivo
from pruebacsv import pruebacsv
#-----------------------BUSCAR PRODUCTO-------------------------------
def buscar(productos): # Creamos la función de buscar productos
    while True:
        print('-------------PRODUCTOS------------------')
        traer = input('INGRESA PRODUCTO:')
        for p in productos:
            if p['nombre'] == traer:
             print(f'{p["nombre"]:<15}{p["precio"]:<15}{p["cantidad"]:<15}')
             return None
        else:
            print('NO EXISTE EL PRODUCTO')
"""
Menjamos las validaciones con try y excep para prevenir
ingreso de datos erroneos
"""
def crear(productos):  # Creamos la función de crear productos
    contador_filaerroneas = 0 # contador inicalizado en cero para contar los errores
    print('-------------PRODUCTOS------------------')
    while True:
        try:
            nombre = str(input('INGRESA NOMBRE PRODUCTO: ')).strip()
            if nombre == "":
                print('No se permite dejar la casilla vasia')
                raise ValueError
            for p in productos:
             if p['nombre'].lower() == nombre.lower():
                print('producto ya exite')
                raise ValueError
            break
        except ValueError:
                contador_filaerroneas += 1
              

    while True:
        try:    
            precio = float(input('INGRESA EL PRECIO DEL PRODUCTO: '))
            
            if precio < 0:
             raise ValueError   
            break                  
        except ValueError:
            contador_filaerroneas += 1
            print('Ingrese valor valido')
    while True:
        try:        
            cantidad = int(input('INGRESA LA CANTIDAD DEL PRODUCTO: '))
            if cantidad < 0:
              raise ValueError
            break  
        except ValueError:
            contador_filaerroneas += 1
            print('Ingrese valor valido') 

    """ Creamos un diccionario para recivir los datos 
        ingresados por el usuario y  almacenar los datos en en la lista
        para luegos er utilizados previamente
    """

    almacenar={
            'nombre': nombre,
            'precio': precio,
            'cantidad': cantidad,  
        }
    productos.append(almacenar) # Agregamos los productos
    guardar_productos_csv(productos) # Guardamos el inventario actualizado en el archivo csv 
    print(f'Errores detectados: {contador_filaerroneas}') # Contador de errores
#---------------------Estadisticas------------------------------

#---------------------LEER------------------------------
def leer(productos):
    productos = cargar_productos_csv()
    if not productos:
        print('-------------NO HAY PRODUCTOS----------------')
        return
    azul ='\033[34m'
    cieraz ='\033[0m'
    print(f'{azul}{"NOMBRE":<15}{"PRECIO:":<15}{"CANTIDAD":<15}{cieraz}') # imprimir encabezado
    print(f'-' * 40)
    for producto in productos: # Recorremos el inventario para imprimirlo
     verde ='\033[32m'
     cierre ='\033[0m'
     print(f'{producto["nombre"]:<15}{verde}{producto["precio"]:<15}{cierre}{producto["cantidad"]:<15}')# imprimos el inventario
     print(f'-' * 40)

    

#---------------------ACTUALIZAR-----------------------------

def actualizar(productos):
    buscar= input('INGRESA NOMBRE DEL PRODUCTO A ACTUALIZAR: ')
    for producto in productos: # recorremos el inventario para verificar que el producto exista
        if producto['nombre'] == buscar:
            print(f'PRODUCTO ENCONTRADO: {producto}')
            """
            Creamos las variables que van a recivir los nuevos 
            datos para poder actualizar los productos.
            """
            nuevo_nombre = input('INGRESE NOMBRE NUEVO: ')
            nuevo_precio = input('INGRESE PRECIO NUEVO: ')
            nueva_cantidad = input('INGRESE CANTIDAD NUEVA: ')

            if nuevo_nombre:
                producto['nombre'] = nuevo_nombre
            if nuevo_precio:
                producto['precio'] = float(nuevo_precio)
            if nueva_cantidad:
                producto['cantidad'] = int(nueva_cantidad)
              
            guardar_productos_csv(productos) # llamamos a la función que se encarga de guardar productos desde el csv
            print('producto actualizado')
            return
        
            
    print('PRODUCTO NO ENCONTRADO')


#---------------------ELIMINAR-----------------------------

"""
En esta función recorremos con for para poder enconrtar 
el producto que coincidacon el nombre que se ingreso 
y poder verificar que exia
para poder eliminarlo.
"""
def eliminar(productos):
    buscar = input('INGRESE EL NOMBRE DEL PRODUCTO A ELIMINAR: ') 
    for producto in productos:
        if producto["nombre"] == buscar:
            print(f'PRODUCTO ENCONTRADO {producto}')
            print('DESEA ELIMINAR EL PRODUCTO?')
            respuesta = input('INGRESE SI O NO').lower()
            if respuesta == "si":
                productos.remove(producto)
                guardar_productos_csv(productos)
                print('producto eliminado')
                return
            elif respuesta == "no":
                print('SE CANCELO LA ACCIÓN')
                return

    print('PRODUCTO NO ENCONTRADO: ')    
def menu(): # Imprimos el menu
    productos = cargar_productos_csv()
    while True:
        print('1.AGREGAR INVENTARIO: ')
        print('2.MOSTRAR INVENTARIO: ')
        print('3.ACTUALIZAR INVENTARIO: ')
        print('4, ELIMINAR PRODUCTO: ')
        print('5, BUSCAR PRODUCTO: ')
        print('6, ESTADISTICAS: ')
        print('7, FUCIONAR: ')
        print('8.SALIR')
        opcion = int(input('INGRESE OPCION: '))
        """
        Se llaman todas las funsiónes para poder
        ejecutar los procesos del inventario

        """
        if opcion > 9:
            print('opcion no valida')
        if opcion == 1:
                crear(productos)
        elif opcion == 2:
                leer(productos)
        elif opcion == 3:
                actualizar(productos)
        elif opcion == 4:
              eliminar(productos)
        elif opcion == 5:
              buscar(productos)
        elif opcion == 6:
            estadisticas_producto(productos)      
        elif opcion == 7: # Opcion que se encarga de llamar la función e fucionar
            elegir = input('desea fucionar SI o N0: ').lower()
            if elegir == "si":
                productos_cargados = pruebacsv()
                if productos_cargados:
                    fucionar_archivo(productos,productos_cargados) # Fucionamos productos con los nuevos productos
                    guardar_productos_csv(productos) # Guardamos el inventario actualizado en el arvhivo csv 

                else:
                    print('no se encontraron Productos para poder fusionar')  
            if elegir == "no":
                print('Proceso cancelado')   

        elif opcion == 8:
             print('---------HASTA LA PROXIMA--------')
             
             break    
        else:      
            print('OPCION NO VALIDAD')
 
if __name__ == "__main__": # Evita que se ejecute la función en otras partes del codigo cuando se es imporatada
    menu()