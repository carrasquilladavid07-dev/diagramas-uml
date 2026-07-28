class Ficha:
    def __init__(self, idFicha, codigo, numero,
                fechaInicio, fechaFin,
                estado, programa):

        self.idFicha = idFicha
        self.codigo = codigo
        self.numero = numero
        self.fechaInicio = fechaInicio
        self.fechaFin = fechaFin
        self.estado = estado

        self.programa = programa

    def getIdFicha(self):
        return self.idFicha

    def getCodigo(self):
        return self.codigo

    def getNumero(self):
        return self.numero