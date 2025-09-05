from nodo import nodo

class pila:
    __tope=nodo
    __cant=int

    def __init__(self):
        self.__tope=None
        self.__cant=0
    
    def vacia(self):
        return self.__cant==0
    
    def insertar(self,item):
        nuevonodo=nodo(item)
        nuevonodo.setsiguiente(self.__tope)
        self.__tope=nuevonodo
        self.__cant+=1

    def suprimir(self):
        if self.vacia() is False:
            elemento=self.__tope.getitem()
            self.__tope=self.__tope.getsiguiente()
            self.__cant-=1
            
        else:
            print('Pila Vacia')
        return elemento
    
    def mostrar(self):
        aux=self.__tope
        while aux is not None:
            print(aux.getitem())
            aux=aux.getsiguiente()

if __name__=='__main__':
    p=pila()
    p.insertar(4)
    p.insertar(7)
    p.insertar(3)
    p.mostrar()
    print('Se elimino el elemento: ',p.suprimir())
    p.mostrar()
    print('Se elimino el elemento: ',p.suprimir())
    p.mostrar()
    print('Se elimino el elemento: ',p.suprimir())
    p.mostrar()
