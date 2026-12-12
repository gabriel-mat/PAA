# EP1 — Problema do Skyline

**Projeto e Análise de Algoritmos — Bacharelado em Ciência da Computação, UFSCar**

Prof. Dr. Eduardo Takeo Ueda

**Autores**

- Gabriel Mateus Souza — RA 832254
- Letícia Ramos Fernandes — RA 834748
- Otávio Inácio de Oliveira — RA 831718

**Vídeo da apresentação:** [link do vídeo](https://photos.app.goo.gl/Bx9nXY36AYCQqL6P6)

## Visão Geral do Problema

O problema do Skyline consiste em encontrar o contorno formado por um conjunto de edifícios vistos de frente. Cada edifício é representado por uma tripla de inteiros $(e, h, d)$, em que `e` e `d` indicam suas coordenadas horizontais esquerda e direita, respectivamente, e `h` representa sua altura. Os edifícios podem estar sobrepostos, separados ou contidos uns nos outros, e podem ser fornecidos em qualquer ordem.

O objetivo é determinar a silhueta desse conjunto, isto é, o contorno superior formado pelos edifícios. Para isso, em cada trecho, considera-se a maior altura entre os edifícios que o ocupam. A silhueta é representada por uma sequência de pontos críticos $(x, h)$, que indicam as coordenadas em que a altura do contorno muda. Nos trechos sem edifícios, a altura é zero.

A lista de pontos da silhueta deve obedecer às seguintes regras:

- as coordenadas `x` devem estar em ordem estritamente crescente;
- pontos consecutivos devem ter alturas diferentes;
- o primeiro ponto deve ter altura positiva e o último deve ter altura zero;
- para uma entrada sem edifícios ($n = 0$), a silhueta é vazia.

## Execução e Formatos de Arquivo

**Requisitos:** Python 3.15.2. O programa importa apenas o módulo `sys`, da biblioteca padrão.

O programa aceita duas formas de execução:

**1. Gerando apenas o arquivo de saída**

```bash
python skyline.py entrada.txt saida.txt
```

**2. Gerando também uma imagem SVG**

```bash
python skyline.py entrada.txt saida.txt imagem.svg
```

Os dois primeiros argumentos são obrigatórios: o primeiro indica o arquivo de entrada e o segundo, o arquivo de saída. O terceiro argumento é opcional e indica o nome do arquivo SVG em que será salva a imagem da silhueta.

**Entrada:** a primeira linha contém o número $n$ de edifícios. Cada uma das $n$ linhas seguintes contém três inteiros, separados por espaços, no formato `e h d`. O arquivo não deve ter linhas em branco após os dados.

**Saída:** a primeira linha contém o número $k$ de pontos da silhueta. Cada uma das $k$ linhas seguintes contém dois inteiros, separados por espaço, no formato `x h`. Para $n = 0$, o arquivo contém apenas `0`.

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

## Estratégia de Divisão e Conquista e Arquitetura

Todo o código está em `skyline.py`. A classe `Edificio` armazena os dados de cada edifício (`e`, `h` e `d`), enquanto a classe `Silhueta` armazena a lista de pontos da silhueta em `pares`.

A função `skyline` segue as etapas de Divisão e Conquista:

- **Casos base:** se a lista estiver vazia, retorna uma `Silhueta` sem pares. Se houver apenas um edifício, `silhuetaEdificio` retorna `[(e, h), (d, 0)]`.
- **Divisão:** `mid = len(edificios) // 2` divide a lista em `edificios[:mid]` e `edificios[mid:]`. Assim, as duas partes têm tamanhos que diferem em no máximo 1. Não é necessário ordenar os edifícios antes da divisão.
- **Conquista:** a função `skyline` é chamada recursivamente para cada uma das metades.
- **Combinação:** `unirSilhuetas` reúne as duas silhuetas em uma única, usando uma varredura com dois ponteiros.

### Combinação

A função `unirSilhuetas` percorre as duas silhuetas usando os índices `i` e `j`, que indicam os próximos pontos a serem processados. As alturas atuais de cada silhueta, `hs1` e `hs2`, começam em $0$. A cada iteração:

1. Escolhe a menor coordenada $x$ ainda não processada entre `s1.pares[i]` e `s2.pares[j]`. Quando uma das listas termina, continua percorrendo os pontos da outra.
2. Atualiza a altura da silhueta correspondente a essa coordenada e avança seu ponteiro. Se as duas silhuetas mudam na mesma coordenada, as duas alturas são atualizadas e os dois ponteiros avançam na mesma iteração.
3. Depois das atualizações, calcula `max(hs1, hs2)`, que representa a altura da silhueta resultante naquele trecho.
4. Adiciona o par $(x, \max)$ ao resultado somente se essa altura for diferente da última altura registrada.

### Imagem SVG

A função `gerarSVG` é executada somente quando o terceiro argumento é informado. Ela monta o conteúdo do arquivo SVG como texto, sem utilizar bibliotecas externas:

- utiliza uma única escala para os dois eixos, preservando as proporções, em uma tela de 800 x 450;
- representa a silhueta como um contorno em degraus, usando `polygon` para o preenchimento e `polyline` para o traço;
- marca nos eixos as coordenadas $x$ e as alturas presentes na silhueta;
- para uma entrada vazia, desenha apenas os eixos, incluindo a linha de base.

## Correção e Análise de Complexidade

### Correção da combinação

Correção da combinação
Suponha que s1 e s2 sejam silhuetas válidas, como ocorre nos casos base da recursão.

**Invariante**: depois de processar uma coordenada x, hs1 e hs2 correspondem às alturas de s1 e s2 nessa coordenada, respectivamente, e s3 representa corretamente a silhueta resultante da união de s1 e s2 até as posições já processadas (i - 1 e j - 1).

**- Inicialização:** antes de processar o primeiro ponto, as alturas de s1 e s2 são inicializadas com 0, pois, por definição, a altura de uma silhueta antes do seu primeiro ponto é zero. Além disso, s3 é inicializada como vazia, assim como os índices i e j são inicializados com 0. Portanto, como ainda não existem pontos processados, s3 representa corretamente a união das silhuetas até aquele momento, por vacuidade.

**- Manutenção:** a cada iteração, escolhemos a menor coordenada x entre os próximos pontos ainda não processados de s1 e s2. Em seguida, atualizamos hs1 e hs2 com as respectivas alturas nessa coordenada. Calculamos então a altura resultante como max(hs1, hs2), garantindo que s3 represente a maior altura entre as duas silhuetas. Essa altura só é adicionada a s3 quando ocorre uma mudança em relação à altura anterior, evitando pontos desnecessários. Por fim, incrementamos i, j ou ambos, dependendo de quais silhuetas possuem um ponto na coordenada processada. Assim, o invariante permanece válido para a próxima iteração.

**- Término:** a varredura termina somente depois que todos os pontos das duas silhuetas foram processados, ou seja, quando i = s1.qtd() e j = s2.qtd(). Portanto, pelo invariante, s3 representa corretamente a união completa de s1 e s2, garantindo a correção da combinação.

Com isso, a silhueta resultante mantém as propriedades exigidas:

- **Coordenadas em ordem crescente:** cada coordenada é processada uma única vez, inclusive quando as duas silhuetas apresentam uma mudança no mesmo $x$.
- **Alturas consecutivas diferentes:** um novo ponto só é adicionado quando sua altura difere da última registrada.
- **Sobreposições e espaços vazios:** nas regiões de sobreposição, prevalece a maior altura; onde não há edifícios, a altura resultante é $0$.
- **Extremidades coincidentes:** quando uma silhueta termina e outra começa na mesma coordenada, as duas mudanças são aplicadas antes do cálculo da altura. Assim, não é criado um ponto incorreto com altura $0$.
- **Início e fim:** o primeiro ponto de uma silhueta não vazia tem altura positiva. Depois de processar o último ponto, as duas alturas voltam a $0$.

Como os casos base produzem silhuetas válidas e a combinação de duas silhuetas válidas também produz uma silhueta válida, o algoritmo está correto para qualquer quantidade de edifícios.

### Correção da divisão e conquista

Prova de corretude do algoritmo Skyline
Vamos demonstrar por indução no número de edifícios que o algoritmo skyline retorna corretamente a silhueta formada pelo conjunto de edifícios recebido.

**Caso base:**
- n = 0: quando a lista está vazia, o algoritmo retorna uma silhueta vazia (Silhueta()), que representa corretamente a ausência de edifícios.
- n = 1: quando existe apenas um edifício, o algoritmo chama silhuetaEdificio, que adiciona os dois pontos (e, h) e (d, 0) à silhueta. Esses pontos representam corretamente o contorno do único edifício.

**Hipótese de indução:**

Suponha que o algoritmo funcione corretamente para qualquer lista com menos de n edifícios, ou seja, que retorne a silhueta correta para esses subconjuntos.

**Passo indutivo:**

Considere uma lista com n > 1 edifícios. O algoritmo divide essa lista em dois subconjuntos, esq e dir, cada um contendo menos de n edifícios.

Pela hipótese de indução, as chamadas recursivas skyline(esq) e skyline(dir) retornam corretamente as silhuetas de seus respectivos subconjuntos.

Em seguida, o algoritmo chama unirSilhuetas(le, ld), que combina as duas silhuetas, escolhendo a maior altura em cada coordenada e eliminando pontos desnecessários.

Como as duas silhuetas recebidas estão corretas e o algoritmo de combinação preserva corretamente o contorno superior, o resultado representa a união dos edifícios dos dois subconjuntos, ou seja, a silhueta correta de todos os n edifícios.

### Complexidade de Tempo

Seja $T(n)$ o tempo de execução de `skyline` para uma entrada com $n$ edifícios, sem considerar a geração opcional do SVG:

- Os casos base ($n = 0$ e $n = 1$) executam em tempo constante, $\Theta(1)$.
- A divisão da lista por fatiamento (`edificios[:mid]` e `edificios[mid:]`) leva tempo $\Theta(n)$.
- As duas chamadas recursivas trabalham com subproblemas de tamanhos $\lfloor n/2 \rfloor$ e $\lceil n/2 \rceil$, levando, juntas, $T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil)$.
- Cada edifício gera no máximo dois pontos críticos. Portanto, as duas silhuetas recebidas pela função de combinação possuem, juntas, no máximo $2n$ pontos. Como o laço de `unirSilhuetas` avança pelo menos um dos ponteiros `i` ou `j` a cada iteração, e realiza operações de tempo constante, a combinação leva tempo $O(n)$.

Assim, a recorrência é:

$$T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + \Theta(n)$$

Como as duas partes têm tamanhos que diferem em no máximo 1, essa recorrência tem a mesma ordem assintótica de $T(n) = 2T(n/2) + \Theta(n)$. Pelo Caso 2 do Teorema Mestre, com $a = 2$, $b = 2$, expoente crítico $1$ e $f(n) = \Theta(n)$, a complexidade de tempo no pior caso é $\Theta(n \log n)$, sem considerar a geração do SVG.

$$T(n) = \Theta(n \log n)$$

### Complexidade de Espaço

- **Pilha de recursão:** como a lista de entrada é dividida ao meio a cada nível, a árvore de recursão possui profundidade $\lceil \log_2 n \rceil + 1$. Portanto, a pilha de chamadas ocupa $O(\log n)$ de espaço.
- **Estruturas auxiliares e saída:** os fatiamentos das listas e as silhuetas intermediárias ocupam, no máximo, $O(n)$ elementos simultaneamente. A silhueta final contém no máximo $2n$ pares.

Assim, considerando a pilha de recursão e as estruturas auxiliares, a complexidade de espaço é $O(n)$.

## Casos de Teste

Cada caso de teste possui um par de arquivos na pasta `testes/`: `entrada<num>.txt` e `saida_esperada<num>.txt`.

Para executar todos os testes, a partir da pasta do projeto:

```bash
python testes.py
```

Para executar um caso isolado e também gerar a imagem:

```bash
python skyline.py testes/entrada<num>.txt saida.txt imagem.svg
```

Os testes contemplam os seguintes cenários:

| Arquivo | Caso de teste | Descrição |
|---|---|---|
| `entrada.txt` | Exemplo fornecido | Conjunto de sete edifícios com diferentes alturas e sobreposições. |
| `entrada1.txt` | Entrada vazia | Nenhum edifício. |
| `entrada2.txt` | Um único edifício | Silhueta formada por apenas um edifício. |
| `entrada3.txt` | Edifícios separados | Edifícios sem sobreposição e com espaços vazios entre eles. |
| `entrada4.txt` | Sobreposição parcial | Edifícios que se sobrepõem parcialmente. |
| `entrada5.txt` | Edifício contido em outro | Um edifício inteiramente encoberto por outro. |
| `entrada6.txt` | Mesma altura | Edifícios sobrepostos com alturas iguais. |
| `entrada7.txt` | Mesmo início ou mesmo fim | Edifícios que compartilham a coordenada inicial ou final. |
| `entrada8.txt` | Começa onde outro termina | Edifícios consecutivos, sem intervalo entre eles. |
| `entrada9.txt` | Edifícios repetidos | Presença de edifícios com características idênticas. |
| `entrada10.txt` | Ordem embaralhada | Edifícios fornecidos em ordem aleatória. |
| `entrada11.txt` | Ordem decrescente | Edifícios fornecidos em ordem decrescente de posição. |

O conteúdo de `saida.txt` pode ser comparado com o de `testes/saida_esperada<num>.txt`.

O arquivo `testes.py` executa `skyline.py` para cada entrada e verifica:

- se $k$ corresponde ao número de pares e se os pares são iguais aos esperados;
- se as coordenadas $x$ estão em ordem estritamente crescente;
- se não há pares consecutivos com a mesma altura;
- se a altura do primeiro ponto é positiva e a do último é zero, quando a silhueta não é vazia.

## Uso de Ferramentas de Inteligência Artificial

Durante o desenvolvimento do trabalho, foram utilizadas ferramentas de Inteligência Artificial, como Claude, Gemini e ChatGpt, em algumas etapas:

- apoio na revisão e organização do texto deste README, a partir de ideias, explicações e rascunhos elaborados pelo grupo;
- elaboração das saídas esperadas dos casos de teste, de forma independente da implementação do algoritmo, permitindo utilizá-las como referência para a comparação dos resultados; 
- esclarecimento de dúvidas conceituais e técnicas, principalmente relacionadas à geração da imagem SVG;
- revisão e sugestões de melhorias em partes pontuais da implementação e dos testes automatizados.

As ferramentas foram utilizadas apenas como recursos auxiliares durante o desenvolvimento. Todos os integrantes do grupo estudaram e compreenderam a solução implementada, sendo responsáveis pelas decisões e pelo resultado final do trabalho.


