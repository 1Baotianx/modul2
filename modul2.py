import os
os.system("cls")

print(10 + 10)

print(10 - 10)

print(10 * 10)

print(10 ** 10) #det gör upphöjt i

print(10 / 10) 

print(10 // 10) #delat utan decimaler

print(10 % 10) #modulus resten av en division



x = input("För och efternamn:" )

y = int(input("Ålder:" ))

print(x,  y)


tal1 = input("skriv ett tal:" )
tal2 = input("skriv ett tal:" )

summa = int(tal1) * int(tal2)

print("Summan av talen är:", summa)


längd = float(input("Längd i meter:" ))
vikt = float(input("Vikt i kg:" ))
x2 = längd ** 2
bmi = vikt / x2  

print("Ditt BMI är:", bmi)

print("Din ålder i veckor: ", y * 52)


kg = float(input("Vikt i kg: " ))
print("Vikt i lbs: ", kg * 2.20462)