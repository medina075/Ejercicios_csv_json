import json,os
def aprendices():
    usuarios = []
    print("Bienvenido al sistema de gestion de aprendices")
    while True:
        menu = input(f"1:crear \n2:actualizar \n3:leer \n4:Eliminar \n5:salir \n")
        match menu:
            case "1":
                with open('usuarios.json', 'w', encoding="utf-8") as f:
                    while True:
                        nombre = input("Nombre: ").capitalize()
                        apellido = input("Apellido: ").capitalize()
                        direccion = input("Direccion: ").capitalize()
                        telefono = input("Telefono: ")
                        ficha = input("Ficha: ")
                        usuario = {
                            "Nombre": nombre,
                            "Apellido": apellido,
                            "Direccion": direccion,
                            "Telefono": telefono,
                            "Ficha": ficha
                        }
                        usuarios.append(usuario)
                        salir = input("desea agregar mas usuarios o salir :\n 1.continuar \n 2.salir ")
                        if salir == "2":
                            break
                    json.dump(usuarios, f, indent=4, ensure_ascii=False)
            case "2":
                try:
                    with open("usuarios.json", "r", encoding="utf-8") as f:
                        usuarios = json.load(f)
                except FileNotFoundError:
                    print("No hay registros para actualizar.")
                    continue

                dato = input(
                    "Ingrese el nombre del dato a actualizar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                buscar = input(f"Ingrese el valor actual del dato '{dato}': ").capitalize()
                nuevo_valor = input(f"Ingrese el nuevo valor para '{dato}': ").capitalize()

                actualizado = False
                for usuario in usuarios:
                    if usuario.get(dato) == buscar:
                        usuario[dato] = nuevo_valor
                        actualizado = True

                if actualizado:
                    with open("usuarios.json", "w", encoding="utf-8") as f:
                        json.dump(usuarios, f, indent=4, ensure_ascii=False)
                    print("Registro actualizado correctamente.")
                else:
                    print("No se encontró ningún registro con ese valor.")

            case "3":
                try:
                    with open("usuarios.json", "r", encoding="utf-8") as f:
                        usuarios = json.load(f)
                        for usuario in usuarios:
                            print(usuario)
                except FileNotFoundError:
                    print("No hay registros para mostrar.")

            case "4":
                if os.path.exists("usuarios.json"):
                    with open("usuarios.json", "r", encoding="utf-8") as f:
                        usuarios = json.load(f)
                else:
                    print("No hay registros para eliminar.\n")
                    continue

                dato = input(
                    "Ingrese el dato por el que desea eliminar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                valor = input(f"Ingrese el valor del dato '{dato}' a eliminar: ").capitalize()

                encontrados = [u for u in usuarios if u.get(dato) == valor]

                if encontrados:
                    print(f"Se encontraron {len(encontrados)} registro(s) con {dato} = {valor}")
                    confirmar = input("¿Desea eliminar estos registros? 1.si 2 no: ").lower()
                    if confirmar == "1":
                        usuarios = [u for u in usuarios if u.get(dato) != valor]
                        with open("usuarios.json", "w", encoding="utf-8") as f:
                            json.dump(usuarios, f, indent=4, ensure_ascii=False)
                        print("Registro(s) eliminado(s) correctamente.\n")
                    else:
                        print("Eliminación cancelada.\n")
                else:
                    print("No se encontró ningún registro con ese valor.\n")

            case "5":
                print("Saliendo del sistema...")
                break
            case _:
                print("Opción no válida, por favor intente de nuevo.")

def main():
    aprendices()
if __name__ == '__main__':
    main()

