
#nombre = input("Cual es tu nombre? ")
#print("Hola " +  nombre)
#edad = int(input("Cual es tu edad? "))

#numero_final = 100 - edad
#print("La anos que te faltan para llegar a 100 son: " + str(numero_final))

#in the first example y tried a lot but i finally did it, so i used input for questions and i also learned what int,float and str are,
#At firt i didnt remember anything so i whatch some videos and i archieve to remember how to do it

nombre = input("Cual es tu nombre? ")
print(f"Hola {nombre}")
edad = int(input("Cual es tu edad? "))

numero_final = 100 - edad


if edad >= 100:
    print("ya llegaste a los 100 años")

else:
    print(f"Los años que te faltan para llegar a 100 son:  {numero_final}")
