"""
Nombre: Hyrum Lopez Orozco
Proyecto: DigiPet
Propósito: Crear una mascota virtual que pueda comer,
jugar y pasear para mantenerse feliz y saludable.
"""


class DigiPet:

    # Inicializar la mascota
    def __init__(self, nombre):
        self.nombre = nombre
        self.felicidad = 100
        self.hambre = 100
        self.salud = 100
        self.vivo = True

    # Alimentar a la mascota
    def alimentar(self):
        self.hambre += 20
        self.salud += 5

        if self.hambre > 100:
            self.hambre = 100

        if self.salud > 100:
            self.salud = 100

        print(self.nombre, "ha comido. ¡Qué rico!")

    # Jugar con la mascota
    def jugar(self):
        self.felicidad += 15
        self.hambre -= 10

        if self.felicidad > 100:
            self.felicidad = 100

        if self.hambre < 0:
            self.hambre = 0

        print(self.nombre, "está jugando y está feliz!")

    # Pasear a la mascota
    def pasear(self):
        self.felicidad += 10
        self.salud += 10
        self.hambre -= 15

        if self.felicidad > 100:
            self.felicidad = 100

        if self.salud > 100:
            self.salud = 100

        if self.hambre < 0:
            self.hambre = 0

        print(self.nombre, "disfrutó mucho el paseo!")

    # El tiempo afecta a la mascota
    def pasar_tiempo(self):
        self.felicidad -= 5
        self.hambre -= 10
        self.salud -= 5

        if self.hambre < 0:
            self.hambre = 0

        if self.felicidad < 0:
            self.felicidad = 0

        if self.salud < 0:
            self.salud = 0

    # Revisar si la mascota sigue viva
    def revisar_estado(self):
        if self.hambre <= 0:
            print(self.nombre, "murió de hambre.")
            self.vivo = False

        elif self.salud <= 0:
            print(self.nombre, "murió por enfermedad.")
            self.vivo = False

        elif self.felicidad <= 0:
            print(self.nombre, "murió por soledad.")
            self.vivo = False

    # Mostrar los niveles de la mascota
    def mostrar_estado(self):
        print("\n----- ESTADO DE", self.nombre, "-----")
        print("Felicidad:", self.felicidad)
        print("Nivel de comida:", self.hambre)
        print("Salud:", self.salud)
        print("-------------------------------")


# Programa principal
def main():

    print("¡BIENVENIDO A DIGIPET!")

    nombre = input("¿Cómo quieres llamar a tu mascota? ")
    mascota = DigiPet(nombre)

    while mascota.vivo:

        mascota.mostrar_estado()

        print("\n1. Jugar")
        print("2. Alimentar")
        print("3. Pasear")
        print("4. Salir")

        opcion = input("¿Qué te gustaría hacer hoy? ")

        if opcion == "1":
            mascota.jugar()
            mascota.pasar_tiempo()

        elif opcion == "2":
            mascota.alimentar()
            mascota.pasar_tiempo()

        elif opcion == "3":
            mascota.pasear()
            mascota.pasar_tiempo()

        elif opcion == "4":
            print("¡Gracias por cuidar a", mascota.nombre, "!")
            break

        else:
            print("Opción incorrecta. Intenta otra vez.")
            continue

        mascota.revisar_estado()

    if not mascota.vivo:
        print("\nGAME OVER")
        print("Tu mascota ya no está contigo.")

    print("Gracias por jugar DigiPet.")


if __name__ == "__main__":
    main()
