class nodo:
    __item=object
    __siguiente=object

    def __init__(self,item):
        self.__item=item
        self.__siguiente=None

    def getsiguiente(self):
        return self.__siguiente
    
    def getitem(self):
        return self.__item
    
    def setsiguiente(self,siguiente):
        self.__siguiente=siguiente

    def setdato(self,item):
        self.__item=item
    