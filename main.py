from Clases.Padre.Carro import Carro
from PooClases.Galleta.Cookie import Cookie
from PooClases.Pastel.Pastel import Pastel

carro=Carro()

carro.CrearCarro("Volkswagen","Inline Six","Blanco",False,3.5)

print(f"Mi Carro:{carro.marca}")

amor=Cookie()
oreo=Cookie()
festival=Cookie()

amor.CrearGalleta(False,True,"Naranja",0.2,1)

print(f"Mi galleta es:{amor.Sabor}")

amor.ComerGalleta("Amor Naranja",True)

amor.GalletaPar(91)

print(amor)
print(oreo)
print(festival)

coco=Cookie()
coco.Crocancia=True
coco.Peso=0.2
coco.Precio=1.50
coco.Redonda=False
coco.Sabor="A coco"

coco.ComerGalleta("Coco Especial",False)

pastel=Pastel()
pastel.CrearPastel("Naranja","Naranja","Plana")

print(f"pastel={pastel.sabor}")