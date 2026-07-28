class Actividad:

    def __init__(self,
                idActividad,
                titulo,
                descripcion,
                fechaCreacion,
                fechaLimite,
                tipo,
                puntajeMaximo,
                estado):

        self.idActividad = idActividad
        self.titulo = titulo
        self.descripcion = descripcion
        self.fechaCreacion = fechaCreacion
        self.fechaLimite = fechaLimite
        self.tipo = tipo
        self.puntajeMaximo = puntajeMaximo
        self.estado = estado

        self.asignaciones = []

    def agregarAsignacion(self, asignacion):
        self.asignaciones.append(asignacion)

    def getIdActividad(self):
        return self.idActividad

    def getTitulo(self):
        return self.titulo

    def getDescripcion(self):
        return self.descripcion

    def getFechaLimite(self):
        return self.fechaLimite

    def getTipo(self):
        return self.tipo

    def getPuntajeMaximo(self):
        return self.puntajeMaximo

    def getEstado(self):
        return self.estado