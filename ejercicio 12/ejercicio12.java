import java.util.ArrayList;
import java.util.List;

class Doctor {
    private String nombre;
    private String especialidad;
    public Doctor(String nombre, String especialidad) {
        this.nombre = nombre;
        this.especialidad = especialidad;
    }
    public String getNombre() { return nombre; }
    public String getEspecialidad() { return especialidad; }
    @Override 
    public String toString() { return nombre + " (" + especialidad + ")"; }
}

class Hospital {
    private String nombre;
    private List<Doctor> doctores = new ArrayList<>();
    public Hospital(String nombre) { this.nombre = nombre; }
    public void asignarDoctor(Doctor doctor) {
        if (!doctores.contains(doctor)) doctores.add(doctor);
    }
    public void mostrarDoctores() {
        System.out.println("Doctores en " + nombre + ":");
        if (doctores.isEmpty()) System.out.println("  Ninguno");
        else for (Doctor d : doctores) System.out.println("  - " + d);
        System.out.println();
    }
}

public class ejercicio12{
    public static void main(String[] args) {
        Doctor d1 = new Doctor("Juan Pérez", "Cardiología");
        Doctor d2 = new Doctor("Ana Gómez", "Pediatría");
        Doctor d3 = new Doctor("Luis Torres", "Traumatología");
        Hospital h1 = new Hospital("Hospital Central");
        Hospital h2 = new Hospital("Clínica del Sur");
        h1.asignarDoctor(d1);
        h1.asignarDoctor(d2);
        h1.asignarDoctor(d3);
        h2.asignarDoctor(d2);
        h2.asignarDoctor(d3);
        h1.mostrarDoctores();
        h2.mostrarDoctores();
    }
}