// Slide "Exemplo de Tipos Compostos em Java".
// Adaptação: o literal {1, 2, 3} não é aceito pelo subconjunto; o array foi
// criado com new int[3] e preenchido índice por índice.
import java.util.ArrayList;

public class ExemploTipos {
    public static void main(String[] args) {
        String nome = "Java";
        int[] vetor = new int[3];
        vetor[0] = 1;
        vetor[1] = 2;
        vetor[2] = 3;
        ArrayList<String> lista = new ArrayList<>();
        lista.add("Item");

        System.out.println(nome + " " + vetor[0] + " " + lista.get(0));
        // Saída: Java 1 Item
    }
}
