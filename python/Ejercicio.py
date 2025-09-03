'''
Requerimientos del programa:
Solicitar al usuario:
      Cantidad de metros consumidos
     Tipo de cliente, que puede ser: Residencial, Comercial o Industrial.
Calcular:
    Subtotal de consumo.
    Bonificaciones, si corresponde
    Recargos, si corresponde
    Subtotal, con recargos y bonificaciones.
    IVA aplicado (21%), si corresponde.
Total final a pagar.
Mostrar en pantalla el desglose de los cálculo
'''

CARGO_FIJO = 7000
COSTO_METRO = 200
IVA = .21

tipo_cliente = input("Ingrese el tipo de cliente: R / C / I")
metros_consumidos = int(input("Ingrese la cantidad de metros consumidos"))

subtotal_consumo = metros_consumidos * COSTO_METRO

variacion = 0

if (subtotal_consumo + CARGO_FIJO) < 35000 and tipo_cliente == "R":
    variacion += -.05

match tipo_cliente:
    case "R":

        if metros_consumidos < 30:
            variacion = -0.1
        elif metros_consumidos > 80:
            variacion = .15
        
    case "C":
        
        if metros_consumidos > 300:
            variacion = -.12
        elif metros_consumidos > 150:
            variacion = -.08
        elif metros_consumidos < 50:
            variacion = .05

    case "I":

        if metros_consumidos > 1000:
            variacion = -.3
        elif metros_consumidos > 500:
            variacion = -.2
        elif metros_consumidos < 200:
            variacion = .1

valor_variacion = subtotal_consumo * variacion
subtotal_consumo_variacion = subtotal_consumo + valor_variacion

subtotal = subtotal_consumo_variacion + CARGO_FIJO

valor_iva = subtotal * IVA

total = subtotal + valor_iva

print(f"El cliente de tipo {tipo_cliente} consumió {metros_consumidos}m3")
print(f"Su costo por consumo es de {subtotal_consumo} y tras aplicar descuentos o recargos, se convirtió en {subtotal_consumo_variacion}")
print(f"Tras aplicar el IVA del 21% ({valor_iva}), el costo total de su factura es de {total}")