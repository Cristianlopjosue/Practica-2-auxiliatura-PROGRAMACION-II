public class ejercicio2 {
    public static void main(String[] args) {
        Ropero ropero = new Ropero("Madera", 5);
        ropero.añadirPrenda(new Ropa("Camisa", "Algodón"));
        ropero.añadirPrenda(new Ropa("Pantalón", "Jeans"));
        ropero.añadirPrenda(new Ropa("Camiseta", "Poliéster"));
        ropero.añadirPrenda(new Ropa("Chaqueta", "Lana"));
        System.out.println("=== TODAS LAS PRENDAS ===");
        ropero.mostrarTodas();
        System.out.println("\n=== BUSCAR POR ALGODÓN O CAMISA ===");
        ropero.mostrarPrenda("Algodón", "Camisa");
        System.out.println("\n=== ELIMINAR JEANS ===");
        ropero.eliminarPrenda("", "Pantalón");
        System.out.println("\n=== DESPUÉS DE ELIMINAR ===");
        ropero.mostrarTodas();
    }
}

class Ropero {
    private String material;
    private Ropa[] ropa;
    private int cantidad;
    public Ropero(String material, int capacidadInicial) {
        this.material = material;
        this.ropa = new Ropa[capacidadInicial];
        this.cantidad = 0;
    }
    public void añadirPrenda(Ropa prenda) {
        if (cantidad == ropa.length) {
            aumentarCapacidad(10);
        }
        ropa[cantidad++] = prenda;
    }
    private void aumentarCapacidad(int incremento) {
        Ropa[] nueva = new Ropa[ropa.length + incremento];
        for (int i = 0; i < cantidad; i++) {
            nueva[i] = ropa[i];
        }
        ropa = nueva;
    }
    public void eliminarPrenda(String material, String tipo) {
        for (int i = 0; i < cantidad; i++) {
            if (ropa[i] != null && (ropa[i].getMaterial().equals(material) || ropa[i].getTipo().equals(tipo))) {
                for (int j = i; j < cantidad - 1; j++) {
                    ropa[j] = ropa[j + 1];
                }
                ropa[cantidad - 1] = null;
                cantidad--;
                break;
            }
        }
    }
    public void mostrarPrenda(String material, String tipo) {
        boolean encontrado = false;
        for (int i = 0; i < cantidad; i++) {
            if (ropa[i] != null && (ropa[i].getMaterial().equals(material) || ropa[i].getTipo().equals(tipo))) {
                System.out.println("Ropa encontrada [Tipo: " + ropa[i].getTipo() + ", Material: " + ropa[i].getMaterial() + "]");
                encontrado = true;
            }
        }
        if (!encontrado) System.out.println("No se encontró ninguna prenda");
    }
    public void mostrarTodas() {
        if (cantidad == 0) {
            System.out.println("El ropero está vacío");
            return;
        }
        for (int i = 0; i < cantidad; i++) {
            System.out.println("Tipo: " + ropa[i].getTipo() + ", Material: " + ropa[i].getMaterial());
        }
    }
}

class Ropa {
    private String tipo;
    private String material;
    public Ropa(String tipo, String material) {
        this.tipo = tipo;
        this.material = material;
    }
    public String getTipo() { return tipo; }
    public String getMaterial() { return material; }
}
