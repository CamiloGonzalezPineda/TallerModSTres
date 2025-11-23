"""
Creamos la función que se va a encargar de 
fusionar los archivos
Si el Producto existe le actualizamos la cantidad sumandole la nueva y cambiandole el precio por el nuevo
si no existe
lo agremos a la lista como nuevo
"""
def fucionar_archivo(productos_existentes, productos_subidos ): 
    for nuevo in productos_subidos:
     producto_encontrado = False # bandera para detectar si el producto ya esta en el inventario
 
     for exciste in productos_existentes: # Recorremos con for
         if exciste['nombre'].lower()== nuevo['nombre'].lower():
                exciste['cantidad'] = int(exciste['cantidad']) + int(nuevo['cantidad'])
                exciste['precio'] = float(nuevo['precio']) # ACtualizamos el precio con el del nuevo producto
                producto_encontrado = True
              
     if not producto_encontrado: # Si no se encuentra dejamos el anterior 
            productos_existentes.append(nuevo)
    
    print('Inventario fucionado correctamente')    
       