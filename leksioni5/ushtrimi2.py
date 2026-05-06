#Ushtrimi 2: Krijo nje program ne python qe stimulon karten bankare
#Programi 2 funksione kryesore:
#depozito(banka, shuma)
#terhiq(banka, shuma)

banka = 1000

def depozito(banka, shuma):
    banka = banka + shuma
    return banka

banka = depozito(banka, 500)
print(f"Banka = ${banka}")
