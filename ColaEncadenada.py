from Celda import celda
class cola:
    __cant:int
    __pr:celda
    __ul:celda
    def __init__(self,xpr=None,xul=None,xcant=0):
        self.__pr=xpr
        self.__ul=xul
        self.__cant=xcant
    def vacia(self):
        return self.__cant==0
    def insertar(self,x):
        ps1=celda()
        ps1.cargar(x)
        ps1.cargarSiguiente(None)
        if (self.__ul==None):
            self.__pr=ps1
        else:
            self.__ul.cargarSiguiente(ps1)
        self.__ul=ps1
        self.__cant+=1
        return self.__ul.obtenerItem()
    def suprimir(self):
        if self.vacia():
            print("pila vacia")
            return False
        else:
            aux=self.__pr
            x=self.__pr.obtenerItem()
            self.__pr=self.__pr.obtenerSiguiente()
            self.__cant-=1
            if self.__pr==None:
                self.__ul=None
            del aux
            return x
    def recuperarPr(self):
        return self.__pr
    def recorrer(self,aux):
        if aux!=None:
            print(aux.obtenerItem())
            self.recorrer(aux.obtenerSiguiente())
"""if __name__=="__main__":
    c=cola()
    c.insertar(12)
    c.insertar(13)
    c.insertar(14)
    c.insertar(15)
    c.insertar(16)
    c.recorrer(c.recuperarPr())
    c.suprimir()
    c.suprimir()
    c.recorrer(c.recuperarPr())
"""