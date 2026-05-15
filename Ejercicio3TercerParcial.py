def TeperaturaPeguntarCorrecta(mensaje):
    while True:
        try:
            return int(input(mensaje))
            
        except ValueError:
            print("❌ Entrada inválida. Por favor, ingresa un número entero.")

def soicitar():
    temperaturas = []
    
    for i in range(5):
        solicitarTemperatura = TeperaturaPeguntarCorrecta(f"Ingrese la temperatura {i + 1}: ")
        temperaturas.append(solicitarTemperatura)
    return temperaturas

    

def evaluarTemperatura(temperatura):
    for temp in temperatura:
    
        match temp:
            case 0:
                print("Alerta: Punto de Congelación")
            case 100:
                print("Alerta: Punto de Ebullición")
            case _:
                estado = "Estado: Estable" if 10 <= temp <= 30 else "Estado: Crítico"
                print(estado)
           

evaluarTemperatura(soicitar())

