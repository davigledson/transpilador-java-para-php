// Slide "Tipos de Dados: Primitivos e Compostos".
// O slide mostra um trecho; aqui ele foi envolvido em uma classe executável
// e ganhou um println para a saída ser observável.
// Adaptação: o subconjunto aceita new int[n], mas não o literal {1, 2, 3};
// por isso o array é criado e preenchido índice por índice.
public class Primitivos {
    public static void main(String[] args) {
        int idade = 25;          // primitivo: valor direto
        String nome = "Java";    // composto: referência
        int[] numeros = new int[3];
        numeros[0] = 1;
        numeros[1] = 2;
        numeros[2] = 3;

        System.out.println(nome + " " + idade + " " + numeros[0]);
    }
}
