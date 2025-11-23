def estadisticas_producto(productos):
    while True: # Creamos el while. para repetir el menu y que se pueda ejecutar alaccion que ingrese el usuario
        print('1. UNIDADES TOTALES.')
        print('2. VALOR TOTAL.')
        print('3. PRODUCTO MÁS CARO.')
        print('4. PRODUCTO MAYOR STOCK.')
        print('5. SALIR.')
        verde ='\033[32m' # color
        cierre ='\033[0m' # cierre color
        opcion = input('INGRESA QUE DESEAS HACER?')
        """
        Las sigueintes opcionesmpara sumar cantidad,
        calcular total, el producto más caro y el de mayor stok, 
        esto mediante funsiones propias del archivo
        Las validaciones se hacen mediante if.
        """
        if opcion == '1':
            unidades_totales = sum(int(item['cantidad']) for item in productos)
            print(unidades_totales)
        elif opcion =='2':
            total = sum(float(item["precio"]) * float(item['cantidad']) for item in productos)
            print(f'{verde}{total}{cierre}')
        elif opcion == '3':
            producto_mas_caro = max(productos, key=lambda item: float(item['precio']))
            print(f'{producto_mas_caro["nombre"]}{producto_mas_caro["precio"]}')    
        elif opcion =='4':
            mayor_estock = max(productos, key=lambda item: float(item['cantidad']) )
            print(f'{mayor_estock["nombre"]} {mayor_estock["cantidad"]}') 
        elif opcion == '5':
            break
        else:
            print('OPCION NO VALIDA')