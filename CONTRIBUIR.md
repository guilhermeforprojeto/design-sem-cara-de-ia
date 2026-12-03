# Como este repositório cresce

Este é o repositório **vivo** de design da série. Achou algo bom (vídeo, site, técnica, ferramenta)? Mande para a IA:

```text
Adiciona isso no design-sem-cara-de-ia seguindo o CONTRIBUIR.md: <link ou descrição>
```

## Onde cada coisa entra

| Achado | Arquivo | Formato |
| --- | --- | --- |
| Galeria ou site de referência | [referencias/catalogo.md](referencias/catalogo.md) | Nome, link, o que tem, o que extrair, tipo de projeto |
| Vício de "cara de IA" | [regras/anti-padroes.md](regras/anti-padroes.md) | Sinal + "em vez disso" |
| Regra ou técnica (cor, tipografia, espaço, movimento, forma) | `regras/` (arquivo do tema, ou um novo) | Faça / erro comum / certo |
| Ferramenta que mede algo | [ferramentas/](ferramentas/) | Script sem dependência pesada, com "Uso:" no topo |
| Skill ou MCP de terceiros | [docs/ferramentas-externas.md](docs/ferramentas-externas.md) | Só o link e o comando; nunca copiar o conteúdo |
| Exemplo antes/depois | [exemplos/](exemplos/) | HTML + prints |

## Regras

1. **Conferir na fonte.** Abrir o link original antes de escrever. Nada de memória.
2. **Crédito sempre.** Quem mostrou a ideia (perfil do vídeo, autor do site) entra no texto.
3. **Escrever com as próprias palavras.** Não copiar textos, imagens ou código de terceiros sem licença.
4. **Um lugar por coisa.** Se já existe algo parecido, melhore o que existe.
5. **Registrar no [CHANGELOG.md](CHANGELOG.md)** com a data.
6. Se a skill precisar mudar de comportamento, atualize também o [AGENTS.md](AGENTS.md) e o [SKILL.md](skills/design-sem-cara-de-ia/SKILL.md).

## Atualizar a skill instalada

```bash
cd design-sem-cara-de-ia && git pull && bash instalar.sh
```
