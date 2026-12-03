// Slide "Estrutura de controle — seleção: switch".
// O switch tradicional e o switch expression foram reunidos no mesmo main.
public class SwitchDia {
    public static void main(String[] args) {
        int dia = 3;

        switch (dia) {
            case 1: System.out.println("Domingo"); break;
            case 3: System.out.println("Terça"); break;
            default: System.out.println("Outro dia");
        }

        String nomeDia = switch (dia) {
            case 1 -> "Domingo";
            case 3 -> "Terça";
            default -> "Outro dia";
        };
        System.out.println(nomeDia);
    }
}
