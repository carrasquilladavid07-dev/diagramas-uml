class Reporte:

    def __init__(self,
                idReporte,
                tipo,
                fechaGeneracion,
                descripcion):

        self.idReporte = idReporte
        self.tipo = tipo
        self.fechaGeneracion = fechaGeneracion
        self.descripcion = descripcion

    def generarReporte(self):
        return "Reporte generado correctamente."

    def getIdReporte(self):
        return self.idReporte

    def getTipo(self):
        return self.tipo

    def getFechaGeneracion(self):
        return self.fechaGeneracion

    def getDescripcion(self):
        return self.descripcion