
# Tarea: Lista Circular


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaCircular:
    def __init__(self):
        # Por default la dejo vacía
        self.cabeza = None
        self.cola = None  # Nota: uso cola para agregar más fácil al final

    #  inicializa la lista vacía
    def crear(self):
        self.cabeza = None
        self.cola = None

    # agregar
    def agregar(self, valor):
        nuevo = Nodo(valor)

        # Caso: lista vacía
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
            nuevo.siguiente = nuevo
            return

        # Caso: lista con elementos (agregar al final)
        nuevo.siguiente = self.cabeza
        self.cola.siguiente = nuevo
        self.cola = nuevo


    def recorrer(self):
        if self.cabeza is None:
            print("recorrer -> (lista vacía)")
            return []

        elementos = []
        actual = self.cabeza

        while True:
            elementos.append(actual.dato)
            actual = actual.siguiente
            if actual == self.cabeza:
                break

        print("recorrer ->", ", ".join(str(x) for x in elementos))
        return elementos

    # buscar(valor)
    def buscar(self, valor):
        if self.cabeza is None:
            return False

        actual = self.cabeza
        while True:
            if actual.dato == valor:
                return True
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        return False

    # eliminar maneja casos borde
    def eliminar(self, valor):
        # Caso: lista vacía
        if self.cabeza is None:
            print(f"eliminar({valor}) -> lista vacía, no se puede eliminar")
            return False

        actual = self.cabeza
        anterior = self.cola

        while True:
            if actual.dato == valor:
                # Caso: solo hay un nodo
                if self.cabeza == self.cola and actual == self.cabeza:
                    self.cabeza = None
                    self.cola = None
                    print(f"eliminar({valor}) -> era el único nodo, lista queda vacía")
                    return True

                # Caso: eliminar cabeza
                if actual == self.cabeza:
                    self.cabeza = self.cabeza.siguiente
                    self.cola.siguiente = self.cabeza  # mantener circularidad
                    print(f"eliminar({valor}) -> se eliminó la cabeza")
                    return True

                # Caso: eliminar cola (último)
                if actual == self.cola:
                    anterior.siguiente = self.cabeza
                    self.cola = anterior
                    print(f"eliminar({valor}) -> se eliminó la cola (último)")
                    return True

                # Caso: eliminar intermedio
                anterior.siguiente = actual.siguiente
                print(f"eliminar({valor}) -> se eliminó un nodo intermedio")
                return True

            # avanzar
            anterior = actual
            actual = actual.siguiente


            if actual == self.cabeza:
                break

        print(f"eliminar({valor}) -> valor no existe en la lista")
        return False


def main():
    lista = ListaCircular()

    print("Paso 1: crear lista")
    lista.crear()
    lista.recorrer()

    print("\nPaso 2: agregar 10, 20, 30")
    lista.agregar(10)
    lista.agregar(20)
    lista.agregar(30)

    print("\nPaso 3: recorrer (debe dar una vuelta)")
    lista.recorrer()

    print("\nPaso 4: buscar(20)")
    encontrado = lista.buscar(20)
    print("buscar(20) ->", "encontrado" if encontrado else "no encontrado")

    print("\nPaso 5: eliminar(10) (elimina primero/cabeza)")
    lista.eliminar(10)
    lista.recorrer()

    print("\nPaso 6: recorrer de nuevo (ya quedó 20, 30)")
    lista.recorrer()


    print("\nExtra: eliminar(30) (último)")
    lista.eliminar(30)
    lista.recorrer()

    print("\nExtra: eliminar(20) (queda vacía)")
    lista.eliminar(20)
    lista.recorrer()


if __name__ == "__main__":
    main()
