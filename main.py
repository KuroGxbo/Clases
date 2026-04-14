from Clases.Padre.Carro import Carro
from PooClases.Galleta.Cookie import Cookie

carro=Carro()

carro.CrearCarro("Volkswagen","Inline Six","Blanco",False,3.5)

print(f"Mi Carro:{carro.marca}")

amor=Cookie()

amor.CrearGalleta(False,True,"Naranja",0.2,1)

print(f"Mi galleta es:{amor.Sabor}")

amor.ComerGalleta("Amor Naranja",True)