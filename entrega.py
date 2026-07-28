class Entrega:

    def __init__(self,
                idEntrega,
                fechaEntrega,
                archivo,
                observaciones,
                estado):

        self.idEntrega = idEntrega
        self.fechaEntrega = fechaEntrega
        self.archivo = archivo
        self.observaciones = observaciones
        self.estado = estado

        self.calificacion = None

    def asignarCalificacion(self, calificacion):
        self.calificacion = calificacion

    def getIdEntrega(self):
        return self.idEntrega

    def getFechaEntrega(self):
        return self.fechaEntrega

    def getArchivo(self):
        return self.archivo

    def getObservaciones(self):
        return self.observaciones

    def getEstado(self):
        return self.estado