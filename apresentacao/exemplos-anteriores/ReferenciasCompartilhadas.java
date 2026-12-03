// Slide "Exemplo: Referências Compartilhadas".
public class ReferenciasCompartilhadas {
    public static void main(String[] args) {
        Pessoa p1 = new Pessoa("Ana");
        Pessoa p2 = p1; // p2 NÃO é uma cópia — aponta para o mesmo objeto
        p1.setNome("Maria");
        System.out.println(p2.getNome()); // Saída: Maria (mesmo objeto!)
    }
}

class Pessoa {
    private String nome;

    public Pessoa(String nome) { this.nome = nome; }
    public void setNome(String nome) { this.nome = nome; }
    public String getNome() { return nome; }
}
