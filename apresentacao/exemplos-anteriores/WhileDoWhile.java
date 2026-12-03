// Slide "Estrutura de repetição: while / do while".
// O slide mostra os dois trechos separados; aqui eles foram completados
// com um contador e um println para produzir saída.
public class WhileDoWhile {
    public static void main(String[] args) {
        int i = 0;
        while (i < 10) {
            i++;
        }
        System.out.println(i);

        int j = 0;
        do {
            j++;
        } while (j < 3);
        System.out.println(j);
    }
}
