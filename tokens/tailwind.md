# Tokens no Tailwind

O Tailwind conta espaçamento em passos de 4px (`p-1` = 4px, `p-2` = 8px). Para seguir a grade de 8, use **só passos pares**: `p-2` (8), `p-4` (16), `p-6` (24), `p-8` (32), `p-10` (40), `p-12` (48), `p-16` (64). `p-1` (4px) só para ajuste fino dentro de componentes pequenos. O verificador aponta passos ímpares (`p-3`, `gap-5`, `mt-7`).

## Tailwind v4 (CSS)

```css
@import "tailwindcss";

@theme {
  --color-principal: #f7f7f5;
  --color-secundaria: #ffffff;
  --color-divisoria: #e6e6e1;
  --color-destaque: #2f5bea;
  --color-texto: #1c1c1e;
  --color-texto-suave: #6b6b70;
}
```

Uso: `bg-principal`, `bg-secundaria`, `border-divisoria`, `bg-destaque text-white` (só no botão principal).

## Tailwind v3 (`tailwind.config.js`)

```js
module.exports = {
  theme: {
    extend: {
      colors: {
        principal: "#f7f7f5",
        secundaria: "#ffffff",
        divisoria: "#e6e6e1",
        destaque: "#2f5bea",
        texto: "#1c1c1e",
        "texto-suave": "#6b6b70",
      },
    },
  },
};
```

## Movimento

```html
<button class="transition-colors duration-200 ease-out motion-reduce:transition-none">Salvar</button>
<div class="transition-opacity duration-150 ease-out motion-reduce:transition-none">…</div>
```

Use só `duration-150`, `duration-200` ou `duration-250`. No v4, `duration-250` funciona direto (o número vira milissegundos). No v3 ele não existe por padrão: adicione `theme.extend.transitionDuration: { 250: "250ms" }`.

Evite `transition-all`: anima largura e altura e deixa a interface pesada. Prefira `transition-colors`, `transition-opacity`, `transition-transform`.
