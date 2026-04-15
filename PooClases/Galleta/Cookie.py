class Cookie:
    Redonda:bool
    Crocancia:bool
    Sabor:str
    Peso:float
    Precio:float

    def CrearGalleta(self,redonda,crocancia,sabor,peso,precio):
        self.Redonda=redonda
        self.Crocancia=crocancia
        self.Sabor=sabor
        self.Peso=peso
        self.Precio=precio

    def ComerGalleta(self,nombre,comida):
        print(f"¿La Galleta de nombre {nombre}  y de sabor {self.Sabor} ha sido comida? {comida}")

    def GalletaPar(self,cantidadmigas:int):
        contador:int=0
        migasactuales:int=cantidadmigas%2
        if(migasactuales==0):
            print("Sup es par")
        else:
            print("Sup es impar")
