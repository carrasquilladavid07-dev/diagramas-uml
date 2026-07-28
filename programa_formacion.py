class ProgramaFormacion:
    def __init__(self, idPrograma, nombre, descripcion):
        self.idPrograma = idPrograma
        self.nombre = nombre
        self.descripcion = descripcion

        
        self.fichas = []

    def agregarFicha(self, ficha):
        self.fichas.append(ficha)

    def getIdPrograma(self):
        return self.idPrograma

    def getNombre(self):
        return self.nombre

    def getDescripcion(self):
        return self.descripcion