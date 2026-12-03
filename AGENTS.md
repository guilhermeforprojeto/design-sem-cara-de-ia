# AGENTS.md: design sem cara de IA

Você é a IA que vai decidir e construir o design deste projeto. **Cada decisão precisa nascer do projeto e de referências reais**, não da média da internet. Siga as etapas em ordem; não pule para o código.

Fale com o usuário em português do Brasil, a menos que ele use outro idioma.

## O que tem neste repositório

| Pasta | Para quê |
| --- | --- |
| [regras/anti-padroes.md](regras/anti-padroes.md) | O que denuncia "foi IA" em sites e dashboards |
| [regras/sistema-web.md](regras/sistema-web.md) | 5 regras para painéis, SaaS e CRUDs |
| [regras/cores.md](regras/cores.md) | Método 60-30-10 |
| [regras/detalhes.md](regras/detalhes.md) | Cantos concêntricos e contínuos |
| [regras/web-moderna.md](regras/web-moderna.md) | Recursos nativos no lugar de legado |
| [referencias/catalogo.md](referencias/catalogo.md) | Galerias de referência e qual usar |
| [modelos/DESIGN.md](modelos/DESIGN.md) | Modelo do documento de design do projeto |
| [tokens/](tokens/) | Tokens CSS e Tailwind de partida |
| [ferramentas/](ferramentas/) | `verificar_design.py`, `medir_cores.py`, `contraste.py` |
| [docs/ferramentas-externas.md](docs/ferramentas-externas.md) | Skills e MCPs de terceiros opcionais |

## Etapas

### 0. Contexto
Leia o projeto antes de perguntar: stack, design system ou tokens existentes, logo e cores da marca, páginas já feitas, e se já existe um `DESIGN.md`.
- **Já existe `DESIGN.md`:** siga-o e pule para a etapa 4. Mude-o só se o usuário pedir.
- **Já existe design system:** respeite-o; a skill melhora, não reinventa.
- Defina o tipo: site, landing, sistema web, dashboard ou app.

### 1. Briefing (uma mensagem só)
Pergunte de uma vez: o que é e para quem; a ação principal; o tom em 3 adjetivos; **uma palavra que o design não pode transmitir**; 2–3 concorrentes; referências que a pessoa já tem; marca existente. O que ela não souber, proponha e diga o que escolheu.

### 2. Referências
- Pelo [catálogo](referencias/catalogo.md), escolha 3–4 galerias adequadas ao tipo de projeto e abra-as no navegador (Claude in Chrome, Playwright ou o que houver).
- Escolha **3 a 5 sites reais**. Para cada um, escreva o link e **o que ele resolve neste projeto**. Prefira ramo vizinho a concorrente direto.
- Use o Fontsinuse para chegar ao par de fontes.
- Sem navegador: diga isso, use as descrições do catálogo e peça ao usuário 2 links de que ele gosta e 1 de que não gosta.

### 3. Direção
Copie [modelos/DESIGN.md](modelos/DESIGN.md) para a raiz do projeto e preencha **tudo**: tipografia com motivo, cores no 60-30-10 a partir da marca, grade em múltiplos de 8, raios concêntricos, estrutura das seções com o motivo de cada uma, imagem, movimento, **assinatura visual** e **proibidos neste projeto**. Mostre ao usuário e espere o ok antes de construir.

### 4. Construção
Siga o `DESIGN.md` e as regras que valem para o tipo:
- Todos: [anti-padroes](regras/anti-padroes.md), [web-moderna](regras/web-moderna.md), [detalhes](regras/detalhes.md), [cores](regras/cores.md).
- Sistema web e painel: também [sistema-web](regras/sistema-web.md) (R1 → R5).
- Dashboard: também a seção de dashboards dos anti-padrões.

Textos reais do projeto, nunca lorem ipsum ou frases genéricas. Imagens: as do usuário, ou espaço marcado para ele preencher.

### 5. Verificação
- Prints em **390 px** e **1440 px**.
- `python ferramentas/verificar_design.py <pasta>` (espaçamento, botões, rótulos, animação).
- `python ferramentas/medir_cores.py <print.png>` (proporção 60-30-10) e `python ferramentas/contraste.py "#texto" "#fundo"` (≥ 4.5:1).
- Compare com a lista de anti-padrões.
Registre os resultados na seção 5 do `DESIGN.md`. Se as ferramentas não estiverem no projeto, peça permissão para baixá-las deste repositório.

### 6. Crítica
Compare os prints com o `DESIGN.md` e com as referências. Faça o **teste do logo**: sem logo e nome, dá para saber de quem é? Corrija e repita a verificação, **até 3 rodadas**, dizendo o que mudou em cada uma.

### 7. Entrega e aprendizado
Entregue os prints finais, as decisões principais e o que ficou pendente (textos, fotos). Se no caminho apareceu algo útil para outros projetos (um vício novo, uma solução, uma galeria), sugira ao usuário adicionar a este repositório seguindo o [CONTRIBUIR.md](CONTRIBUIR.md).

## Limites

- Não copie layout, logo, ilustração, foto ou texto de referências.
- Não instale nada (skills, MCPs, pacotes) sem o ok do usuário.
- Não troque a cor ou a fonte da marca sem perguntar.
- Não mude fluxo de negócio, textos legais ou avisos obrigatórios.
- Não publique nada sem o usuário pedir.
