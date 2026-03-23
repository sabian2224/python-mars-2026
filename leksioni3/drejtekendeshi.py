#Krijo nje program ne python qe 
#mer si input gjeresine dhe lartesine 
#e nje drejtkendeshi
#Porgrami duhet te printoje siperfaqen dhe permietrin
#e drejtkendeshit.

gjeresia = int(input("Vendos gjeresine: "))
lartesia = int(input("Vendos lartesine: "))

siperfaqja = gjeresia * lartesia
perimetri = (2*gjeresia) * (2*lartesia)

print(f"Siperfaqja = {siperfaqja}")
#Formatted String
print(f"Perimetri = {perimetri}")
