motos = {
    'M001': ['Honda', 'CB190R', 2020, 190],
    'M002': ['Yamaha', 'FZ25', 2019, 250],
    'M003': ['Suzuki', 'GN125', 2015, 125],
    'M004': ['Honda', 'XR150', 2022, 150],
    'M005': ['Kawasaki', 'Ninja400', 2021, 400],
    'M006': ['Honda', 'CB1', 2010, 125],
    'M007': ['Yamaha', 'YBR125', 2012, 125],
}
 
mantenciones = {
    'M001': ['01-03-2025', '05-03-2025'],
    'M002': ['15-06-2025', 'En taller'],
    'M003': ['20-01-2025', '22-01-2025'],
    'M004': ['10-05-2025', 'En taller'],
    'M005': ['02-02-2025', '10-02-2025'],
    'M006': ['18-04-2025', '20-04-2025'],
    'M007': ['30-06-2025', 'En taller'],
}

def buscar_moto(busc,dic):
   for busc in dic:
      print(busc[dic])
#ejercisio 1:

def motos_atendidas_por_marca(marca):
    total=0
    for id_moto, datos in motos.items():
        if datos[0].lower() == marca.lower():
            if mantenciones[id_moto][1] != 'En taller':
                total += 1
    print(f'El total de motos atendidas por {marca} es: {total}')

# Ejercisio 2:

def busqueda_por_cilindrada(cc_min, cc_max):
    resultado = []
    for id_moto, datos in motos.items():
        marca = datos[0]
        modelo = datos[1]
        cilindrada = datos[3]
        if cilindrada >= cc_min and cilindrada <= cc_max:
            if mantenciones[id_moto][1].lower() == 'en taller':
                resultado.append(f'{marca} {modelo} -- {id_moto}')
    if resultado:
        resultado.sort(key=str.lower)
        for texto in resultado:
            print(texto)
    else:
        print('No se han encontrado elementos')

# Ejercisio 3:

def actualizar_fecha_salida(id_moto, nueva_fecha):
   if id_moto in mantenciones:
      mantenciones[id_moto][1] = nueva_fecha
      return True
   return False

#Ejercisio 4:

def validarid(id_moto):
    return id_moto.strip() != '' and id_moto not in motos

def validartexto(texto):
    return texto.strip() != ''

def validarcilindrada(cilindrada):
    return cilindrada.isdigit() and 50 <= int(cilindrada) <= 2000

def validaranio(anio):
    return anio.isdigit() and int(anio) >= 1980


def Agregarmoto():
    id_moto = input('ingrese el id de la moto: ')
    if not validarid(id_moto):
        print('El id de la moto no debe estar vacio o ya existe dentro de la lista de motos')
        return
    marca= input('ingrese la marca de la moto: ')
    if not validartexto(marca):
        print("La marca a ingresar no puede estar vacio")
        return
    modelo = input('ingrese el modelo de la moto: ')
    if not validartexto(modelo):
        print('La marca a ingresar no puede estar vacia')
        return
    anio = input('ingrese el año de la moto: ')
    if not validaranio(anio):
        print("El año a registrar debe ser un numero y no debe ser menor al año 1980")
        return
    cilindrada= input('ingrese la cilindrada a registrar')
    if not validarcilindrada(cilindrada):
        print('La cilindrada debe ser un numero entero, con cilindrada minima de 50 y maxima de 2000')
        return
    fecha_ingreso = input('ingrese la fecha de ingreso de la moto')
    if not validartexto(fecha_ingreso):
        print('la fecha de ingreso no puede estar vacia o solo con espacios')
        return
    fecha_salida = input('ingrese la fecha de salida de la moto')
    if not validartexto(fecha_salida):
        print('la fecha de salida no puede estar vacia o solo con espacios')
        return
    motos[id_moto] = [marca, modelo, int(anio), int(cilindrada)]
    mantenciones[id_moto] = [fecha_ingreso, fecha_salida]
    print("Moto añadida exitosamente!")
    
def eliminarmoto(id_moto):
   if id_moto in motos:
      del motos[id_moto]
      del mantenciones[id_moto]
      return True
   return False

while True:
   print("MENU PRINCIPAL")
   print("1.-Buscar motos atendidas por marca ")
   print("2.-Buscar por rango de cilindrada")
   print("3.-actualizar fecha de salida")
   print("4.-agregar moto")
   print("5.-eliminar moto")
   print("6.-salir")
   op= input('Seleccione una opcion: ')
   match op:
       case '1':
           marca=input('ingrese la marca de la moto a consultar')
           motos_atendidas_por_marca(marca)
       case '2':
           while True:
               try:
                cc_min= int(input('ingrese la cilindrada minima'))
                cc_max= int(input('ingrese la cilindrada maxima'))
                busqueda_por_cilindrada(cc_min, cc_max)
                break
               except:
                   print('Las cilindradas minimas y maximas deben ser numero entero')
       case '3':
           while True:
            id_moto= input('ingresa el id de la moto a modificar: ')
            fecha_nueva= input('ingresa la fecha nueva de la moto ingresada: ')
            
            resultado = actualizar_fecha_salida(id_moto, fecha_nueva)
            if resultado:
                print('salida realizada con exito')
            else:
                print('el identificador no existe')
            Q= input("Desea registrar otra salida (s/n)?")
            if Q.lower() != 's':
                break
       case '4':
           Agregarmoto()
       case '5':
           id_moto=input('ingrese el id de moto a eliminar')
           resultado = eliminarmoto(id_moto)
           if resultado:
               print('Se ha eliminado la moto con exito')
           else:
               print('El id de moto a eliminar no existe')
       case '6':
           print("Saliendo del sistema, Buen dia!")
           break
       case _:
           print("Error: Ingrese una opcion valida")

           #final