# 1 - misol
def kvadrat(x):
    return x * x

print(kvadrat(5))
print(kvadrat(10))



# 2 - misol
def salomlash():
    print("Xush kelibsiz!")

for _ in range(3):
    salomlash()


# 3 - misol
def chegirma(narx, foiz=10):
    return narx * (1 - foiz / 100)

print(chegirma(100))
print(chegirma(200))


# 4 - misol
def tekshir_yosh(age):
    if age >= 18:
        print("Ruxsat berildi")
    else:
        print("Ruxsat yo‘q")

tekshir_yosh(20)
tekshir_yosh(15)



# 5 - misol
def musbatmi(x):
    return x > 0

print(musbatmi(5))
print(musbatmi(-3))

