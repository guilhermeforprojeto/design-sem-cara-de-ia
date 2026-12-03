# DESIGN.md: Marcenaria Ipê (exemplo fictício)

> Exemplo do processo da skill [design-sem-cara-de-ia](../../AGENTS.md). Empresa, endereço e números são fictícios. Resultado: [depois.html](depois.html) · ponto de partida "padrão da IA": [antes.html](antes.html).

## 1. Briefing

| Pergunta | Resposta |
| --- | --- |
| O que é | Marcenaria de móveis sob medida em madeira maciça, oficina própria em Curitiba |
| Para quem | Casais e famílias reformando ou mobiliando casa; arquitetos que indicam |
| Ação principal | Pedir orçamento pelo WhatsApp |
| Tom em 3 adjetivos | Preciso, artesanal, direto |
| Palavra que o design **não** pode transmitir | "Loja de móveis planejados" (MDF, catálogo, promoção) |
| Concorrentes | Lojas de planejados e marcenarias com site de template |
| Marca existente | Só o nome; sem logo, cores livres |
| Tipo de projeto | Site institucional de uma página |

## 2. Referências escolhidas

| Site | Galeria | O que resolve neste projeto |
| --- | --- | --- |
| [Établissements](https://etablissements.studio/) | Siteinspire (busca "furniture") | Estúdio de identidade para marcas tradicionais: uma imagem grande e, abaixo, a lista de projetos em texto simples. Daqui veio a **lista de projetos em texto**, que funciona mesmo antes de existirem boas fotos |
| [T/ABLE](https://www.t-able.org/en) | Siteinspire (mesma busca) | Plataforma de cultura alimentar com episódios **numerados**. Daqui veio a numeração 01, 02, 03 dos projetos |
| Nodes 27 | Fontsinuse | Combina a serifada **Tinos** com uma grotesca. Daqui veio o par: Tinos nos títulos e DM Sans no texto (grotesca gratuita no lugar da Neue Haas) |

Anti-referência: sites de móveis planejados com banner de promoção, foto de banco e "projeto 3D grátis".

> Nota honesta: neste exemplo as referências foram escolhidas lendo as galerias como texto (o ambiente não tinha navegador com imagens). Num projeto real, a IA deve **ver** os sites no navegador antes de escolher.

## 3. Direção

**Tipografia**
- Títulos: Tinos, serifada clássica e sóbria, para "preciso e artesanal" sem cair no rústico.
- Texto: DM Sans, grotesca limpa e legível.
- Escala: 64 / 40 / 28 / 20 / 17 / 15 / 14 (no celular, 44 / 32).

**Cores (60-30-10)**

| Papel | Cor | Onde |
| --- | --- | --- |
| Principal | `#F3EEE6` linho | Fundo |
| Secundária | `#2B2420` nogueira | Texto, faixa das etapas, régua |
| Destaque | `#A8471F` terracota queimada | Só: botão "Pedir orçamento" e a expressão "madeira maciça" |
| Texto suave | `#6B5E55` | Descrições e rótulos |

**Grade e espaçamento:** largura máxima de 1200 px; escala 8 / 16 / 24 / 32 / 40 / 48 / 64 / 96.

**Forma:** raio de 4 px só nos botões. O resto é reto, como peça de marcenaria.

**Estrutura:**
1. Abertura com a promessa e uma **ficha técnica** (prazo, visita, garantia, madeiras), porque é o que se pergunta primeiro.
2. Projetos numerados com **medidas reais**: prova de que é sob medida.
3. Etapas com o dia de cada uma: tira a ansiedade sobre o prazo.
4. Tabela das madeiras: ajuda a escolher.
5. Contato com endereço e horário.

Sem depoimentos inventados e sem "por que escolher a gente".

**Imagem:** nenhuma foto de banco. As fotos reais dos projetos entram na lista de projetos quando o cliente enviar.

**Movimento:** só a cor do botão no hover (200 ms ease-out); quase instantâneo com `prefers-reduced-motion`.

**Assinatura visual:** a **régua de marceneiro** (marcações a cada 8 px e a cada 80 px) separando as seções, junto com as medidas em largura × altura × profundidade.

## 4. Proibidos neste projeto

- Gradiente, vidro, sombra grande, emoji
- Foto de banco com gente sorrindo
- "Qualidade premium", "soluções completas", "transforme seu espaço"
- Selo de promoção e "projeto 3D grátis" (é linguagem de loja de planejados)
- Cantos arredondados em cards

## 5. Verificação

| Checagem | Resultado | Data |
| --- | --- | --- |
| Prints 390 e 1440 px | [depois-390.png](depois-390.png), [depois-1440.png](depois-1440.png): nada cortado; no celular a lista de projetos empilha medidas e madeira | 2026-12-03 |
| `verificar_design.py depois.html` | 0 erros, 0 avisos (o `antes.html` tem 1 erro e 10 avisos) | 2026-12-03 |
| `medir_cores.py depois-1440.png` | Principal ~78%, secundária ~14%, destaque abaixo de 5%. O destaque baixo é consciente: só o botão e uma expressão do título | 2026-12-03 |
| `contraste.py` | Texto `#2B2420` sobre o fundo: 13.22:1 · texto suave: 5.42:1 · branco no botão: 5.86:1 · texto suave claro na faixa escura: 8.14:1 | 2026-12-03 |
| Teste do logo | Sem o nome, a régua, as medidas e a ficha técnica ainda dizem "marcenaria que faz sob medida" | 2026-12-03 |

## 6. Histórico de decisões

| Data | Decisão | Motivo |
| --- | --- | --- |
| 2026-12-03 | Lista de projetos em texto em vez de galeria de fotos | Ainda não há fotos boas; medidas provam o "sob medida" melhor que foto genérica |
