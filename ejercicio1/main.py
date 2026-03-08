from libro import Libro
from  ejercicio2.estudiante import Estudiante
from  ejercicio2.profesor import Profesor

# ─────────────────────────────────────────
#  1. Crear 5 objetos Libro
# ─────────────────────────────────────────
libro1 = Libro("978-0-06-112008-4", "Cien años de soledad",       "Gabriel García Márquez", 1967)
libro2 = Libro("978-84-376-0494-7", "Don Quijote de la Mancha",   "Miguel de Cervantes",    1605)
libro3 = Libro("978-84-322-1803-6", "La sombra del viento",       "Carlos Ruiz Zafón",      2001)
libro4 = Libro("978-0-14-028329-7", "El principito",              "Antoine de Saint-Exupéry",1943)
libro5 = Libro("978-84-204-8140-3", "Ficciones",                  "Jorge Luis Borges",      1944)

# ─────────────────────────────────────────
#  2. Array con todos los libros
# ─────────────────────────────────────────
catalogo = [libro1, libro2, libro3, libro4, libro5]

# ─────────────────────────────────────────
#  3. Volver un libro popular
# ─────────────────────────────────────────
libro1.set_popular(True)   # "Cien años de soledad" ahora es popular

# ─────────────────────────────────────────
#  4. Crear 6 Estudiantes
# ─────────────────────────────────────────
estudiante1 = Estudiante("E001", "Juan",     "Pérez",    "juan@uni.edu",     "Ingeniería Informática")
estudiante2 = Estudiante("E002", "María",    "Gómez",    "maria@uni.edu",    "Ciencias Sociales")
estudiante3 = Estudiante("E003", "Carlos",   "López",    "carlos@uni.edu",   "Arquitectura")
estudiante4 = Estudiante("E004", "Sofía",    "Martínez", "sofia@uni.edu",    "Derecho")
estudiante5 = Estudiante("E005", "Andrés",   "Ramírez",  "andres@uni.edu",   "Medicina")
estudiante6 = Estudiante("E006", "Valentina","Torres",   "valentina@uni.edu","Administración")

# ─────────────────────────────────────────
#  5. Crear 6 Profesores
# ─────────────────────────────────────────
profesor1 = Profesor("P001", "Ana",     "Smith",    "smith@uni.edu",   "Departamento de Física")
profesor2 = Profesor("P002", "Roberto", "Brown",    "brown@uni.edu",   "Departamento de Química")
profesor3 = Profesor("P003", "Laura",   "Wilson",   "wilson@uni.edu",  "Departamento de Biología")
profesor4 = Profesor("P004", "Miguel",  "García",   "garcia@uni.edu",  "Departamento de Historia")
profesor5 = Profesor("P005", "Claudia", "Herrera",  "herrera@uni.edu", "Departamento de Matemáticas")
profesor6 = Profesor("P006", "Diego",   "Morales",  "morales@uni.edu", "Departamento de Literatura")

# ─────────────────────────────────────────
#  6. Asignar al menos 3 libros a cada uno
# ─────────────────────────────────────────
print("=" * 55)
print("         PRÉSTAMOS DE LIBROS")
print("=" * 55)

# Estudiantes (límite: 3 libros)
print(estudiante1.prestar_libro(libro1))
print(estudiante1.prestar_libro(libro2))
print(estudiante1.prestar_libro(libro3))

print(estudiante2.prestar_libro(libro1))
print(estudiante2.prestar_libro(libro4))
print(estudiante2.prestar_libro(libro5))

print(estudiante3.prestar_libro(libro2))
print(estudiante3.prestar_libro(libro3))
print(estudiante3.prestar_libro(libro4))

print(estudiante4.prestar_libro(libro1))
print(estudiante4.prestar_libro(libro3))
print(estudiante4.prestar_libro(libro5))

print(estudiante5.prestar_libro(libro2))
print(estudiante5.prestar_libro(libro4))
print(estudiante5.prestar_libro(libro5))

print(estudiante6.prestar_libro(libro1))
print(estudiante6.prestar_libro(libro2))
print(estudiante6.prestar_libro(libro3))

# Profesores (límite: 5 libros)
print(profesor1.prestar_libro(libro1))
print(profesor1.prestar_libro(libro2))
print(profesor1.prestar_libro(libro3))

print(profesor2.prestar_libro(libro2))
print(profesor2.prestar_libro(libro4))
print(profesor2.prestar_libro(libro5))

print(profesor3.prestar_libro(libro1))
print(profesor3.prestar_libro(libro3))
print(profesor3.prestar_libro(libro5))

print(profesor4.prestar_libro(libro2))
print(profesor4.prestar_libro(libro3))
print(profesor4.prestar_libro(libro4))

print(profesor5.prestar_libro(libro1))
print(profesor5.prestar_libro(libro4))
print(profesor5.prestar_libro(libro5))

print(profesor6.prestar_libro(libro2))
print(profesor6.prestar_libro(libro3))
print(profesor6.prestar_libro(libro5))

# ─────────────────────────────────────────
#  7. Mostrar catálogo de libros
# ─────────────────────────────────────────
print("\n" + "=" * 55)
print("         CATÁLOGO DE LIBROS")
print("=" * 55)
for libro in catalogo:
    print(f"  {libro}")

# ─────────────────────────────────────────
#  8. Mostrar todos los estudiantes con sus libros
# ─────────────────────────────────────────
estudiantes = [estudiante1, estudiante2, estudiante3,
               estudiante4, estudiante5, estudiante6]

print("\n" + "=" * 55)
print(f"   TOTAL DE ESTUDIANTES: {len(estudiantes)}")
print("=" * 55)
for est in estudiantes:
    print(est)
    print("-" * 55)

# ─────────────────────────────────────────
#  9. Mostrar todos los profesores con sus libros
# ─────────────────────────────────────────
profesores = [profesor1, profesor2, profesor3,
              profesor4, profesor5, profesor6]

print("\n" + "=" * 55)
print(f"   TOTAL DE PROFESORES: {len(profesores)}")
print("=" * 55)
for prof in profesores:
    print(prof)
    print("-" * 55)