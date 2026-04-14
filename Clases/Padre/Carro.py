class Carro:
    """ Creación de Clase especial para crear un carro"""
    marca:str
    motor:str
    color:str
    aero:bool
    cilindrada:float
    
    
    def CrearCarro(self,marca,motor,color,aero,cilindrada):
        """ Método para poder iniciar un objeto con datos """
        self.marca=marca
        self.motor=motor
        self.color=color
        self.aero=aero
        self.cilindrada=cilindrada