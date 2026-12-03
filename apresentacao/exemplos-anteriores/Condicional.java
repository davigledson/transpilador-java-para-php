// Slide "Estrutura de controle — condicional: if / else if / else".
// Os três fragmentos foram combinados em um programa executável.
public class Condicional {
    public static void main(String[] args) {
        int idade = 16;
        if (idade >= 18) {
            System.out.println("Maior de idade");
        } else {
            System.out.println("Menor de idade");
        }

        int nota = 75;
        if (nota >= 90) {
            System.out.println("Conceito A");
        } else if (nota >= 70) {
            System.out.println("Conceito B");
        } else if (nota >= 50) {
            System.out.println("Conceito C");
        } else {
            System.out.println("Conceito D");
        }
    }
}
