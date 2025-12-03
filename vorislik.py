
# 1."Kompyuter" klassini yaratish va undan "Noutbuk" va "Planshet" klasslarini voris qilish.
# class Kompyuter:
#     def __init__(self,brand,model,rangi):
#         self.brand=brand
#         self.model=model
#         self.rangi=rangi

#     def __str__(self):
#         return f"Brandi {self.brand}, modeli {self.model}, rangi "
    
# class Noutbuk(Kompyuter):
#     def __init__(self, brand, model, rangi):
#         super().__init__(brand, model, rangi)

#     def __str__(self):
#         return super().__str__()
    
# noutbuk1=Noutbuk("Acer","wbcj","oq")
# print(noutbuk1)
# class Planshet(Kompyuter):
#     def __init__(self, brand, model, rangi,ram):
#         super().__init__(brand, model, rangi)
#         self.ram=ram

#     def __str__(self):
#         return f"{super().__str__()} ram {self.ram}"
# planshet1=Planshet("Iphone",8,"oq",16)
# print(planshet1)
# 2."Xodim" klassini yaratib, undan "Menejer" va "Dasturchi" klasslarini hosil qilish.
class Xodim:
    def __init__(self,name,surname,kasbi):
        self.name=name
        self.surname=surname
        self.kasbi=kasbi
    
    def __str__(self):
        return f"Ism: {self.name}, familya {self.surname}, kasbi: {self.kasbi}"
    
class Menejer(Xodim):
    def __init__(self, name, surname, kasbi,oylik):
        super().__init__(name, surname, kasbi)
        self.oylik=oylik

    def __str__(self):
        return f"{super().__str__()} oyligi: {self.oylik}"
    
xodim1=(Menejer("Dilshod","Turgunboyev","Menejer",500))
print(xodim1)
class Dasturchi(Xodim):
    def __init__(self, name, surname, kasbi,oylik):
        super().__init__(name, surname, kasbi)
        self.oylik=oylik

    def __str__(self):
        return f"{super().__str__()} oyligi: {self.oylik}"
    
xodim2=(Dasturchi("Dilshod","Turgunboyev","Menejer",500))
print(xodim2)
# 3."Transport" klassini yaratib, undan "Avtobus" va "Samolyot" klasslarini meros olish.
class Transport:
    def __init__(self,seats,price):
        self.seats=seats
        self.price=price
    def __str__(self):
        return f"Joylar soni {self.seats}, narxi {self.price}"
class Avtobus(Transport):
    def __init__(self, seats, price):
        super().__init__(seats, price)
    def __str__(self):
        return super().__str__()
avtobus1=Avtobus(50,1700)
print(avtobus1)
class Somolyot(Transport):
    def __init__(self, seats, price):
        super().__init__(seats, price)
    def __str__(self):
        return super().__str__()
somolyot1=Somolyot(200,500)
print(somolyot1)
# 4.Vorislikda super() funksiyasidan foydalanish.
class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def __str__(self):
        return f"Brandi {self.brand}, modeli {self.model}"
class Sport_car(Car):
    def __init__(self, brand, model):
        super().__init__(brand, model)
    def __str__(self):
        return super().__str__()
car1=Sport_car("Bugatti","Chiron")
print(car1)
# 5.Voris klassga yangi metod qo‘shib, uni sinash.
class Sedan(Car):
    def __init__(self, brand, model,color):
        super().__init__(brand, model)
        self.color=color
    def __str__(self):
        return f"{super().__str__()}, rangi {self.color}"
car2=Sedan("Audi","A8","white")
print(car2)