// Slide "Desvio de fluxo: break / continue / return".
// O método dividir e os laços foram reunidos em uma classe executável.
public class DesvioFluxo {
    public static void main(String[] args) {
        for (int i = 1; i <= 10; i++) {
            if (i == 5) {
                break; // encerra o laço ao chegar em 5
            }
            System.out.println(i);
        }

        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) {
                continue; // pula os números pares
            }
            System.out.println("Impar: " + i);
        }

        System.out.println(dividir(10, 2));
        System.out.println(dividir(10, 0));
    }

    static int dividir(int a, int b) {
        if (b == 0) {
            System.out.println("Divisão por zero não permitida.");
            return 0; // encerra o método e retorna 0
        }
        return a / b; // retorna o resultado da divisão
    }
}
