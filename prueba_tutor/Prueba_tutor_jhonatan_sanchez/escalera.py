piso_actual = int(input("En que piso te encuentras?: "))

while piso_actual > 1:
    print(f"\nBajando al piso {piso_actual - 1}")
    piso_actual -= 1
    print("Ahora estas en el piso", piso_actual)

print("\nHas llegado al piso 1")