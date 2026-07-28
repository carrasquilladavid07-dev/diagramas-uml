from persona import Persona


class Aprendiz(Persona):

    def __init__(self,
                idPersona,
                nombre,
                documento,
                correo,
                telefono,
                fechaRegistro,
                idAprendiz,
                ficha,
                programaFormacion,
                estado):

        super().__init__(
            idPersona,
            nombre,
            documento,
            correo,
            telefono,
            fechaRegistro
        )

        self.idAprendiz = idAprendiz
        self.ficha = ficha
        self.programaFormacion = programaFormacion
        self.estado = estado

    def getIdAprendiz(self):
        return self.idAprendiz

    def getFicha(self):
        return self.ficha

    def getProgramaFormacion(self):
        return self.programaFormacion

    def getEstado(self):
        return self.estado