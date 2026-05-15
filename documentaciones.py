# 1111111111111111111111111111111
  # Solicita la etiqueta al usuario, elimina espacios extras con .strip() y convierte a mayúsculas con .upper()
etiqueta = input("Ingrese la etiqueta de rastreo (formato AÑO-CATEGORÍA-PAÍS), ejemplo (2024 TECNOLOGIA SV): ").strip().upper()

# Validación de seguridad: Verifica si la variable está vacía o no contiene texto válido
if not etiqueta or etiqueta == "":
    # Informa el error al usuario si la condición de arriba se cumple
    print("Error: La etiqueta de rastreo está vacía.")
else:
    # Bloque que se ejecuta si la etiqueta es válida
    
    # Aplica Slicing desde el índice 5 hasta el 15 para extraer el texto central de la categoría
    categoria = etiqueta[5:15]
    # Muestra en la pantalla la categoría que fue extraída con el slicing
    print(f"Categoría: {categoria}")

    # Aplica Slicing con índice negativo [-2:] para obtener los últimos dos caracteres correspondientes al país
    pais = etiqueta[-2:] 
    # Muestra en la pantalla las siglas del país extraído
    print(f"País: {pais}")

    # Aplica el Operador Ternario en una sola línea para evaluar el país
    # Si 'pais' es igual a "SV" asigna "Ruta Local", de lo contrario asigna "Ruta Internacional"
    resultado = "Ruta Local" if pais == "SV" else "Ruta Internacional"
    # Imprime el resultado final determinado por el operador ternario
    print(resultado)


# 22222222222222222222222222222222222222222222222222222

# Importa el módulo decimal para manejar operaciones numéricas de alta precisión bancaria
import decimal

# Inicializa la variable total en cero, guardándola explícitamente como un objeto Decimal
total = decimal.Decimal('0.00')

# Define una función para solicitar y validar que el usuario ingrese un número correcto
def pedirNumero(mensaje):
    # Inicia un bucle infinito que se romperá solo cuando se reciba un dato válido
    while True:
        # Bloque try para intentar ejecutar el código que puede fallar
        try:
            # Solicita el dato, lo convierte a Decimal y lo retorna saliendo de la función
            return decimal.Decimal(input(mensaje))
        # Captura el error específico si el usuario ingresa texto en lugar de un número
        except (decimal.InvalidOperation, ValueError):
            # Muestra un mensaje de advertencia en la consola
            print("❌ Entrada inválida. Por favor, ingresa un número válido.")
            # El bucle while interno continúa y vuelve a pedir el número sin cerrar el programa

# Inicia el bucle principal de la terminal de cobro que procesará los productos de forma indefinida
while True:
    # Llama a la función pedirNumero para obtener de forma segura el precio del producto
    precio = pedirNumero("Ingrese el precio del producto (o 0 para finalizar): ")

    # Evalúa si el precio ingresado es exactamente igual a cero
    if precio == 0:
        # Muestra en pantalla el total acumulado de la compra usando una estructura f-string f""
        print(f"Total acumulado: ${total}")
        # Muestra un mensaje de despedida en la consola
        print("Cerrando el terminal de cobro. ¡Gracias por su compra!")
        # Rompe el bucle while principal de forma definitiva para finalizar el script
        break
    # Evalúa si el precio ingresado es un número negativo
    elif precio < 0:
        # Muestra un mensaje de error advirtiendo que no se aceptan valores negativos
        print("❌ Error: El precio no puede ser negativo. Intenta de nuevo.")
        # Utiliza la sentencia continue para saltar al inicio del bucle sin sumar nada al total
        continue
    # Bloque que se ejecuta si el precio es un número positivo válido
    else:
        # Suma de manera acumulativa el precio del producto actual al total general
        total += precio

# 333333333333333333333333333333333


# Define una función para asegurar que el usuario ingrese un número entero válido
def TeperaturaPeguntarCorrecta(mensaje):
    # Inicia un bucle infinito que se detendrá solo al recibir un entero correcto
    while True:
        # Bloque de prueba para interceptar errores de escritura
        try:
            # Solicita el dato en consola, lo convierte a tipo entero (int) y lo retorna
            return int(input(mensaje))
        # Captura la excepción si el usuario ingresa letras o símbolos en vez de números
        except ValueError:
            # Muestra un mensaje de error explicativo en la pantalla
            print("❌ Entrada inválida. Por favor, ingresa un número entero.")

# Define la función para recopilar las 5 lecturas del sensor
def soicitar():
    # Inicializa una lista vacía para almacenar las temperaturas
    temperaturas = []
    
    # Crea un bucle for que se repetirá exactamente 5 veces (índices del 0 al 4)
    for i in range(5):
        # Llama a la función de validación pasando un mensaje dinámico con el número de lectura
        solicitarTemperatura = TeperaturaPeguntarCorrecta(f"Ingrese la temperatura {i + 1}: ")
        # Añade la temperatura capturada al final de la lista utilizando .append()
        temperaturas.append(solicitarTemperatura)
    # Devuelve la lista completa con los 5 datos almacenados
    return temperaturas

# Define la función para procesar y evaluar las alertas de cada temperatura
def evaluarTemperatura(temperatura):
    # Itera de forma secuencial cada uno de los valores contenidos en la lista recibida
    for temp in temperatura:
    
        # Implementa la estructura match-case para evaluar el valor actual de la variable 'temp'
        match temp:
            # Evalúa si la temperatura es exactamente igual a 0
            case 0:
                # Imprime el mensaje específico de alerta por frío extremo
                print("Alerta: Punto de Congelación")
            # Evalúa si la temperatura es exactamente igual a 100
            case 100:
                # Imprime el mensaje específico de alerta por calor extremo
                print("Alerta: Punto de Ebullición")
            # Caso por defecto (_) que se ejecuta si el número no es ni 0 ni 100
            case _:
                # Aplica un Operador Ternario interno para comprobar el rango estable (entre 10 y 30 inclusive)
                estado = "Estado: Estable" if 10 <= temp <= 30 else "Estado: Crítico"
                # Muestra el resultado determinado por el operador ternario en la consola
                print(estado)
           
# Llama a la función evaluarTemperatura pasando como argumento la lista generada por la función soicitar()
evaluarTemperatura(soicitar())

# 444444444444444444444444444444444444444444444444444444444444444444444444444444444


# Inicia un bucle for que recorre una secuencia numérica exacta desde el 1 hasta el 50 usando range()
for registroid in range(1, 51):
   
    # Protocolo de Parada: Evalúa si el identificador del registro actual es exactamente igual a 42
    if registroid == 42:
        # Imprime en la consola un mensaje de advertencia indicando la brecha de seguridad
        print("⚠️ Amenaza de seguridad detectada. Deteniendo auditoría.")
        # Utiliza la sentencia break para romper y finalizar el bucle for de forma inmediata
        break 
        
    # Filtro de Omisión: Verifica si el ID del registro es divisible entre 3 (múltiplo de 3) usando el operador residuo %
    if registroid % 3 == 0:
        # Utiliza la sentencia continue para saltar el resto del bloque de código y pasar al siguiente número del bucle
        continue  
    
    # Imprime en pantalla el estado del registro actual usando una estructura f-string f""
    print(f"Procesando registro ID: {registroid}")


    # 555555555555555555555555555555555555555555555555555555555555555555

    # Define una función para transformar y formatear el nombre completo según la normativa de privacidad
def formatearnombre(nombrecompleto):
    # Divide la cadena de texto en una lista de palabras individuales utilizando el método .split()
    partes = nombrecompleto.split()
    # Aplica Slicing con paso negativo [[::-1]] para invertir el orden de los elementos de la lista
    partesinvertidas = partes[::-1]
    
    # Inicializa una lista vacía para almacenar las palabras ya modificadas con los puntos
    resultado = []

    # Primer bucle (externo): Recorre secuencialmente cada palabra de la lista ya invertida
    for palabra in partesinvertidas:
        # Inicializa una cadena de texto vacía para ir armando la palabra letra por letra
        palabraconpunto = ""
        # Segundo bucle (anidado): Recorre de forma individual cada letra de la palabra actual
        for letra in palabra:
            # Concatena la letra actual seguida de un punto en la variable acumuladora
            palabraconpunto += letra + "."
        # Remueve el último punto sobrante al final de la palabra usando .strip(".") y la añade a la lista resultado
        resultado.append(palabraconpunto.strip("."))  

    # Une las palabras procesadas de la lista usando un espacio en blanco como separador y retorna el string final
    return ' '.join(resultado)

# Solicita al usuario su nombre completo mediante la consola usando la función input()
nombreusuario = input("Por favor, ingresa tu nombre completo (Nombre y Apellido): ")
# Llama a la función formatearnombre pasando la entrada del usuario y guarda el resultado
nombreformateado = formatearnombre(nombreusuario)
# Muestra en la pantalla el resultado final del nombre transformado usando una estructura f-string f""
print(f"Nombre formateado: {nombreformateado}")
    


