##Una persona recibe un préstamo de 10,000 en un banco y desea saber cuánto pagará de interés si el banco cobra una tasa del 27% anual,
##imprime en pantalla cuanto pagara el primer año de intereses y el monto total a pagar
##También calcula e imprime la cantidad que debe abonar mes a mes durante el año.
Prestamo=10000
Tasa=0.27
Intereses=Prestamo*Tasa
print("El pago de intereses será de:", Intereses)
Monto_total=Prestamo+Intereses
print("El Monto total a pagar es de:",Monto_total)
Abono=Monto_total/12
print("El Abono a pagar por mes es de:",Abono)
##Algoritmo que calcule el porcentaje de niños y niñas en un salón de clases de primaria
Niños=int(input("Ingrese la cantidad de niños en un salón"))
Niñas=int(input("Ingrese la cantidad de niñas en un salón"))
Total=Niños+Niñas
Porcentaje_niños=Niños*100/Total
Porcentaje_niñas=Niñas*100/Total
print(f"El pocentaje de niños es de: {Porcentaje_niños:.2f} y el porcentaje de niñas es de: {Porcentaje_niñas:.2f}")
##Calcular el nuevo salario de un empleado que obtuvo un incremento del 8% en su sueldo base, pero también se le hace un descuento
##del 2.5% por impuestos ¿Cuánto ganará con este aumento?
Sueldo_base=float(input("Ingrese el suedo base"))
Incremento=Sueldo_base*0.08
Sueldo_con_aumento=Sueldo_base+Incremento
Impuestos=Sueldo_con_aumento*0.025
Descuento=Sueldo_con_aumento-Impuestos
print(f"El aumento que recibirá al final será de: {Descuento}")