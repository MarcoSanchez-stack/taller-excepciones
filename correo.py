def validar_correo(correo):
    if "@" not in correo or "." not in correo:
        # Lanzamos una excepción manual como dice la página 8 del PDF [cite: 87]
        raise ValueError("El correo debe contener '@' y un punto '.'")
    return "Correo válido"

try:
    email = input("Introduce tu correo: ")
    print(validar_correo(email))
except ValueError as e:
    print(f"Error: {e}") # Captura el error específico [cite: 31, 36]