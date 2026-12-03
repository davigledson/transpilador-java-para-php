// Slide "Estrutura de repetição: for / for each".
// Os dois fragmentos foram reunidos em um programa executável.
// Adaptação: o literal {10, 50, 233} não é aceito; o array foi preenchido
// índice por índice.
public class Lacos {
    public static void main(String[] args) {
        for (int i = 0; i < 10; i++) {
            System.out.println(i);
        }

        int[] numeros = new int[3];
        numeros[0] = 10;
        numeros[1] = 50;
        numeros[2] = 233;
        for (int numero : numeros) {
            System.out.println(numero);
        }
    }
}
