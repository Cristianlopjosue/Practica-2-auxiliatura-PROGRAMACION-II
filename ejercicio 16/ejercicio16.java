class NumeroInvalidoException extends Exception {
    public NumeroInvalidoException(String mensaje) {
        super(mensaje);
    }
}

class Calculadora {
    public static int sumar(int a, int b) {
        return a + b;
    }
    public static int restar(int a, int b) {
        return a - b;
    }
    public static int multiplicar(int a, int b) {
        return a * b;
    }
    public static int dividir(int a, int b) throws ArithmeticException {
        if (b == 0) {
            throw new ArithmeticException("División por cero no permitida");
        }
        return a / b;
    }
    public static int convertirAEntero(String texto) throws NumeroInvalidoException {
        try {
            return Integer.parseInt(texto);
        } catch (NumberFormatException e) {
            throw new NumeroInvalidoException("'" + texto + "' no es un número entero válido");
        }
    }
}

public class ejercicio16{
    public static void main(String[] args) {
        System.out.println("OPERACIONES BÁSICAS");
        System.out.println("5 + 3 = " + Calculadora.sumar(5, 3));
        System.out.println("10 - 4 = " + Calculadora.restar(10, 4));
        System.out.println("6 * 7 = " + Calculadora.multiplicar(6, 7));
        System.out.println("\nDIVISIÓN CORRECTA");
        try {
            System.out.println("15 / 3 = " + Calculadora.dividir(15, 3));
        } catch (ArithmeticException e) {
            System.out.println("Error: " + e.getMessage());
        }
        System.out.println("\nDIVISIÓN POR CERO");
        try {
            Calculadora.dividir(10, 0);
        } catch (ArithmeticException e) {
            System.out.println("Error capturado: " + e.getMessage());
        }
        System.out.println("\nCONVERSIÓN VÁLIDA");
        try {
            int numero = Calculadora.convertirAEntero("456");
            System.out.println("Convertido correctamente: " + numero);
        } catch (NumeroInvalidoException e) {
            System.out.println("Error: " + e.getMessage());
        }
        System.out.println("\nCONVERSIÓN INVÁLID");
        try {
            Calculadora.convertirAEntero("abc123");
        } catch (NumeroInvalidoException e) {
            System.out.println("Error capturado: " + e.getMessage());
        }
        System.out.println("\nUSO COMBINADO (conversión + operación)");
        try {
            int a = Calculadora.convertirAEntero("20");
            int b = Calculadora.convertirAEntero("5");
            System.out.println("20 + 5 = " + Calculadora.sumar(a, b));
            System.out.println("20 / 5 = " + Calculadora.dividir(a, b));
        } catch (Exception e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}