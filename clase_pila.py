import numpy as np
#dato objeto de la pila es el arreglo y el tope
class pilaS:
    __tope:int
    __cant:int
    __items:np.ndarray
    def __init__(self,xcant):
        self.__cant=xcant
        self.__tope=-1
        self.__items= np.empty(self.__cant)
    def Vacia(self):
        return self.__tope==-1
    def insertar(self, item):
        if not self.llena():
            self.__tope+=1
            self.__items[self.__tope]=item
    def suprimir(self):
        if not self.__tope==-1:
            xaux=self.__items[self.__tope]
            self.__items[self.__tope]=None
            self.__tope-=1
            return xaux
    def llena(self):
        return self.__cant-1==self.__tope
    def recorrer(self):
        aux=self.__tope
        while aux!=-1:
            print(int(self.__items[aux]), end="  ")
            aux-=1
    def get_dato(self):
        return self.__items[self.__tope]