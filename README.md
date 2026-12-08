# EP1 — Problema do Skyline

**Projeto e Análise de Algoritmos — Bacharelado em Ciência da Computação, UFSCar**

Prof. Dr. Eduardo Takeo Ueda

**Autores**

- Gabriel Mateus Souza — RA 832254
- Letícia Ramos Fernandes — RA 834748
- Otávio Inácio de Oliveira — RA 831718

**Vídeo da apresentação:** `[PREENCHER: link do vídeo]`

## Visão Geral do Problema

Cada edifício é uma tripla de inteiros $(e, h, d)$, com $0 \le e < d$ e $h > 0$, e ocupa o intervalo semiaberto $[e, d)$ com altura $h$. Os edifícios podem vir em qualquer ordem.

A saída é a silhueta: o contorno superior do conjunto, descrito por pontos críticos $(x, h)$. Cada altura vale de $x$ até o ponto seguinte. A lista obedece a estas regras:

- as coordenadas $x$ são estritamente crescentes;
- pares consecutivos têm alturas diferentes;
- trechos sem edifícios têm altura $0$;
- o primeiro par tem $h > 0$ e o último tem $h = 0$;
- para $n = 0$, a silhueta é vazia.

## Estratégia de Divisão e Conquista e Arquitetura

Todo o código está em `skyline.py`. A classe `Edificio` guarda a tripla `(e, h, d)`, e a classe `Silhueta` guarda a lista `pares`.

- **Casos base** (`skyline`): a lista vazia devolve uma `Silhueta` sem pares. Com um único edifício, `silhuetaEdificio` devolve `[(e, h), (d, 0)]`.
- **Divisão** (`skyline`): `mid = len(edificios) // 2` separa a lista em `edificios[:mid]` e `edificios[mid:]`, cujos tamanhos diferem em no máximo 1. Não há ordenação prévia.
- **Conquista** (`skyline`): uma chamada recursiva para cada metade.
- **Combinação** (`unirSilhuetas`): varredura das duas silhuetas com dois ponteiros.

### Combinação

`unirSilhuetas` mantém os índices `i` e `j` e as alturas correntes `hs1` e `hs2`, ambas iniciadas em $0$. A cada iteração:

1. Escolhe o menor $x$ ainda não processado entre `s1.pares[i]` e `s2.pares[j]`. Quando uma lista se esgota, consome apenas a outra.
2. Atualiza a altura da silhueta que muda nesse $x$ e avança o ponteiro correspondente. Se as duas mudam no mesmo $x$, atualiza `hs1` e `hs2` e avança `i` e `j` na mesma iteração.
3. Só então calcula `max(hs1, hs2)`.
4. Acrescenta o par $(x, \max)$ apenas se a altura for diferente da última registrada.

### Imagem SVG

`gerarSVG` roda somente quando o terceiro argumento é informado. A função monta o SVG como texto, sem bibliotecas externas:

- usa uma única escala para os dois eixos, o que preserva as proporções, em uma tela de 800 x 450;
- converte a silhueta em um contorno em degraus, desenhado com `polygon` (preenchimento) e `polyline` (traço);
- marca nos eixos as coordenadas $x$ e as alturas presentes na silhueta;
- para entrada vazia, desenha apenas os eixos, incluindo a linha de base.

## Correção e Análise de Complexidade

### Correção da combinação

Suponha que `s1` e `s2` sejam silhuetas válidas (a base da indução são os dois casos base).

**Invariante:** depois de processar a coordenada $x$, `hs1` e `hs2` são as alturas de `s1` e `s2` em $x$, e `s3` descreve corretamente o máximo das duas até $x$.

- **Inicialização:** antes do primeiro ponto, as duas alturas são $0$.
- **Manutenção:** o próximo $x$ é o menor ainda não processado, logo nenhuma altura muda entre a coordenada anterior e ele. Todas as mudanças em $x$ são aplicadas antes do cálculo de `max(hs1, hs2)`, que é portanto a altura exata da união a partir de $x$.
- **Término:** a varredura só para quando os pontos das duas listas foram consumidos.

Disso seguem as propriedades da saída:

- **$x$ estritamente crescente:** cada coordenada é processada uma única vez, inclusive as empatadas, em ordem crescente.
- **Sem alturas adjacentes iguais:** um par só entra se sua altura difere da anterior.
- **Sobreposição e vazios:** onde há sobreposição, prevalece a maior altura; onde nenhuma silhueta cobre o trecho, o máximo é $0$.
- **Extremidades empatadas:** se um edifício termina onde outro de mesma altura começa, as duas mudanças são aplicadas juntas e não surge um ponto falso de altura $0$.
- **Início e fim:** o primeiro ponto das entradas tem altura positiva. No último, as duas alturas voltam a $0$.

### Complexidade de Tempo

Seja $T(n)$ o tempo de execução de `skyline` para uma entrada com $n$ edifícios (desconsiderando a geração opcional do SVG):

- Os casos base ($n = 0$ e $n = 1$) executam em tempo constante $\Theta(1)$.
- A divisão da lista por fatiamento (`edificios[:mid]` e `edificios[mid:]`) leva tempo $\Theta(n)$.
- As duas chamadas recursivas operam sobre subproblemas de tamanhos $\lfloor n/2 \rfloor$ e $\lceil n/2 \rceil$, custando $T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil)$.
- Como cada edifício gera no máximo $2$ pontos críticos, duas silhuetas de subconjuntos de tamanho $n/2$ possuem no máximo $p \le n$ e $q \le n$ pontos. O laço de `unirSilhuetas` avança ao menos um dos ponteiros `i` ou `j` a cada iteração realizando operações $O(1)$, executando em tempo $O(p + q) = O(n)$.

A relação de recorrência resultante é:

$$T(n) = 2T(n/2) + \Theta(n)$$

Pelo Caso 2 do Teorema Mestre, com $a = 2$, $b = 2$, expoente crítico $1$ e $f(n) = \Theta(n)$, a complexidade assintótica de tempo no pior caso é $\Theta(n \log n)$ (ou $O(n \log n)$, desconsiderando a geração do SVG).

$$T(n) = \Theta(n \log n)$$

### Complexidade de Espaço

- **Pilha de recursão:** Como a lista de entrada é dividida ao meio a cada nível, a árvore de recursão possui profundidade $\lceil \log_2 n \rceil + 1$, exigindo $O(\log n)$ de espaço na pilha de chamadas.
- **Estruturas auxiliares e saída:** Em cada nível da recursão, os fatiamentos de listas e as instâncias intermediárias de `Silhueta` armazenam no máximo $O(n)$ elementos simultaneamente antes de serem descartados após o retorno da chamada. A silhueta final contém no máximo $2n$ pares.

Somando a pilha de recursão e as estruturas auxiliares, a complexidade de espaço total é $O(n)$.

## Execução e Formatos de Arquivo

**Requisitos:** Python 3.15.2. O programa importa apenas o módulo `sys`, da biblioteca padrão.

```bash
python skyline.py entrada.txt saida.txt
python skyline.py entrada.txt saida.txt imagem.svg
```

**Entrada:** a primeira linha traz $n \ge 0$; cada uma das $n$ linhas seguintes traz `e h d`. O arquivo não deve ter linhas em branco após os dados.

**Saída:** a primeira linha traz $k$; cada uma das $k$ linhas seguintes traz `x h`. Para $n = 0$, o arquivo contém apenas `0`.

Exemplo do enunciado:

```text
entrada.txt        saida.txt
7                  7
14 7 18            2 5
2 5 7              4 8
18 3 21            10 0
4 8 10             12 4
13 2 15            14 7
3 3 6              18 3
12 4 16            21 0
```

## Casos de Teste

Cada caso tem um par de arquivos em `testes/`: `<nome>_entrada.txt` e `<nome>_saida.txt` (saída esperada).

- `01_exemplo`: exemplo do enunciado
- `02_vazia`: entrada vazia
- `03_um_edificio`: um único edifício
- `04_separados`: edifícios separados
- `05_sobreposicao_parcial`: sobreposição parcial
- `06_contido`: um edifício inteiramente contido em outro
- `07_mesma_altura`: edifícios de mesma altura
- `08_extremidades_iguais`: começos e términos na mesma coordenada
- `09_adjacentes`: um edifício começa onde outro termina, com alturas iguais e diferentes
- `10_repetidos`: edifícios repetidos
- `11_outra_ordem`: edifícios do exemplo em outra ordem, com a mesma saída esperada

Para rodar todos os testes, a partir da pasta do projeto:

```bash
python rodar_testes.py
```

Para rodar um caso isolado e gerar a imagem:

```bash
python skyline.py testes/01_exemplo_entrada.txt saida.txt imagem.svg
```

Compare `saida.txt` com `testes/01_exemplo_saida.txt`. Os demais casos seguem o mesmo padrão.

`rodar_testes.py` executa `skyline.py` em cada entrada e verifica:

- $k$ igual ao número de pares e pares iguais aos esperados;
- coordenadas $x$ estritamente crescentes, portanto sem repetição;
- ausência de pares consecutivos com a mesma altura;
- altura inicial positiva e final zero, quando a silhueta não é vazia.

## Uso de Ferramentas de Inteligência Artificial

- **Claude (Anthropic):** revisão do código em relação ao enunciado, criação dos arquivos em `testes/` e do script `rodar_testes.py`, conferência das saídas e redação deste README.
- **Outros usos (implementação, slides ou outras ferramentas):** `[PREENCHER: ferramenta e forma de uso, ou "nenhum"]`
