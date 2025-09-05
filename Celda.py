class celda:
    __items:object
    __siguiente:object
    def obtenerItem(self):
        return self.__items
    def cargar(self,x):
        self.__items=x
    def cargarSiguiente(self,sig):
        self.__siguiente=sig
    def obtenerSiguiente(self):
        return self.__siguiente
    