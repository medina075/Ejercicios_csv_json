import csv
def aprendices():
 usuarios = []
 print("Bienvenido al programa porfavor seleccione alguna de las opciones: ")
 while True:
        menu = input(f"1:crear \n2:actualizar \n3:leer \n4:salir\n")
        match menu:
            case "1":
                with open('usuarios.csv', 'w', newline="", encoding="utf-8") as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(["Nombre", "Apellido", "Direccion", "Telefono", "Ficha"])
                    while True:
                        nombre = input("Nombre: ").capitalize()
                        apellido = input("Apellido: ").capitalize()
                        direccion = input("Direccion: ").capitalize()
                        telefono = input("Telefono: ")
                        ficha = input("Ficha: ")
                        usuarios.append(nombre)
                        usuarios.append(apellido)
                        usuarios.append(direccion)
                        usuarios.append(telefono)
                        usuarios.append(ficha)
                        writer.writerow([nombre, apellido, direccion, telefono, ficha])
                        salir = input("desea agregar mas usuarios o salir :\n 1.continuar \n 2.salir ")
                        if salir == "2":
                            break
            case "2":

                with open("usuarios.csv", "r", encoding="utf-8") as csvfile:
                    reader = list(csv.DictReader(csvfile))

                if not reader:
                    print("No hay registros para actualizar.")
                    continue

                campo = input(
                    "Ingrese el nombre del campo a actualizar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                buscar = input(f"Ingrese el valor actual del campo '{campo}': ").capitalize()
                nuevo_valor = input(f"Ingrese el nuevo valor para '{campo}': ").capitalize()

                actualizado = False
                for fila in reader:
                    if fila[campo] == buscar:
                        fila[campo] = nuevo_valor
                        actualizado = True

                if actualizado:
                    with open("usuarios.csv", "w", newline="", encoding="utf-8") as csvfile:
                        writer = csv.DictWriter(csvfile,
                                                fieldnames=["Nombre", "Apellido", "Direccion", "Telefono", "Ficha"])
                        writer.writeheader()
                        writer.writerows(reader)
                    print("Registro actualizado correctamente.")
                else:
                    print("No se encontró ningún registro con ese valor.")

            case "3":
                with open("usuarios.csv", "r", encoding="utf-8") as csvfile:
                    reader = csv.DictReader(csvfile)
                    for linea in csvfile:
                        print(linea.strip())
            case "4":
                break
            case _:
                print("no se puede estar en el archivo ")

def main():
    aprendices()
if __name__ == '__main__':
    main()

