#Krijo nje funksion i cili mer notat e nje provimi
#Dhe funksioni te printon ne fund noten mesatare

grades = [7, 8, 10, 4, 6, 5, 10, 9, 9, 10, 5]

nota_max = grades[0]
nota_min = grades[0]
for grade in grades:
    if nota_max < grade:
        nota_max = grade
    if nota_min < grade:
        nota_min = grade
print(f"Nota maksimale = {nota_max}")
print(f"Nota minimale = {nota_min}")












"""
def average(grades):
    total = 0
    nota_max = grades[0] #
    nota_min = grades[0]
    for grade in grades:
        total += grade
        if nota_max < grade:
            nota_max = grade
        if nota_min > grade:
            nota_min = grade
    avg = total /len(grades)
    print(f"Nota mesatare: {avg}")
    print(f"Nota max = {nota_max}")
    print(f"Nota me e vogel = {nota_min}")

#therrasim funksionin
average(grades)"""