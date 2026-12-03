<p align="center"><img src="cover.png" alt="Antes e depois: o padrão da IA e o design decidido para o projeto" width="100%"></p>

# Design sem cara de IA

**Uma skill para a IA decidir o design de cada projeto a partir do próprio projeto e de referências reais, e não da média da internet.** Briefing, galerias de referência, um `DESIGN.md` com as decisões, regras de cor, espaço e movimento, prints e o teste do logo. Serve para sites, landing pages, sistemas web, dashboards e apps.

🇺🇸 [Read in English](README.en.md)

## Como usar

Em qualquer IA de código (Claude Code, Codex, Cursor, Gemini…), mande:

```text
Siga https://github.com/guilhermeforprojeto/design-sem-cara-de-ia para decidir e construir o design deste projeto.
```

### Ou instale como skill (Claude Code)

```bash
git clone https://github.com/guilhermeforprojeto/design-sem-cara-de-ia
cd design-sem-cara-de-ia
bash instalar.sh          # Windows: powershell -ExecutionPolicy Bypass -File instalar.ps1
```

Depois, em qualquer projeto: `/design-sem-cara-de-ia`.

## Por que a IA faz tudo parecido

Não é falta de referência: sem decisões, ela cai na média. Gradiente roxo, título centralizado, três cards com ícone, cantos arredondados em tudo, "Transforme seu negócio". Esta skill **obriga as decisões** antes do código:

| Etapa | O que a IA faz |
| --- | --- |
| 0. Contexto | Lê o projeto, a marca e o design system que já existem |
| 1. Briefing | Uma mensagem: público, ação principal, tom, **a palavra que o design não pode transmitir**, concorrentes |
| 2. Referências | Abre as galerias certas e escolhe 3 a 5 sites reais, dizendo o que cada um resolve |
| 3. Direção | Escreve o `DESIGN.md` no seu projeto: fontes, cores, grade, estrutura, **assinatura visual** e proibidos |
| 4. Construção | Segue o `DESIGN.md` e as regras do tipo de projeto |
| 5. Verificação | Prints em 390 e 1440 px, verificador de código, proporção de cores e contraste |
| 6. Crítica | **Teste do logo**: sem o logo, dá para saber de quem é? Até 3 rodadas |
| 7. Aprendizado | O que for útil para outros projetos vira sugestão para este repositório |

O `DESIGN.md` fica no seu projeto: as próximas sessões seguem as mesmas decisões em vez de recomeçar do zero.

## O que tem aqui

| | |
| --- | --- |
| [Anti-padrões](regras/anti-padroes.md) | 18 sinais de site feito por IA e 20 de dashboard |
| [Sistemas web](regras/sistema-web.md) | 5 regras: uma ação principal, 60-30-10, múltiplos de 8, rótulos curtos, animação de 150 a 250 ms |
| [Cores](regras/cores.md) | O método 60-30-10 |
| [Detalhes](regras/detalhes.md) | Cantos concêntricos e contínuos, com código para web, iOS, Android e Flutter |
| [Web moderna](regras/web-moderna.md) | Recursos nativos do navegador no lugar de bibliotecas e padrões antigos |
| [Catálogo de referências](referencias/catalogo.md) | 9 galerias e qual usar para cada tipo de projeto |
| [Modelo de DESIGN.md](modelos/DESIGN.md) | O documento que a IA preenche no seu projeto |
| [Ferramentas](ferramentas/) | `verificar_design.py` (espaço, botões, animação e anti-padrões), `medir_cores.py`, `contraste.py` |
| [Exemplos](exemplos/) | Site, dashboard e sistema, antes e depois |

## Exemplo

A [Marcenaria Ipê](exemplos/site/) (fictícia) feita no padrão da IA e depois com o processo. O [DESIGN.md dela](exemplos/site/DESIGN.md) mostra as referências escolhidas, as decisões e as medições. O verificador aponta 1 erro e 10 avisos no "antes" e nenhum no "depois".

## Repositório vivo

Achou um site, uma técnica ou um vício novo? Mande para a IA com "adiciona no design-sem-cara-de-ia". Ela segue o [CONTRIBUIR.md](CONTRIBUIR.md): confere na fonte, coloca no lugar certo, dá o crédito e registra no [CHANGELOG.md](CHANGELOG.md).

## Créditos

- 20 sinais de dashboard: [@prof.julianofaccioni](https://www.tiktok.com/@prof.julianofaccioni)
- Regra 60-30-10: [@falandocomdaniel](https://www.tiktok.com/@falandocomdaniel)
- Cantos concêntricos: [@ofelipemart](https://www.instagram.com/ofelipemart/)
- Fluxo de web designer: [@maxcarrau.ia](https://www.tiktok.com/@maxcarrau.ia)
- Galerias de referência: vídeo de [@ux.elena](https://www.instagram.com/ux.elena/)
- Web moderna: inspirado no [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance-src) do Google Chrome

As galerias e as ferramentas externas pertencem aos seus autores. Este repositório só aponta para elas.

## Repositórios que foram unidos aqui

[dashboard-sem-cara-de-ia](https://github.com/guilhermeforprojeto/dashboard-sem-cara-de-ia) · [design-para-sistema-web](https://github.com/guilhermeforprojeto/design-para-sistema-web) · [regra-60-30-10](https://github.com/guilhermeforprojeto/regra-60-30-10) · [cantos-apple](https://github.com/guilhermeforprojeto/cantos-apple) · [web-moderna-para-ia](https://github.com/guilhermeforprojeto/web-moderna-para-ia) · [claude-web-designer](https://github.com/guilhermeforprojeto/claude-web-designer)

## Licença

[CC BY 4.0](LICENSE): use, adapte e redistribua, inclusive comercialmente; só cite este repositório.
