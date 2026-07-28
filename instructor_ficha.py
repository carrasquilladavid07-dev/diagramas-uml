class InstructorFicha:

    def __init__(self, idInstructorFicha, instructor, ficha, rol):
        self.idInstructorFicha = idInstructorFicha
        self.instructor = instructor
        self.ficha = ficha
        self.rol = rol

    def getIdInstructorFicha(self):
        return self.idInstructorFicha

    def getInstructor(self):
        return self.instructor

    def getFicha(self):
        return self.ficha

    def getRol(self):
        return self.rol