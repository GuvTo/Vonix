#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
FÓRMULA GERAL DOS NÚMEROS PRIMOS — IMPLEMENTAÇÃO EM PYTHON
==========================================================

Versão do material original: v1.2
Versão desta implementação: 1.0
Requisitos: Python 3.9 ou superior; somente biblioteca padrão.

AUTORIA E CRÉDITOS
------------------
Ideia/formulação original: GUSTAVO F.A (GuvTo), conforme o próprio post.
Crédito de notação matemática: Chat Gpt, conforme o próprio post informa
("e também que desenvolveu a notação matemática em que estava idealizando").

Contato original informado no post: guvto.z@gmail.com
Contato adicional informado pelo autor para esta versão: 
    super-universal.squiggle413@passinbox.com

Post original:
https://www.reddit.com/user/GuvTo/comments/1wb2w1y/f%C3%B3rmula_geral_dos_n%C3%BAmeros_primos_matem%C3%A1tica/

Data registrada pelo autor no post: 08/09/2026 18:53

IMPORTANTE SOBRE A AUTORIA
--------------------------
A ideia matemática e o texto transcrito abaixo são atribuídos a GUSTAVO F.A,
conforme o post original. Esta implementação em Python foi preparada nesta
versão a pedido do autor: ela traduz a definição para código executável,
acrescenta documentação técnica e testes automatizados. Isso não altera a
autoria da ideia original.

CONVENÇÃO MATEMÁTICA E COMPUTACIONAL
------------------------------------
Neste arquivo, adotamos N = {0, 1, 2, ...} e N+ = {1, 2, 3, ...}.
A função π(x) conta os números primos menores ou iguais a x.

    G(x) = min { g em N+ : π(x + g) = π(x) + 1 }
    P(x) = x + G(x)

Para todo inteiro x >= 0, G(x) é a distância até o menor primo estritamente
maior que x; P(x) devolve esse próximo primo. A existência de P(x) é garantida
pelo fato matemático de que existem infinitos números primos.

A implementação calcula π por meio do Crivo de Eratóstenes e de uma tabela de
somas acumuladas (prefixos). Para respeitar literalmente a definição, G(x)
examina g = 1, 2, 3, ... e consulta π(x + g), até encontrar o primeiro aumento
exatamente igual a uma unidade.

LIMITES E INTERPRETAÇÃO
-----------------------
A fórmula é uma caracterização exata do próximo primo, mas não é, por si só,
uma fórmula fechada que determine o próximo primo sem consultar π ou alguma
informação equivalente sobre os primos. O código é didático e correto para
entradas inteiras não negativas, mas o crivo usa memória proporcional ao maior
número consultado. Para números extremamente grandes, seriam necessárias
estruturas e algoritmos especializados de contagem/fatoração/primalidade.

TRANSCRIÇÃO DO TEXTO DO POST ORIGINAL
-------------------------------------
A transcrição abaixo preserva o texto e as fórmulas apresentados na publicação.
O link acima aponta para o post original.

Fórmula geral dos números primos: matemática

Em markdown:

***

fórmulas dos primos v1.2

fórmulas dos primos: v1.2

***

quem criou?

eu: GUSTAVO F.A

contato: guvto.z@gmail.com

e também que desenvolveu a notação matemática em que estava idealizando: Chat Gpt

data: 08/09/2026 18:53

***

fórmula dos primos

***

A1:

$$

G(x)=\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}

$$

$$

P(x)=x+G(x)

$$

***

$$

P(x)=x+\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}

$$

***

$$

P(p_n)=p_{n+1}

$$

***

Geral: explicação do chat GPT da minha ideia no modelo formal

***

# Função do próximo primo pela função contadora de primos

Considere \(x \in \mathbb{N}\) e a função contadora de primos \(\pi(x)\), definida como a quantidade de números primos menores ou iguais a \(x\).

O próximo primo depois de \(x\) pode ser obtido procurando o menor número inteiro positivo \(g\) que faça a função \(\pi(x)\) aumentar exatamente uma unidade. Esse número \(g\) representa o intervalo entre \(x\) e o próximo primo:

$$

G(x)=\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}.

$$

A função que produz o próximo primo é, portanto:

$$

P(x)=x+G(x).

$$

Substituindo \(G(x)\) diretamente:

$$

\boxed{

P(x)=x+\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}

}

$$

Se \(x=p_n\) for o \(n\)-ésimo número primo, então:

$$

\pi(p_n)=n.

$$

O menor \(g>0\) que satisfaz

$$

\pi(p_n+g)=n+1

$$

é exatamente a distância entre \(p_n\) e o próximo primo \(p_{n+1}\). Portanto:

$$

G(p_n)=p_{n+1}-p_n

$$

e, consequentemente:

$$

\boxed{P(p_n)=p_{n+1}}.

$$

### Exemplo

Para \(x=29\):

$$

\pi(29)=10.

$$

Procuramos o menor \(g>0\) tal que:

$$

\pi(29+g)=11.

$$

Para \(g=1\):

$$

\pi(30)=10.

$$

Portanto, \(g=1\) não satisfaz a condição.

Para \(g=2\):

$$

\pi(31)=11.

$$

Logo:

$$

G(29)=2

$$

e:

$$

P(29)=29+2=31.

$$

Assim, a função pode ser interpretada como:

$$

\boxed{P(x)=\text{próximo número primo depois de }x}

$$

e

$$

\boxed{G(x)=\text{gap entre }x\text{ e o próximo primo}.}

$$

A relação fundamental é:

$$

\boxed{P(x)=x+G(x)}

$$

com

$$

\boxed{G(x)=\min\left\{g\in\mathbb{N}^{+}:\pi(x+g)=\pi(x)+1\right\}.}

$$

Essa formulação é exata. Entretanto, ela ainda não é uma fórmula fechada para prever o próximo primo sem consultar a função \(\pi(x)\): o ponto matematicamente mais interessante seria encontrar uma expressão que determine \(G(x)\) diretamente a partir de \(x\), de \(\pi(x)\) e, eventualmente, dos gaps anteriores.

***

ainda não foi feito teste geral e amplo,mas estar aí. espero ter ajudado em algo.

FIM DA TRANSCRIÇÃO
==================

Uso rápido:
    python formula_primos_guvto.py

Executar os testes automatizados:
    python formula_primos_guvto.py --test
"""

from __future__ import annotations

import sys
import unittest
from typing import Final


# ---------------------------------------------------------------------------
# METADADOS DO MATERIAL
# ---------------------------------------------------------------------------

TITULO: Final[str] = "Fórmula geral dos números primos: matemática"
VERSAO_POST: Final[str] = "v1.2"
AUTOR_IDEA: Final[str] = "GUSTAVO F.A (GuvTo)"
CREDITO_NOTACAO: Final[str] = "Chat Gpt (conforme declarado no post original)"
DATA_REGISTRADA_NO_POST: Final[str] = "08/09/2026 18:53"
URL_POST: Final[str] = (
    "https://www.reddit.com/user/GuvTo/comments/1wb2w1y/"
    "f%C3%B3rmula_geral_dos_n%C3%BAmeros_primos_matem%C3%A1tica/"
)
CONTATOS: Final[tuple[str, ...]] = (
    "guvto.z@gmail.com",
    "super-universal.squiggle413@passinbox.com",
)


# ---------------------------------------------------------------------------
# VALIDAÇÃO DE ENTRADAS
# ---------------------------------------------------------------------------

def _validar_inteiro(valor: int, nome: str) -> None:
    """Valida que valor seja um inteiro Python, sem aceitar valores booleanos.

    Em Python, bool é uma subclasse de int. A verificação explícita evita que
    True e False sejam aceitos silenciosamente como 1 e 0.

    Args:
        valor: Valor que será validado.
        nome: Nome do argumento, usado na mensagem de erro.

    Raises:
        TypeError: Se valor não for um int verdadeiro ou for bool.
    """
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise TypeError(f"{nome} deve ser um número inteiro (int).")


def _validar_natural(valor: int, nome: str = "x") -> None:
    """Valida um número natural na convenção N = {0, 1, 2, ...}.

    Args:
        valor: Número a validar.
        nome: Nome do argumento.

    Raises:
        TypeError: Se valor não for um inteiro válido.
        ValueError: Se valor for negativo.
    """
    _validar_inteiro(valor, nome)
    if valor < 0:
        raise ValueError(f"{nome} deve ser maior ou igual a zero.")


# ---------------------------------------------------------------------------
# FUNÇÃO CONTADORA DE PRIMOS π(x)
# ---------------------------------------------------------------------------

class PrimeCountingFunction:
    """Calcula π(x), a quantidade de primos menores ou iguais a x.

    A classe utiliza o Crivo de Eratóstenes para identificar os primos até um
    limite e uma tabela de prefixos para responder π(x) em tempo O(1) depois
    que o limite necessário já foi construído.

    Quando uma consulta ultrapassa o limite atual, o crivo é reconstruído com
    um limite geometricamente maior. Isso evita reconstruir a tabela a cada
    pequeno incremento usado na busca de G(x).

    Attributes:
        limit: Maior índice disponível na tabela interna.
    """

    def __init__(self, initial_limit: int = 1) -> None:
        """Inicializa a função contadora.

        Args:
            initial_limit: Limite inicial do crivo. Deve ser inteiro >= 1.

        Raises:
            TypeError: Se initial_limit não for inteiro.
            ValueError: Se initial_limit for menor que 1.
        """
        _validar_inteiro(initial_limit, "initial_limit")
        if initial_limit < 1:
            raise ValueError("initial_limit deve ser maior ou igual a 1.")

        self._limit: int = 1
        self._prefix: list[int] = [0, 0]
        self._ensure_limit(initial_limit)

    @property
    def limit(self) -> int:
        """Retorna o maior número coberto pela tabela atual."""
        return self._limit

    def _ensure_limit(self, requested_limit: int) -> None:
        """Garante que a tabela de π esteja construída até requested_limit.

        O tamanho cresce geometricamente. A tabela de prefixos satisfaz:

            prefix[n] = quantidade de primos p tais que 2 <= p <= n.

        Args:
            requested_limit: Maior índice que precisa ser consultado.
        """
        if requested_limit <= self._limit:
            return

        new_limit = max(requested_limit, 16, self._limit * 2)

        # Inicialmente, todos os inteiros são marcados como candidatos.
        sieve = bytearray(b"\x01") * (new_limit + 1)
        sieve[0] = 0
        sieve[1] = 0

        # Elimina múltiplos de cada primo até a raiz quadrada do limite.
        divisor = 2
        while divisor * divisor <= new_limit:
            if sieve[divisor]:
                start = divisor * divisor
                amount = ((new_limit - start) // divisor) + 1
                sieve[start : new_limit + 1 : divisor] = b"\x00" * amount
            divisor += 1

        # Constrói as somas acumuladas, isto é, os valores de π(n).
        prefix = [0] * (new_limit + 1)
        prime_total = 0
        for number, is_prime_flag in enumerate(sieve):
            prime_total += is_prime_flag
            prefix[number] = prime_total

        self._prefix = prefix
        self._limit = new_limit

    def __call__(self, x: int) -> int:
        """Retorna π(x), contando os primos menores ou iguais a x.

        Para x < 2, o resultado é zero, pois não há primos menores ou iguais
        a esse valor no domínio inteiro considerado.

        Args:
            x: Limite superior inteiro da contagem.

        Returns:
            Quantidade de números primos p com p <= x.

        Raises:
            TypeError: Se x não for inteiro ou for bool.
        """
        _validar_inteiro(x, "x")
        if x < 2:
            return 0

        self._ensure_limit(x)
        return self._prefix[x]


# Instância compartilhada: evita refazer o crivo em chamadas sucessivas.
_PI: Final[PrimeCountingFunction] = PrimeCountingFunction()


def pi(x: int) -> int:
    """Função π(x): conta os números primos menores ou iguais a x.

    Esta função implementa a notação π(x) usada no post original.

    Args:
        x: Inteiro que estabelece o limite superior da contagem.

    Returns:
        Quantidade de primos menores ou iguais a x.

    Example:
        >>> pi(10)
        4
        >>> pi(29)
        10
        >>> pi(31)
        11
    """
    return _PI(x)


# ---------------------------------------------------------------------------
# FUNÇÕES PRINCIPAIS G(x) E P(x)
# ---------------------------------------------------------------------------

def G(x: int) -> int:
    r"""Calcula G(x), o menor deslocamento positivo que aumenta π em 1.

    Definição implementada, fiel ao post:

        G(x) = min { g ∈ N+ : π(x + g) = π(x) + 1 }

    O algoritmo primeiro calcula π(x). Em seguida, testa g = 1, 2, 3, ...,
    consultando π(x + g), e retorna o primeiro g para o qual a contagem é
    exatamente π(x) + 1.

    Para todo x natural, o resultado equivale à distância entre x e o menor
    número primo estritamente maior que x.

    Args:
        x: Número natural, incluindo zero.

    Returns:
        Menor deslocamento positivo g que satisfaz a definição.

    Raises:
        TypeError: Se x não for inteiro ou for bool.
        ValueError: Se x for negativo.

    Example:
        >>> G(29)
        2
        >>> G(30)
        1
    """
    _validar_natural(x)

    quantidade_inicial = pi(x)
    deslocamento = 1

    # O incremento de π entre dois inteiros consecutivos é 0 ou 1.
    # Assim, o primeiro ponto que atinge quantidade_inicial + 1 é o próximo
    # primo estritamente maior que x.
    while pi(x + deslocamento) != quantidade_inicial + 1:
        deslocamento += 1

    return deslocamento


def P(x: int) -> int:
    r"""Calcula P(x), o próximo número primo estritamente maior que x.

    Definição implementada, fiel ao post:

        P(x) = x + G(x)

    Como G(x) é o menor deslocamento positivo que faz π aumentar exatamente
    uma unidade, P(x) é o menor primo maior que x.

    Args:
        x: Número natural, incluindo zero.

    Returns:
        Próximo número primo estritamente maior que x.

    Raises:
        TypeError: Se x não for inteiro ou for bool.
        ValueError: Se x for negativo.

    Example:
        >>> P(29)
        31
        >>> P(20)
        23
    """
    _validar_natural(x)
    return x + G(x)


# ---------------------------------------------------------------------------
# FUNÇÕES AUXILIARES PARA EXPLORAÇÃO E VERIFICAÇÃO
# ---------------------------------------------------------------------------

def is_prime(n: int) -> bool:
    """Informa se n é primo, usando a diferença entre π(n) e π(n - 1).

    Um inteiro n >= 2 é primo exatamente quando a função contadora aumenta
    uma unidade ao passar de n - 1 para n.

        n é primo  <=>  π(n) - π(n - 1) = 1

    Args:
        n: Inteiro a verificar.

    Returns:
        True se n for primo; False em caso contrário.

    Raises:
        TypeError: Se n não for inteiro ou for bool.
    """
    _validar_inteiro(n, "n")
    if n < 2:
        return False
    return pi(n) - pi(n - 1) == 1


def nth_prime(n: int) -> int:
    """Retorna o n-ésimo número primo, considerando a sequência iniciada em 2.

    Esta função auxiliar permite testar a identidade do post:

        P(p_n) = p_(n+1)

    Args:
        n: Posição do primo, começando em 1.

    Returns:
        O n-ésimo número primo.

    Raises:
        TypeError: Se n não for inteiro ou for bool.
        ValueError: Se n for menor que 1.

    Example:
        >>> nth_prime(1)
        2
        >>> nth_prime(10)
        29
    """
    _validar_inteiro(n, "n")
    if n < 1:
        raise ValueError("n deve ser maior ou igual a 1.")

    candidato = 1
    while pi(candidato) < n:
        candidato += 1
    return candidato


def demonstracao() -> None:
    """Mostra no terminal a aplicação da fórmula ao exemplo original x = 29.

    Exibe π(29), os testes de deslocamento g = 1 e g = 2, G(29) e P(29).
    Também mostra alguns exemplos adicionais para facilitar a exploração.
    """
    x = 29
    inicial = pi(x)

    print("FÓRMULA GERAL DOS NÚMEROS PRIMOS — GUVTO")
    print("=" * 48)
    print(f"π({x}) = {inicial}")
    print("\nBusca do menor g positivo:")

    deslocamento = 1
    while True:
        atual = pi(x + deslocamento)
        print(f"  g = {deslocamento}: π({x + deslocamento}) = {atual}")
        if atual == inicial + 1:
            break
        deslocamento += 1

    print(f"\nG({x}) = {deslocamento}")
    print(f"P({x}) = {x} + {deslocamento} = {P(x)}")

    print("\nExemplos adicionais:")
    for exemplo in (0, 1, 2, 10, 20, 29, 30, 31, 50, 100):
        print(
            f"  x={exemplo:>3} | π(x)={pi(exemplo):>3} | "
            f"G(x)={G(exemplo):>2} | P(x)={P(exemplo):>3}"
        )


# ---------------------------------------------------------------------------
# TESTES AUTOMATIZADOS
# ---------------------------------------------------------------------------

class TesteFuncaoContadora(unittest.TestCase):
    """Testes conhecidos da função π(x)."""

    def test_valores_basicos_de_pi(self) -> None:
        """Confere valores de referência para π(x)."""
        casos = {
            0: 0,
            1: 0,
            2: 1,
            3: 2,
            10: 4,
            20: 8,
            29: 10,
            30: 10,
            31: 11,
            100: 25,
        }
        for entrada, esperado in casos.items():
            with self.subTest(x=entrada):
                self.assertEqual(pi(entrada), esperado)

    def test_pi_nao_aceita_bool_ou_float(self) -> None:
        """Confere a validação de tipo de π(x)."""
        with self.assertRaises(TypeError):
            pi(True)
        with self.assertRaises(TypeError):
            pi(10.5)  # type: ignore[arg-type]


class TesteFormulaGeral(unittest.TestCase):
    """Testes das definições G(x) e P(x)."""

    def test_exemplo_original_29(self) -> None:
        """Reproduz o exemplo central publicado no post."""
        self.assertEqual(pi(29), 10)
        self.assertEqual(pi(30), 10)
        self.assertEqual(pi(31), 11)
        self.assertEqual(G(29), 2)
        self.assertEqual(P(29), 31)

    def test_outros_valores(self) -> None:
        """Confere resultados conhecidos para entradas compostas e primas."""
        casos = {
            0: 2,
            1: 2,
            2: 3,
            3: 5,
            4: 5,
            7: 11,
            10: 11,
            20: 23,
            29: 31,
            30: 31,
            31: 37,
            50: 53,
            100: 101,
        }
        for entrada, esperado in casos.items():
            with self.subTest(x=entrada):
                self.assertEqual(P(entrada), esperado)
                self.assertEqual(G(entrada), esperado - entrada)

    def test_p_sempre_retorna_primo_maior(self) -> None:
        """Confere primalidade e desigualdade P(x) > x em vários valores."""
        for x in range(0, 301):
            with self.subTest(x=x):
                resultado = P(x)
                self.assertGreater(resultado, x)
                self.assertTrue(is_prime(resultado))

    def test_minimo_de_g(self) -> None:
        """Confere que nenhum deslocamento menor já aumenta π em uma unidade."""
        for x in range(0, 151):
            deslocamento = G(x)
            inicial = pi(x)
            self.assertEqual(pi(x + deslocamento), inicial + 1)
            for g_menor in range(1, deslocamento):
                self.assertNotEqual(pi(x + g_menor), inicial + 1)

    def test_identidade_p_pn(self) -> None:
        """Testa P(p_n) = p_(n+1) para os primeiros 100 números primos."""
        for n in range(1, 101):
            primo_atual = nth_prime(n)
            proximo_primo = nth_prime(n + 1)
            with self.subTest(n=n):
                self.assertEqual(P(primo_atual), proximo_primo)

    def test_validacao_de_dominio(self) -> None:
        """Confere que G e P rejeitam negativos, booleanos e números reais."""
        for funcao in (G, P):
            with self.subTest(funcao=funcao.__name__, caso="negativo"):
                with self.assertRaises(ValueError):
                    funcao(-1)
            with self.subTest(funcao=funcao.__name__, caso="bool"):
                with self.assertRaises(TypeError):
                    funcao(True)
            with self.subTest(funcao=funcao.__name__, caso="float"):
                with self.assertRaises(TypeError):
                    funcao(3.14)  # type: ignore[arg-type]

    def test_nth_prime(self) -> None:
        """Confere a função auxiliar de posição dos números primos."""
        self.assertEqual(nth_prime(1), 2)
        self.assertEqual(nth_prime(2), 3)
        self.assertEqual(nth_prime(10), 29)
        self.assertEqual(nth_prime(100), 541)
        with self.assertRaises(ValueError):
            nth_prime(0)


# ---------------------------------------------------------------------------
# PONTO DE ENTRADA
# ---------------------------------------------------------------------------

def main() -> int:
    """Executa a demonstração ou a suíte de testes conforme o argumento.

    Uso:
        python formula_primos_guvto.py         # demonstração
        python formula_primos_guvto.py --test  # testes automatizados

    Returns:
        Código de saída: 0 em caso de sucesso; 1 se os testes falharem.
    """
    if "--test" in sys.argv[1:]:
        suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
        resultado = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if resultado.wasSuccessful() else 1

    demonstracao()
    print("\nPara executar os testes automatizados: python formula_primos_guvto.py --test")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
