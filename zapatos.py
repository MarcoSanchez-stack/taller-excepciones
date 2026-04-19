# Inventario de Zapatos con Validación de Excepciones

def buscar_zapato():
    # Estructura de datos: Diccionario anidado
    inventario = {
        "running": {
            "nike": {"talla": 42, "color": "azul"},
            "adidas": {"talla": 40, "color": "negro"}
        },
        "formal": {
            "oxford": {"talla": 39, "color": "café"},
            "mocasín": {"talla": 41, "color": "negro"}
        },
        "casual": {
            "vans": {"talla": 38, "color": "blanco"}
        }
    }

    print("--- Buscador de Inventario ---")
    
    try:
        # 1. Validar el Tipo de Zapato
        tipo = input("Ingrese el tipo (running/formal/casual): ").lower()
        modelos = inventario[tipo] # Puede lanzar KeyError si el tipo no existe 

        # 2. Validar el Modelo
        modelo = input(f"¿Qué modelo de {tipo} busca?: ").lower()
        detalles = modelos[modelo] # Puede lanzar KeyError si el modelo no existe 

        # 3. Validar Talla y Color
        talla_pedida = int(input("Ingrese la talla que busca: "))
        color_pedido = input("¿En qué color lo prefiere?: ").lower()

        if detalles["talla"] == talla_pedida and detalles["color"] == color_pedido:
            print(f"\n✅ ¡Éxito! Tenemos los {modelo} en talla {talla_pedida} y color {color_pedido}.")
        else:
            print(f"\n❌ Lo sentimos. Tenemos el modelo, pero no en esa combinación de talla/color.")

    except KeyError:
        # Manejo de error cuando la clave no está en el diccionario 
        print("\n⚠️ Error: El tipo o modelo de zapato no se encuentra en nuestro inventario.")
    except ValueError:
        # Manejo de error si el usuario no ingresa un número en la talla 
        print("\n⚠️ Error: Por favor, ingresa un número válido para la talla.")
    except Exception as e:
        # Captura cualquier otro error inesperado [cite: 40]
        print(f"\n⚠️ Ocurrió un error inesperado: {e}")
    finally:
        # Siempre se ejecuta al terminar la consulta [cite: 52, 82]
        print("--- Consulta de inventario finalizada ---")

# Ejecutar el programa
buscar_zapato()