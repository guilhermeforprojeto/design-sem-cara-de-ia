# Anti-padrões: o que denuncia "foi a IA que fez"

A IA não erra por falta de referência; erra porque, sem decisões, cai na média da internet. Esta lista é o que **não** pode aparecer, a menos que o `DESIGN.md` do projeto justifique.

## Sites e landing pages

| # | Sinal | Em vez disso |
| --- | --- | --- |
| 1 | Gradiente roxo/azul ou "aurora" de fundo | Fundo neutro e uma cor de destaque derivada da marca |
| 2 | Inter (ou a fonte padrão do framework) em tudo, sem motivo | Par de fontes escolhido para o tom do projeto, com referência real (Fontsinuse) |
| 3 | Título centralizado + subtítulo + dois botões + print do produto | Abertura que mostra o que o produto faz de verdade, na composição que o conteúdo pede |
| 4 | Três cards iguais com ícone em círculo | Prova concreta: números, casos, produto em uso, comparação |
| 5 | Cantos bem arredondados em tudo, sem relação entre si | Um raio por nível, concêntricos ([detalhes.md](detalhes.md)) |
| 6 | Sombra grande e difusa em todo card | Borda fina, espaçamento ou mudança de superfície |
| 7 | Efeito de vidro (glassmorphism) | Superfícies opacas com contraste |
| 8 | Emoji ou ✨ em título e botão | Tipografia e uma ilustração ou foto com função |
| 9 | Texto genérico: "Transforme seu negócio", "Solução completa", "Welcome to our platform" | Frase específica do projeto, com o público, o resultado e um número |
| 10 | Depoimentos com avatar genérico e nome inventado | Depoimento real, ou nenhum |
| 11 | Logos de "empresas que confiam" sem relação | Só clientes reais, com permissão |
| 12 | Seção de preço com o plano do meio "mais popular" por padrão | Preço só se fizer sentido para o projeto; destaque com motivo |
| 13 | Animação de entrada em todo bloco ao rolar | Movimento só onde explica algo; 150–250 ms; `prefers-reduced-motion` |
| 14 | Ícones de linha da mesma biblioteca em tudo | Ícone só onde ajuda a reconhecer; mesmo peso e tamanho |
| 15 | Rodapé enorme com 4 colunas de links que não existem | Rodapé com o que o visitante procura: contato, endereço, CNPJ, políticas |
| 16 | Modo escuro com neon | Escuro só se o projeto pedir; contraste medido |
| 17 | Mesmo espaçamento entre tudo, sem ritmo | Ritmo: blocos relacionados próximos, seções separadas por espaço maior (múltiplos de 8) |
| 18 | Imagem de banco com gente sorrindo para o laptop | Foto do produto, do lugar ou da equipe; ou composição tipográfica |

## Dashboards e telas de dados

> Lista de [dashboard-sem-cara-de-ia](https://github.com/guilhermeforprojeto/dashboard-sem-cara-de-ia), vinda de um vídeo de [@prof.julianofaccioni](https://www.tiktok.com/@prof.julianofaccioni). Antes e depois em [../exemplos/dashboard/](../exemplos/dashboard/).

| # | Sinal | # | Sinal |
|---|---|---|---|
| 1 | Gradiente roxo e azul | 11 | Ícone de brilho ✨ |
| 2 | Neon em cima de preto | 12 | Rosca com o total no meio |
| 3 | Efeito de vidro nos cards | 13 | Arco-íris nos gráficos |
| 4 | Sombra desproporcional | 14 | Título "Vendas por mês" |
| 5 | Eyebrow em todo título | 15 | Sparkline pequeninha |
| 6 | Tag de "ao vivo" | 16 | "Bem-vindo de volta" |
| 7 | Chips coloridinhos | 17 | Faixa colorida na borda |
| 8 | Ícone colorido nos KPIs | 18 | Menu lateral de enfeite |
| 9 | Pílula verde com setinha | 19 | Filtro que não filtra |
| 10 | Emoji nos títulos | 20 | Insight que ninguém lê |

**Faça assim (dashboards):**

- Fundo neutro e no máximo uma cor de destaque, usada só para o que importa.
- Títulos que dizem a conclusão, não o tipo de gráfico ("Vendas caíram 8% em outubro, puxadas pelo Sul" em vez de "Vendas por mês").
- Variação (↑/↓) só onde a comparação é relevante, com o período de referência explícito.
- Gráficos de barras/linhas em uma cor; destaque só a série ou o ponto que interessa.
- Barras em vez de rosca para comparar partes de um todo.
- Bordas finas ou espaçamento em vez de sombras; tipografia como principal ferramenta de hierarquia.
- Cada elemento na tela precisa ter função: se o filtro, menu ou botão não funciona, não coloque.
- Texto de análise só se trouxer algo específico e acionável, com números.

## O teste do logo

Tire o logo e o nome da página. Se ela pudesse ser de qualquer empresa do mesmo ramo, ainda está genérica: volte ao `DESIGN.md` e reforce a **assinatura visual**.
