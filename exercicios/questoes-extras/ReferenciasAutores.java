import java.util.regex.Pattern;

/**
 * Ponto extra: reconhece listas de referências de autores com regex.
 *
 * Formato:
 *   SOBRENOME [SUFIXO], INICIAL (INICIAL | INFIXO)*
 *   ou uma lista de autores separados por espaço
 *   ou um autor seguido de "et al."
 *
 * O ponto após o infixo é opcional porque o enunciado mostra
 * "J. da S. e." (sem ponto depois de "da") e "J. da. S. e.".
 */
public class ReferenciasAutores {

    private static final String SOBRENOME = "[A-Z]{2,}";
    private static final String SUFIXO = "(?:JÚNIOR|JUNIOR|FILHO|NETO|NETA)";
    private static final String INICIAL = "[A-Z]\\.";
    private static final String INFIXO = "(?i:\\b(?:de|da|do|das|dos|e)\\b)\\.?";
    private static final String SEQUENCIA = INICIAL + "(?:\\s+(?:" + INICIAL + "|" + INFIXO + "))*";
    private static final String AUTOR = SOBRENOME + "(?:\\s+" + SUFIXO + ")*,\\s*" + SEQUENCIA;
    private static final String LISTA =
            "(?:" + AUTOR + "\\s+et al\\.|" + AUTOR + "(?:\\s+" + AUTOR + ")*)";

    private static final Pattern PADRAO = Pattern.compile("^" + LISTA + "$");

    private static void testar(String referencia, boolean esperado) {
        boolean aceita = PADRAO.matcher(referencia).matches();
        String resultado = aceita ? "ACEITA " : "REJEITA";
        String conferencia = aceita == esperado ? "OK" : "ERRO";
        System.out.printf("%-7s %-48s [%s]%n", resultado, referencia, conferencia);
    }

    public static void main(String[] args) {
        System.out.println("=== 4 exemplos corretos ===");
        testar("SILVA, M. A.", true);
        testar("ALVES FILHO, S.", true);
        testar("SOUZA, J. da S. e.", true);
        testar("ALVES FILHO, S. SOUZA, J. da. S. e.", true);

        System.out.println("\n=== 4 exemplos incorretos ===");
        testar("A, S.", false);
        testar("SILVA", false);
        testar("Silva, M. A.", false);
        testar("SILVA, M", false);

        System.out.println("\n=== Outros casos do enunciado ===");
        testar("SILVA, M. A. et al.", true);
        testar("SILVA M. A.", false);
    }
}
