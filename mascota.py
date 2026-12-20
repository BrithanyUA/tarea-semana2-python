# ==============================================
# Asignatura: Programación Orientada a Objetos
# Estudiante: BRITHANY ARIANA ULLAURI AJILA
# Tarea Semana 2 - Mi primer modelo OOP en Python
# ==============================================

class Mascota:
    def __init__(self, nombre, tipo, edad, raza):
        self.nombre = nombre
        self.tipo = tipo
        self.edad = edad
        self.raza = raza

    def hacer_sonido(self, sonido):
        return f"{self.nombre} dice: ¡{sonido}!"

    def mostrar_informacion(self):
        return f"""
        Nombre: {self.nombre}
        Tipo:   {self.tipo}
        Edad:   {self.edad} años
        Raza:   {self.raza}
        """

mascota1 = Mascota("Kuty", "Perra", 1, "Salchicha")
mascota2 = Mascota("Mishi", "Gata", 2, "Común europea")

print("=== MI PRIMERA CLASE Y OBJETOS EN PYTHON ===")
print(mascota1.mostrar_informacion())
print(mascota1.hacer_sonido("Guau, guau!!"))
print("-" * 40)
print(mascota2.mostrar_informacion())
print(mascota2.hacer_sonido("¡Miau, miau!"))
