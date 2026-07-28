class AsignacionActividad:

    def __init__(self,
                idAsignacion,
                actividad,
                aprendiz,
                fechaAsignacion,
                fechaLimiteEntrega,
                estado):

        self.idAsignacion = idAsignacion
        self.actividad = actividad
        self.aprendiz = aprendiz
        self.fechaAsignacion = fechaAsignacion
        self.fechaLimiteEntrega = fechaLimiteEntrega
        self.estado = estado

        self.entrega = None

    def asignarEntrega(self, entrega):
        self.entrega = entrega

    def getIdAsignacion(self):
        return self.idAsignacion

    def getActividad(self):
        return self.actividad

    def getAprendiz(self):
        return self.aprendiz

    def getFechaAsignacion(self):
        return self.fechaAsignacion

    def getFechaLimiteEntrega(self):
        return self.fechaLimiteEntrega

    def getEstado(self):
        return self.estado