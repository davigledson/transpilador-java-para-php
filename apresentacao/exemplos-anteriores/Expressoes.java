// Slide "Expressões: precedência, associatividade e sobrecarga".
// O trecho foi envolvido em main e os resultados impressos.
public class Expressoes {
    public static void main(String[] args) {
        int r = 2 + 3 * 4; // 14
        int s = (2 + 3) * 4; // 20
        String t = "Idade: " + 25; // "Idade: 25"

        System.out.println(r);
        System.out.println(s);
        System.out.println(t);
    }
}
