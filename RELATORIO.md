# Relatório

> [!CAUTION]
>
> - Você <ins>**não**</ins> **pode utilizar ferramentas de IA para escrever este relatório**.

## Identificação

- **Nome**: Stefano Fiorioli Dahmer
- **Cartão UFRGS:** 590515

## Dados utilizados

1. **Dataset 1 — Gapminder (recorte de Jennifer Bryan)**: https://github.com/jennybc/gapminder (fonte original: https://www.gapminder.org/data/; acessado via pacote Python https://pypi.org/project/gapminder/)
    * **Descrição curta**: Painel com 142 países observados a cada 5 anos entre 1952 e 2007 (1.704 linhas). Para cada país e ano tem os dados: continente, população, expectativa de vida ao nascer (`lifeExp`, em anos) e PIB per capita (`gdpPercap`, em dólares ajustados pela inflação e pela paridade do poder de compra).

## Código-fonte da visualização

- **Arquivo principal**: [`plot.py`](plot.py). Para executar: `pip install gapminder pandas matplotlib` e depois `python plot.py`.
- **Arquivos complementares (se houver)**:  [`plot.ipynb`](plot.ipynb).

## Imagem da visualização gerada

Visualização estática, gerada pelo `plot.py` (também disponível em vetor: [`vis-gapminder.svg`](vis-gapminder.svg)).

![Visualização resultante](vis-gapminder.png)

## Descrição da visualização

### Legenda (*caption*)

Gráfico de trajetórias (*connected scatterplot*) que mostra como cada país se moveu entre 1952 e 2007. O eixo horizontal mostra o PIB per capita em escala logarítmica, e o eixo vertical mostra a expectativa de vida. Cada linha liga os 12 pontos de um país, um a cada 5 anos. Andar para a direita significa ficar mais rico, e subir significa viver mais. Os 137 países sem destaque aparecem em cinza claro, só como contexto. A linha preta tracejada é a mediana mundial de cada ano, que vai de 1952 (US$ 1.968 e 45 anos) a 2007 (US$ 6.124 e 72 anos). Cinco países do sul da África (Botsuana, África do Sul, Zimbábue, Essuatíni e Lesoto) estão destacados no gráfico. Nessas linhas, a seta no fim mostra o sentido do tempo e o círculo marca a posição em 1987. A anotação em vermelho tem os números de Botsuana entre 1987 e 2002.

### Conclusão demonstrada pela visualização

No resto do mundo, as trajetórias sobem para a direita: PIB e expectativa de vida crescem juntos, como mediana mundial mostra, mas cinco países do sul da África quebram esse padrão. Depois do pico dre 1987, todas as trajetórias despencam praticalmente na vertical, e a renda não influencia muito. Até 2002, a expectativa de vida caiu cerca de 22 anos no Zimbábue, 17 em Botsuana, 14 em Essuatíni, 13 no Lesoto e 7 na África do Sul. Na mesmoa epoca, o PIB per capita ficou praticamente estável no Zimbábue e na África do Sul e cresceu nos outros três países. Botsuana é o caso mais forte, ele ficou 1,8× mais rica e ainda assim perdeu 17 anos de expectativa de vida. Então, o crescimento econômico não garante ganhos em saúde. Essa queda se liga na mesma época dao a epidemia de HIV na região, um choque que a renda sozinha não conseguiu compensar. Só por volta de 2007 algumas trajetórias voltam a subir de novo
