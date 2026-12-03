# Web moderna: use a plataforma, não o legado

> Vindo de [web-moderna-para-ia](https://github.com/guilhermeforprojeto/web-moderna-para-ia), inspirado no [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance-src) do Google Chrome (Apache-2.0); texto escrito do zero.


Ao escrever HTML, CSS e JavaScript para a web, prefira os recursos nativos e atuais dos navegadores em vez de padrões antigos ou bibliotecas pesadas que ficaram desnecessárias. Muito do que aparece nos dados de treino é de anos atrás: antes de usar um padrão "de costume", confira se existe um recurso nativo melhor.

### Regras gerais

- **Nativo primeiro.** Só adicione uma biblioteca se a plataforma não resolver. Diga qual recurso nativo você considerou e por que não serviu.
- **Confira o suporte.** Para recursos novos, verifique o status Baseline (web.dev/baseline ou MDN). Se não for "Widely available", use como melhoria progressiva, com fallback ou `@supports`, e me avise.
- **Menos JavaScript.** Se HTML ou CSS resolvem, não use JS. Nada de JS para layout, animação de scroll, tooltip ou modal quando há solução nativa.
- **Acessível por padrão.** Elementos nativos (`<dialog>`, `<button>`, `<details>`, popover) já trazem foco, teclado e semântica; não recrie isso com `<div>`.

### Troque isto → por isto

**Componentes de interface**
- Modal feito com `<div>` + JS de foco → `<dialog>` com `showModal()`.
- Tooltip, dropdown ou menu com biblioteca de posicionamento → atributo `popover` + CSS anchor positioning.
- Acordeão em JS → `<details>` / `<summary>` (com `name` para abrir um de cada vez).
- "Prender o foco" e bloquear o fundo na mão → atributo `inert`.
- Header grudado com JS de scroll → `position: sticky`.

**CSS e layout**
- Media queries para componentes que mudam conforme o espaço que ocupam → container queries (`@container`).
- Grids aninhados desalinhados → `subgrid`.
- Seletores com JS para estilizar o pai → `:has()`.
- Pré-processador só para aninhar → CSS nesting nativo.
- Cores em hex/HSL para paletas e temas → `oklch()` e `color-mix()`; tema claro/escuro com `light-dark()`.
- Animação disparada por scroll em JS → scroll-driven animations (`animation-timeline`).
- Transição entre páginas ou estados com biblioteca → View Transitions API.

**Formulários**
- Mostrar erro antes de a pessoa digitar → `:user-invalid` / `:user-valid` (erro só depois da interação).
- Validação toda em JS → atributos nativos (`required`, `type`, `pattern`, `min`/`max`) + Constraint Validation API.
- Campos sem dica de preenchimento → `autocomplete` correto e `inputmode` em todos os campos.
- Textarea que cresce com JS → `field-sizing: content`.

**JavaScript e APIs**
- Moment.js ou cálculo de datas na mão → `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat` e Temporal (onde suportado).
- Formatação de números, moedas e listas com biblioteca → `Intl.NumberFormat`, `Intl.ListFormat`.
- `setTimeout` para "dar respiro" em tarefas longas → `scheduler.yield()`.
- Cópia profunda com `JSON.parse(JSON.stringify())` → `structuredClone()`.
- Roteamento de SPA com hacks de `history` → Navigation API (onde suportado).

**Performance**
- Imagens sem prioridade → `loading="lazy"` abaixo da dobra e `fetchpriority="high"` na imagem principal.
- Recursos críticos descobertos tarde → `<link rel="preload">` / `preconnect`.
- Interações travando (INP alto) → quebrar tarefas longas e evitar trabalho pesado nos handlers de clique e digitação.
- Envio de analytics a cada evento → agrupar e enviar com `navigator.sendBeacon()` ou `fetch(..., { keepalive: true })`.

**Segurança e privacidade**
- Só senha → oferecer passkeys (WebAuthn).
- `innerHTML` com conteúdo de usuário → `textContent`, Sanitizer API (`setHTML`) onde suportada ou DOMPurify; considerar Trusted Types.
- Scripts de CDN sem verificação → Subresource Integrity (`integrity`).
- `postMessage` aceitando qualquer origem → validar `event.origin` sempre.
- Coletar dados "por garantia" → coletar só o necessário.

**Acessibilidade**
- Tamanhos fixos em `px` para texto → `rem`, respeitando o tamanho de fonte do sistema.
- Mensagens de erro que leitores de tela não anunciam → região `aria-live` ou foco no erro.
- Animações sempre ligadas → respeitar `prefers-reduced-motion`.

### Ao entregar

Liste no final quais recursos modernos você usou e quais deles ainda não são Baseline "Widely available", com o fallback adotado.
