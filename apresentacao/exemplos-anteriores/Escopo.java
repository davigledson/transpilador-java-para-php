// Slide "Exemplo: Escopos na Prática".
// O slide mostra a classe sem main; aqui foi adicionado um main para executar.
public class Escopo {
    static int global = 10; // escopo de classe

    void metodo() {
        int local = 5; // escopo de método
        {
            int bloco = 3; // escopo de bloco
            System.out.println(local + global + bloco); // 18
        }
        // bloco não acessível aqui
        System.out.println(local + global); // 15
    }

    public static void main(String[] args) {
        new Escopo().metodo();
    }
}
