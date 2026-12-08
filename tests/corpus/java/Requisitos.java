import java.util.Scanner;

public class Requisitos {
    static int soma(int a, int b) {
        return a + b;
    }

    static boolean aprovado(int nota) {
        return nota >= 60 && nota <= 100;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();

        int s = soma(a, b);
        System.out.println("soma=" + s);
        System.out.println("sub=" + (a - b));
        System.out.println("mult=" + (a * b));
        System.out.println("div=" + (a / b));
        System.out.println("resto=" + (a % b));

        boolean ambos = a > 0 && b > 0;
        boolean algum = a > 100 || b > 100;
        boolean nenhum = !ambos;

        if (aprovado(s) && !algum) {
            System.out.println("cond=ok");
        } else {
            System.out.println("cond=nao");
        }

        for (int i = 0; i < 2; i++) {
            System.out.println("for=" + i);
        }

        int n = 0;
        while (n < 2) {
            n++;
        }
        System.out.println("while=" + n);
        System.out.println("nenhum=" + nenhum);
    }
}
