# Programa para clasificar el nivel de satisfacción de los usuarios
 # Matriz con los datos: [ID, tiempo de uso en minutos, calificación]
registros = [
     [201, 45, 6],
     [202, 195, 9],
     [203, 90, 7],
     [204, 220, 10],
     [205, 50, 5]
 ]
 # Función para clasificar el nivel de satisfacción
def clasificar_satisfaccion(tiempo, calificacion):
     if tiempo > 180 and calificacion >= 9:
         return "Alto"
     elif tiempo < 60 or calificacion <= 5:
         return "Bajo"
     else:
         return "Medio"
 # Mostrar resultados
print("=" * 50)
print("INFORME DE NIVEL DE SATISFACCIÓN")
print("=" * 50)
print(f"{'ID Usuario':<15} | {'Nivel de Satisfacción':<20}")
print("-" * 50)
for registro in registros:
     id_usuario = registro[0]
     tiempo_uso = registro[1]
     calif = registro[2]
     nivel = clasificar_satisfaccion(tiempo_uso, calif)
     print(f"{id_usuario:<15} | {nivel:<20}")
     print("=" * 50)
