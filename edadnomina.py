from datetime import datetime

try:
    anio_nacimiento = int(input("¿En qué año naciste? ")) # Puede fallar si no es número [cite: 16]
    sueldo_base = float(input("Ingresa tu sueldo mensual: "))
    
    # Cálculo de edad
    edad = datetime.now().year - anio_nacimiento
    
    # Cálculo de nómina (15 días + Auxilio de transporte)
    pago_quincena = (sueldo_base / 2) + (162000 / 2) # Valor aprox de auxilio en Colombia
    
except ValueError:
    print("Error: Por favor ingresa solo valores numéricos.")
else:
    # Se ejecuta si no hubo errores [cite: 47, 48]
    print(f"Tienes {edad} años.")
    print(f"Tu pago de quincena es: ${pago_quincena:,.2f} COP")
finally:
    print("Proceso de nómina finalizado.") # [cite: 81, 82]