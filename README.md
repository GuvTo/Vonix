# Fórmula Geral dos Números Primos — GuvTo

> Uma formulação matemática para representar o próximo número primo por meio da função contadora de primos, acompanhada de uma implementação didática em Python.

**Autor da ideia original:** GUSTAVO F.A. — **GuvTo**  
**Versão da formulação publicada:** v1.2  
**Versão da implementação Python:** 3.12  
**Linguagem:** Python 3.12 ou superior  
**Dependências externas:** nenhuma — utiliza apenas a biblioteca padrão do Python.

---

## 1. Sobre o projeto

Este projeto apresenta e implementa em Python uma formulação que descreve o próximo número primo depois de um número natural `x`. A ideia é expressar essa busca usando a **função contadora de números primos**, representada por `π(x)`.

Em vez de começar testando diretamente a divisibilidade de cada número candidato, a formulação observa quando a quantidade de primos encontrados até determinado limite aumenta exatamente uma unidade. O menor deslocamento positivo que produz esse aumento é chamado de `G(x)`. Somando esse deslocamento a `x`, obtemos `P(x)`, o próximo número primo estritamente maior que `x`.

O repositório tem finalidade matemática, didática e experimental: tornar a definição explícita, executável, verificável e aberta a estudos posteriores.

## 2. O que o projeto faz

O código implementa as seguintes funções:

| Função | Significado | Exemplo |
|---|---|---|
| `pi(x)` | Conta quantos números primos são menores ou iguais a `x`. | `pi(29) == 10` |
| `G(x)` | Encontra o menor deslocamento inteiro positivo que faz `π(x + g)` aumentar uma unidade em relação a `π(x)`. | `G(29) == 2` |
| `P(x)` | Retorna o próximo número primo estritamente maior que `x`. | `P(29) == 31` |
| `is_prime(n)` | Verifica se `n` é primo usando a diferença entre `π(n)` e `π(n - 1)`. | `is_prime(31) is True` |
| `nth_prime(n)` | Retorna o n-ésimo número primo, começando por `2` na posição 1. | `nth_prime(10) == 29` |

As funções centrais do projeto são `G(x)` e `P(x)`. `is_prime(n)` e `nth_prime(n)` são recursos auxiliares para exploração e testes.

## 3. A formulação matemática

Considere `π(x)` como a quantidade de números primos menores ou iguais a `x`.

A função de deslocamento é definida por:

\[
G(x)=\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}
\]

A função que retorna o próximo primo é:

\[
P(x)=x+G(x)
\]

Substituindo a definição de `G(x)` diretamente:

\[
P(x)=x+\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}
\]

Se `p_n` representa o n-ésimo número primo, então:

\[
\pi(p_n)=n
\]

O menor deslocamento positivo que faz a contagem passar de `n` para `n + 1` é a distância até o primo seguinte. Portanto:

\[
G(p_n)=p_{n+1}-p_n
\]

E, consequentemente:

\[
\boxed{P(p_n)=p_{n+1}}
\]

### Convenção sobre os números naturais

Nesta implementação, adotamos `ℕ = {0, 1, 2, 3, ...}` e `ℕ⁺ = {1, 2, 3, ...}`. Assim, `G(x)` e `P(x)` aceitam inteiros não negativos. Para `x = 0` ou `x = 1`, por exemplo, o próximo primo é `2`.

## 4. Exemplo explicado: x = 29

A função contadora informa que existem dez números primos menores ou iguais a 29:

\[
\pi(29)=10
\]

Agora procuramos o menor inteiro positivo `g` que satisfaça:

\[
\pi(29+g)=\pi(29)+1=11
\]

Testando o primeiro deslocamento:

\[
\pi(29+1)=\pi(30)=10
\]

O resultado continua sendo 10; portanto, `g = 1` não satisfaz a condição.

Testando o deslocamento seguinte:

\[
\pi(29+2)=\pi(31)=11
\]

A condição foi satisfeita. Como `g = 2` é o menor deslocamento positivo que a satisfaz:

\[
G(29)=2
\]

Logo:

\[
P(29)=29+2=31
\]

**Resultado:** o próximo número primo estritamente maior que 29 é 31.

## 5. Como a implementação funciona

A implementação traduz a definição para um procedimento computacional:

1. Calcula `π(x)`, a quantidade inicial de primos até `x`.
2. Começa com o deslocamento positivo `g = 1`.
3. Consulta `π(x + g)`.
4. Enquanto a contagem não for igual a `π(x) + 1`, aumenta `g` em uma unidade.
5. Quando a condição é satisfeita pela primeira vez, retorna esse `g` como `G(x)`.
6. A função `P(x)` retorna `x + G(x)`.

Para calcular `π(x)`, o programa utiliza o **Crivo de Eratóstenes** e uma tabela de contagens acumuladas (*prefix sums*). Isso permite responder às consultas de contagem em tempo constante depois que a tabela necessária já foi construída. Quando uma consulta ultrapassa o limite disponível, a tabela é ampliada.

Essa estratégia mantém a implementação fiel à definição matemática e evita reconstruir o crivo a cada pequeno incremento de `g`.

## 6. Por que este projeto foi desenvolvido?

A motivação é formalizar uma ideia matemática por meio de definições que possam ser examinadas, executadas e testadas. Ao expressar o próximo primo como o menor deslocamento que faz a função contadora aumentar uma unidade, o projeto conecta três assuntos:

- **Teoria dos números:** números primos e intervalos entre primos consecutivos.
- **Matemática discreta:** conjuntos, mínimo, números naturais e funções definidas sobre inteiros.
- **Programação:** tradução de uma definição matemática para um algoritmo verificável.

O objetivo é oferecer uma base organizada para estudar a formulação, compreender suas propriedades, experimentar valores e desenvolver investigações futuras sobre os intervalos entre números primos.

## 7. O que a formulação demonstra — e o que não afirma

A definição é uma **caracterização exata do próximo número primo**: para todo inteiro não negativo `x`, `P(x)` retorna o menor primo estritamente maior que `x`. A existência desse próximo primo decorre do fato matemático de que existem infinitos números primos.

É importante, porém, distinguir uma caracterização matemática de uma fórmula fechada ou de um algoritmo mais eficiente:

- A expressão de `G(x)` depende da função contadora `π(x)`.
- A implementação procura os deslocamentos em ordem crescente e consulta a contagem de primos até encontrar o primeiro que satisfaz a condição.
- Portanto, o código implementa a definição; ele não elimina a necessidade de obter informações sobre a distribuição dos números primos.
- Este repositório não afirma ter demonstrado uma fórmula fechada inédita para os números primos nem uma vantagem de desempenho sobre métodos tradicionais.

Uma linha de investigação futura é estudar se os intervalos anteriores entre primos, ou outras propriedades da distribuição dos primos, podem ajudar a determinar `G(x)` sem realizar a busca descrita na definição. Essa possibilidade é uma questão de pesquisa, não um resultado demonstrado neste projeto.

## 8. Requisitos

- Python **3.12 ou superior**.
- Nenhuma biblioteca de terceiros.
- Um terminal ou ambiente capaz de executar arquivos Python.

## 9. Como executar

Clone ou baixe o repositório e abra o terminal na pasta em que está o arquivo `formula_primos_guvto.py`.

### Executar a demonstração

```bash
python formula_primos_guvto.py
```

A demonstração apresenta o exemplo `x = 29`, mostra a busca pelo menor deslocamento e imprime alguns resultados adicionais.

### Executar os testes automatizados

```bash
python formula_primos_guvto.py --test
```

Os testes utilizam `unittest`, que já faz parte da biblioteca padrão do Python.

### Usar as funções em outro código

```python
from formula_primos_guvto import pi, G, P, is_prime, nth_prime

print(pi(29))         # 10
print(G(29))          # 2
print(P(29))          # 31
print(is_prime(31))   # True
print(nth_prime(10))  # 29
```

## 10. Resultados de referência

| `x` | `π(x)` | `G(x)` | `P(x)` |
|---:|---:|---:|---:|
| 0 | 0 | 2 | 2 |
| 1 | 0 | 1 | 2 |
| 2 | 1 | 1 | 3 |
| 10 | 4 | 1 | 11 |
| 20 | 8 | 3 | 23 |
| 29 | 10 | 2 | 31 |
| 30 | 10 | 1 | 31 |
| 31 | 11 | 6 | 37 |
| 50 | 15 | 3 | 53 |
| 100 | 25 | 1 | 101 |

## 11. Testes e verificação

A implementação contém testes automatizados para:

- valores conhecidos da função contadora `π(x)`;
- o exemplo original `x = 29`;
- resultados de `G(x)` e `P(x)` para entradas primas e compostas;
- primalidade dos resultados de `P(x)`;
- minimalidade do deslocamento encontrado por `G(x)`;
- identidade `P(p_n) = p_(n+1)` para os primeiros 100 números primos;
- validação de entradas e comportamento de `nth_prime(n)`.

**Última execução registrada nesta documentação:** 9 testes executados, todos aprovados. Isso verifica os casos contemplados pela suíte; não equivale a uma prova formal de correção de toda implementação possível nem a um teste de desempenho em números extremamente grandes.

## 12. Limitações conhecidas

O Crivo de Eratóstenes mantém estruturas em memória até o maior número consultado. Consequentemente, o consumo de memória cresce com esse limite. Embora a implementação seja adequada para estudo e experimentação em escalas moderadas, ela não foi projetada para consultas com números extremamente grandes.

A função `nth_prime(n)` também procura o n-ésimo primo por uma varredura crescente, sendo uma função auxiliar de conveniência, não um método especializado para grandes posições.

## 13. Estrutura do repositório

```text
.
├── README.md
└── formula_primos_guvto.py
```

- `README.md`: apresentação, explicação matemática, instruções e créditos do projeto.
- `formula_primos_guvto.py`: transcrição do material original, implementação Python, demonstração e testes automatizados.

## 14. Autoria e créditos

### Formulação original

**GUSTAVO F.A. — GuvTo**  
Autor da ideia e da formulação apresentada no post original.

### Crédito de notação matemática declarado na publicação

**Chat Gpt** — creditado no post original pelo desenvolvimento da notação matemática em que a ideia estava sendo idealizada.

### Implementação em Python

Este repositório inclui uma implementação em Python preparada a partir da formulação publicada. A implementação, sua documentação técnica e os testes automatizados são uma tradução computacional da definição; os créditos da ideia matemática original permanecem atribuídos a GUSTAVO F.A. — GuvTo.

**Versão da publicação:** v1.2  
**Data e hora registradas no texto original:** 08/09/2026 às 18:53.

### Publicação original

Leia a publicação e consulte a formulação apresentada pelo autor:

[**Fórmula geral dos números primos: matemática — Reddit / u/GuvTo**](https://www.reddit.com/user/GuvTo/comments/1wb2w1y/f%C3%B3rmula_geral_dos_n%C3%BAmeros_primos_matem%C3%A1tica/)

### Contatos

- **E-mail original informado na publicação:** [guvto.z@gmail.com](mailto:guvto.z@gmail.com)
- **Contato adicional informado pelo autor:** [super-universal.squiggle413@passinbox.com](mailto:super-universal.squiggle413@passinbox.com)
- **Perfil no Reddit:** [u/GuvTo](https://www.reddit.com/user/GuvTo/)

## 15. Licença e reutilização

Este README não declara uma licença de software. Até que uma licença seja adicionada ao repositório pelo autor, não presuma que o código ou a formulação estejam sob uma licença aberta. Para reutilização, redistribuição ou adaptação, consulte o autor e respeite os créditos da publicação original.

---

**GuvTo — Fórmula geral dos números primos.**  
Uma formulação para estudar, implementar, verificar e investigar a distribuição dos números primos.
