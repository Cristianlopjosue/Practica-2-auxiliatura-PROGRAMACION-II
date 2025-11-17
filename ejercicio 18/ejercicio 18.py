class ProductoNoEncontradoException(Exception): pass
class StockInsuficienteException(Exception): pass
class CodigoDuplicadoException(Exception): pass
class ValorInvalidoException(Exception): pass

class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def __str__(self):
        return f"{self.nombre} (Código: {self.codigo}) Precio: {self.precio} Stock: {self.stock}"

class Inventario:
    def __init__(self):
        self.productos = []
    def agregarProducto(self, producto):
        if producto.precio < 0 or producto.stock < 0:
            raise ValorInvalidoException("Precio o stock no pueden ser negativos")
        for p in self.productos:
            if p.codigo == producto.codigo:
                raise CodigoDuplicadoException(f"El código {producto.codigo}ya existe")
        self.productos.append(producto)
    def buscarProducto(self, codigo):
        for p in self.productos:
            if p.codigo == codigo:
                return p
        raise ProductoNoEncontradoException(f"Producto con código {codigo} no encontrado")
    def venderProducto(self, codigo, cantidad):
        p = self.buscarProducto(codigo)
        if p.stock < cantidad:
            raise StockInsuficienteException(f"Stock insuficiente para {p.nombre}Disponible: {p.stock}, solicitado: {cantidad}")
        p.stock -= cantidad
    def mostrarTodos(self):
        if not self.productos:
            print("Inventario vacío")
        else:
            for p in self.productos:
                print(p)