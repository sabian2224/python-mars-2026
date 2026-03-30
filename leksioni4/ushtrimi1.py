#Krijo nje program ne python, i cili kerkon nga perdoruesi 
#3 emra makinash . dhe ne fund programi te printon listen e makinave

#1.Marim makinat nga perdoruesi
"""
makinat = []
print("Vendos makinat: ")
for makina in range(3):
    makina = input(".._")
    makinat.append(makina)

 # [Audi, BMW, Benz]  
print(makinat)
"""

makinat = [] #List (Collection)
shtoMakine = True #Boolean data (True/False)

while shtoMakine == True:
    makina = input(".._")
    makinat.append(makina)

    pergjigja = input("Deshiron te shtosh nje makine tjeter? (po/jo)")
    if pergjigja == "jo":
        shtoMakine = False

print(makinat)
