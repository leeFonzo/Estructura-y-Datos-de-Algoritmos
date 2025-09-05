from clase_pila import pilaS
def binario(xpila,N):
    aux=None
    try:
        aux=int(input("ingrese el numero que desea convertir en binario:\n"))
        while aux>=2:
            aux1=aux % 2
            aux=aux//2
            xpila.insertar(int(aux1))
        xpila.insertar(int(aux))
        aux=""
        for i in range(N-(xpila.get_tope()+1)):
            aux+="0"
        print(aux)
        while not xpila.Vacia():
            aux+=str(int(xpila.suprimir()))
        print(aux)
        return aux
    except ValueError:
        print("ingrese un valor entero\n")
if __name__=="__main__":
    N=8
    xpila=pilaS(N)
    print(binario(xpila,N))