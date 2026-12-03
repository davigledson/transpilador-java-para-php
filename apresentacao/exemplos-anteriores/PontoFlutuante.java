// Slide "Ponto Flutuante, Arrays e Coleções: Detalhes de Implementação".
// O trecho original usa BigDecimal; como está fora do escopo, ele foi
// removido. O restante (double, int[] e ArrayList) foi mantido.
import java.util.ArrayList;

public class PontoFlutuante {
    public static void main(String[] args) {
        double pi = 3.14159;
        int[] fixo = new int[5];
        ArrayList<String> dinamico = new ArrayList<>();
        dinamico.add("Java");

        System.out.println(pi);
        System.out.println(fixo.length);
        System.out.println(dinamico.get(0));
    }
}
