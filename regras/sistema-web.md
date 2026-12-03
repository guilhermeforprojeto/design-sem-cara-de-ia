# Sistemas web: as 5 regras

> Vindo de [design-para-sistema-web](https://github.com/guilhermeforprojeto/design-para-sistema-web). Vale para painéis, SaaS, CRUDs e áreas logadas. O verificador citado está em [../ferramentas/verificar_design.py](../ferramentas/verificar_design.py).


Cada regra tem o que fazer, o erro comum e o que o verificador (`ferramentas/verificar_design.py`) consegue apontar sozinho.

---

## R1. Menos design possível (anti-poluição)

**Faça**

- **Uma ação principal por tela ou bloco.** Ela é o único botão com a cor de destaque.
- **Progressive disclosure:** ações secundárias ficam num menu ("Mais ações" ou ⋯) ou numa **barra contextual** que só aparece quando o usuário seleciona itens.
- Ações de cada linha de uma lista aparecem no hover/foco da linha ou num menu ⋯ da linha.
- Uma superfície por nível: card dentro de card com borda vira um card só, com espaçamento separando as partes.
- Texto de ajuda com mais de 2 linhas vira link ("Como importar"), tooltip ou some.
- Elemento decorativo sem função (faixa colorida, ícone enfeite, gradiente) sai.

**Erro comum**

```html
<!-- 6 botões coloridos com o mesmo peso -->
<button class="btn-primary azul">Adicionar…</button>
<button class="btn-primary verde">Importar…</button>
<button class="btn-primary roxo">Exportar…</button>
...
```

**Certo**

```html
<button class="btn btn-sutil" aria-haspopup="true">Mais ações</button>
<button class="btn btn-principal">Importar CSV</button>
<!-- Unir duplicados, Exportar, Excluir: na barra que aparece ao selecionar -->
```

**Nunca esconda** o que a pessoa precisa para concluir a tarefa nem textos obrigatórios (termos, avisos de cobrança, consentimento LGPD).

**Verificador:** avisa quando mais de 3 elementos usam a mesma classe de destaque (`btn-primary`, `bg-primary`…) no mesmo arquivo.

---

## R2. Cores 60-30-10

| Papel | Área | Onde |
| --- | --- | --- |
| Neutra | 60% | Fundo da página |
| Secundária | 30% | Cards, sidebar, cabeçalhos de tabela, divisórias sutis |
| Destaque | 10% | **Só** o botão de ação principal e estados ativos (aba atual, item selecionado, foco) |

- Cores de estado (erro, aviso, sucesso) só onde o estado existe. "Excluir" é texto vermelho, não um botão vermelho cheio ao lado dos outros.
- Em interface clara, neutra e secundária costumam ser dois tons muito próximos (fundo `#f7f7f5`, cards `#ffffff`): a separação vem da superfície, não de uma cor forte.
- Contraste: texto normal ≥ 4.5:1.

**Verificador:** não mede cor em código. Tire um print e use o `ferramentas/medir_cores.py` e `ferramentas/contraste.py` deste repositório, e [cores.md](cores.md).

---

## R3. Espaçamento e hierarquia

- Margens, paddings e gaps em **múltiplos de 8px**: 8, 16, 24, 32, 40, 48, 64.
- Exceções: `0`; `4px` para ajuste fino dentro de componentes pequenos (ícone ao lado de texto, badge); bordas e linhas de 1–2px.
- Alvo de clique com pelo menos 40px de altura.
- **Hierarquia sem caixas:** título maior e mais pesado, informação principal em peso médio, secundária em cor mais suave. Borda e fundo colorido são o último recurso, não o primeiro.

| Nível | Exemplo de token |
| --- | --- |
| Título da página | 28px, peso 650 |
| Título de seção | 20px, peso 650 |
| Conteúdo principal | 15px, peso 500 |
| Conteúdo secundário | 15px, peso 400, cor suave |
| Rótulo pequeno | 13px, peso 500, cor suave |

**Verificador:** aponta `margin`/`padding`/`gap` em px fora da grade, classes Tailwind de passo ímpar (`p-3`, `gap-5`, `mt-7`) e valores arbitrários (`p-[13px]`).

---

## R4. Rótulos curtos (microcopy)

- **1 a 3 palavras, verbo primeiro:** "Importar CSV", "Unir duplicados", "Salvar", "Novo cliente".
- Ação destrutiva diz o que destrói: "Excluir cliente", não "Confirmar" ou "OK".
- Sem "Clique aqui", sem frases, sem ponto final.
- O contexto fica no título da tela ou do modal, não no botão.

| Antes | Depois |
| --- | --- |
| Clique aqui para importar seu arquivo CSV | Importar CSV |
| Adicionar novo cliente ao sistema | Novo cliente |
| Unir clientes duplicados selecionados | Unir duplicados |
| Exportar todos os clientes | Exportar |

**Verificador:** aponta `<button>` com texto fixo de mais de 3 palavras ou com "clique aqui". Textos vindos de tradução (`{t("...")}`) não são checados.

---

## R5. Animações e fluidez

- **150 a 250ms, `ease-out`**, em: troca de abas, abertura de menus e modais, aparecimento de barras, hover e foco.
- Anime só `opacity`, `transform` e cor. Nunca `width`, `height`, `top`, `left`, `margin`, `padding` nem `all`.
- `prefers-reduced-motion: reduce` deixa tudo praticamente instantâneo.
- Sem animação em loop decorativa; loop só para indicar carregamento.

```css
.menu-lista { opacity: 0; transform: translateY(-4px);
              transition: opacity 200ms ease-out, transform 200ms ease-out; }
.menu.aberto .menu-lista { opacity: 1; transform: none; }

@media (prefers-reduced-motion: reduce) {
  * { transition-duration: 1ms !important; animation-duration: 1ms !important; }
}
```

**Verificador:** aponta duração fora de 150–250ms, `duration-*` do Tailwind fora de 150/200/250, transição em propriedades de layout ou `all`, animação `infinite`/`animate-pulse` e projeto com transições mas sem `prefers-reduced-motion`.

---

## Ordem de aplicação

R1 → R2 → R3 → R4 → R5. Cortar e agrupar primeiro evita estilizar, espaçar e animar o que vai sumir.
