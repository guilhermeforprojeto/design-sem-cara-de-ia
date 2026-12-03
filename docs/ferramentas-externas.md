# Ferramentas externas (opcionais)

Este repositório não redistribui nenhuma delas: só indica quando usar. Instale apenas com o ok do usuário. Antes de instalar uma skill nova, vale escanear com o SkillSpector (veja [kit-economia-de-tokens](https://github.com/guilhermeforprojeto/kit-economia-de-tokens)).

| Ferramenta | Para quê | Instalação (Claude Code) |
| --- | --- | --- |
| [Skills do Emil Kowalski](https://emilkowal.ski/ui/agents-with-taste) | Animação, easing e acabamento de componentes | `npx skills add emilkowalski/skill` |
| [Impeccable](https://github.com/pbakaus/impeccable) (Paul Bakaus) | Tipografia, cor, layout e anti-padrões; comandos `/audit`, `/critique`, `/polish` | `npx skills add pbakaus/impeccable` |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Direção estética e variação de layout | `npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend` |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Abrir o site e tirar prints em 390 e 1440 px | `claude mcp add --scope user playwright -- npx @playwright/mcp@latest` |
| [Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) | Ler frames, variáveis e componentes do Figma | `claude mcp add --scope user --transport http figma https://mcp.figma.com/mcp` (depois `/mcp` → figma → Authenticate) |

Comandos vindos de [claude-web-designer](https://github.com/guilhermeforprojeto/claude-web-designer), conferidos em 2026-11-22. Se algum mudar, vale o que está no repositório de cada autor.

**Para ver as galerias do catálogo**, a IA precisa de um navegador: Playwright MCP, Claude in Chrome ou o navegador do próprio agente.
