import decimal
total = decimal.Decimal('0.00')

def pedirNumero(mensaje):
    while True:
        try:
            return decimal.Decimal(input(mensaje))
        except decimal.InvalidOperation:
            print("❌ Entrada inválida. Por favor, ingresa un número válido.")



while True:
    precio = pedirNumero("Ingrese el precio del producto (o 0 para finalizar): ")

    if precio == 0:
        print(f"Total acumulado: ${total}")
        print("Cerrando el terminal de cobro. ¡Gracias por su compra!")
        break
    elif precio < 0:
        print("❌ Error: El precio no puede ser negativo. Intenta de nuevo.")
        continue
    else:
        total += precio
        