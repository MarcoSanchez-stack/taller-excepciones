try:
    archivo = open("palabras.txt", "w") # Abre para escribir
    print("Ingresa 10 palabras:")
    for i in range(10):
        palabra = input(f"{i+1}: ")
        archivo.write(palabra + "\n")
except Exception as e:
    print(f"Ocurrió un error al guardar: {e}")
else:
    print("¡Archivo guardado con éxito!")
finally:
    archivo.close() # Siempre se cierra el recurso
    print("Archivo cerrado correctamente.")