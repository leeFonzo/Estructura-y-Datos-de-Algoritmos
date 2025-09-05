from ejercicio1b_pila_encadenada import pila


def subirescalera(n):
    
    p.insertar((n,[]))
    cantidad=[]
    
    while p.vacia() is False:
        
        resultado=p.suprimir()
        n,camino=resultado
        if n==0:
            cantidad.append(camino)
        else:
            if n>=2:
                p.insertar((n-2,camino+[2]))
            if n>=1:
                p.insertar((n-1,camino+[1]))

    print(cantidad)
            

if __name__=='__main__':
    p=pila()

    n=int(input('Ingrese cantidad de escaleras: '))
    subirescalera(n)


    