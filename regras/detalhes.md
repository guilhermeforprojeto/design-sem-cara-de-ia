# Detalhes: cantos concêntricos e contínuos

> Vindo de [cantos-apple](https://github.com/guilhermeforprojeto/cantos-apple). Ideia vista no Reels de [@ofelipemart](https://www.instagram.com/ofelipemart/); texto escrito do zero. "Apple" é marca da Apple Inc.; este projeto não tem relação com ela.

Duas regras fazem um canto parecer "de Apple":

1. **Concentricidade.** Quando um elemento arredondado está dentro de outro, as duas curvas têm o mesmo centro. Na prática:

   ```
   raio_de_dentro = max(raio_de_fora − distância, 0)
   distância = padding + largura da borda do elemento de fora (no canto)
   ```

   Usar o mesmo raio dentro e fora é o erro mais comum: o canto de dentro fica "gordo" e o espaço no canto fica mais largo que nas laterais.

2. **Curvatura contínua (squircle).** O `border-radius` comum é um quarto de círculo colado numa reta, e a curvatura salta de zero para o máximo de uma vez. A Apple usa uma curva que começa suave na reta e vai fechando aos poucos. Use o recurso nativo de cada plataforma (tabela abaixo) e nunca troque o arredondado por SVG ou máscara feita à mão só por isso.

## Como trabalhar

### 1. Mapear

Procure no projeto todos os arredondamentos:

- **CSS/SCSS/Tailwind:** `border-radius`, `rounded-*`, `rounded-[...]`, variáveis como `--radius`.
- **React Native:** `borderRadius`.
- **SwiftUI/UIKit:** `cornerRadius`, `RoundedRectangle`, `.clipShape`, `layer.cornerRadius`.
- **Flutter:** `BorderRadius`, `RoundedRectangleBorder`, `ClipRRect`.
- **Jetpack Compose:** `RoundedCornerShape`.

Para cada elemento arredondado, descubra se ele está **dentro** de outro elemento arredondado (componente pai, wrapper, card, modal, sheet, input com botão dentro, imagem dentro de card, item de lista dentro de container). São esses pares que importam.

### 2. Calcular

Para cada par (fora → dentro):

| Dado | Como achar |
| --- | --- |
| `raio_de_fora` | Raio do elemento de fora |
| `distância` | Padding do elemento de fora no lado do canto + borda dele. Se o de dentro tiver margem até o de fora, some a margem |
| `raio_de_dentro` | `max(raio_de_fora − distância, 0)` |

Regras de borda:

- **Padding diferente na horizontal e na vertical:** use o menor dos dois e sugira igualar o padding perto dos cantos, porque concêntrico perfeito com distâncias diferentes não existe com arcos simples.
- **Resultado muito pequeno (menor que 4 px):** prefira um mínimo pequeno (4 px) em vez de canto reto, a menos que o design seja de cantos retos. É o que o `concentric(minimum:)` da Apple faz.
- **Pílula (`9999px`, `rounded-full`, raio = metade da altura):** se o de fora é pílula e o padding é igual em volta, o de dentro também é pílula. Não calcule; mantenha `9999px`/`rounded-full`.
- **Vários níveis (card → bloco → botão):** calcule de fora para dentro, cada nível usando o resultado do anterior.
- **O elemento de dentro encosta na borda (padding 0), como imagem no topo do card:** use o mesmo raio de fora nos cantos que encostam e `overflow: hidden`/`clip` no pai.

### 3. Aplicar

**Prefira tokens a números soltos.** Na web:

```css
.card {
  --r: 24px;
  --pad: 12px;
  border-radius: var(--r);
  padding: var(--pad);
}
.card > .inner {
  border-radius: max(calc(var(--r) - var(--pad)), 4px);
}

/* Cantos contínuos onde o navegador suporta (Chrome e Edge 139+). Nos outros, fica o arredondado comum. */
@supports (corner-shape: squircle) {
  .card, .card > .inner { corner-shape: squircle; }
}
```

No Tailwind, use valor arbitrário com a conta explícita (`rounded-[calc(24px-12px)]`) ou crie tokens no tema; não escolha o `rounded-*` "mais parecido".

Código por plataforma no fim deste arquivo. Resumo:

| Plataforma | Contínuo | Concêntrico |
| --- | --- | --- |
| Web (CSS) | `corner-shape: squircle` dentro de `@supports` | `max(calc(R − pad), 4px)` |
| SwiftUI | `RoundedRectangle(cornerRadius:, style: .continuous)` | iOS 26+: `ConcentricRectangle()` + `.containerShape(...)` no pai; antes: a conta |
| UIKit | `layer.cornerCurve = .continuous` | a conta |
| Flutter 3.32+ | `RoundedSuperellipseBorder` / `ClipRSuperellipse` (na web cai para arredondado comum) | a conta |
| Jetpack Compose | sem nativo: biblioteca de squircle ou manter `RoundedCornerShape` | a conta |
| Figma | Corner smoothing 60% (iOS) | a conta |

### 4. Conferir

- Se houver Playwright ou navegador disponível, tire print **antes e depois** dos componentes alterados e olhe os cantos de perto (zoom). O espaço entre as duas curvas deve ter a mesma largura do padding das laterais.
- Confira estados (hover, focus ring, selecionado): um `outline` ou `box-shadow` de foco por fora do elemento também é um "elemento de fora" e precisa de raio `R + distância`.
- Rode os testes visuais/snapshot do projeto, se existirem, e avise quais mudaram.

### 5. Relatar

Entregue uma tabela curta:

| Componente | Arquivo | Antes | Depois | Por quê |
| --- | --- | --- | --- | --- |
| Botão dentro do input | `src/components/Search.tsx` | 16px | 10px | input 16px − padding 6px |

E diga onde o canto contínuo foi ativado e onde não há suporte (Safari/Firefox na web, Compose, Flutter web).

## Não faça

- Não aplique o mesmo raio em tudo "para padronizar". Padronize o **raio de fora** e calcule os de dentro.
- Não arredonde elementos que eram retos por decisão de design (tabelas, divisores, imagens de borda a borda).
- Não troque `border-radius` por `clip-path`/SVG para imitar squircle sem o usuário pedir: quebra borda, sombra e foco.
- Não mexa em cores, espaçamentos ou layout além do necessário para os cantos. Se o padding precisar mudar para o concêntrico funcionar, pergunte.

---

## Código por plataforma


A conta é sempre a mesma: `raio_de_dentro = max(raio_de_fora − distância, 0)`, com um mínimo pequeno (≈4 px) se o resultado ficar perto de zero.

### Web (CSS)

```css
:root {
  --raio-card: 24px;
  --pad-card: 12px;
  --raio-dentro: max(calc(var(--raio-card) - var(--pad-card)), 4px);
}

.card {
  border-radius: var(--raio-card);
  padding: var(--pad-card);
}
.card .botao,
.card img {
  border-radius: var(--raio-dentro);
}

/* Foco por fora do elemento também é um "elemento de fora" */
.card:focus-visible {
  outline: 2px solid currentColor;
  outline-offset: 4px;
  /* o navegador já soma o offset ao raio do outline; confira no print */
}

/* Cantos contínuos: Chrome e Edge 139+. Safari e Firefox ficam com o arredondado comum. */
@supports (corner-shape: squircle) {
  .card,
  .card .botao,
  .card img {
    corner-shape: squircle;
  }
}
```

`corner-shape: squircle` é o mesmo que `superellipse(2)`. Com o mesmo `border-radius`, o squircle parece menos arredondado que o canto comum; compare no print e, se precisar, aumente o raio de fora (os de dentro acompanham pela conta).

Referências: [MDN `corner-shape`](https://developer.mozilla.org/en-US/docs/Web/CSS/corner-shape), [Can I use](https://caniuse.com/mdn-css_properties_corner-shape_squircle).

### Tailwind

```html
<!-- card 24px, padding 12px → dentro 12px -->
<div class="rounded-[24px] p-3">
  <button class="rounded-[12px]">Enviar</button>
</div>
```

Melhor ainda, tokens no tema (v4):

```css
@theme {
  --radius-card: 24px;
  --spacing-card: 12px;
  --radius-card-inner: calc(24px - 12px);
}
```

```html
<div class="rounded-card p-card">
  <button class="rounded-card-inner">Enviar</button>
</div>
```

### SwiftUI

Canto contínuo:

```swift
RoundedRectangle(cornerRadius: 24, style: .continuous)
```

Concêntrico automático (iOS, macOS, watchOS, tvOS e visionOS 26+):

```swift
VStack {
    Button("Enviar") { }
        .padding()
        .frame(maxWidth: .infinity)
        .background(.tint, in: ConcentricRectangle())
}
.padding(12)
.containerShape(RoundedRectangle(cornerRadius: 24, style: .continuous))
```

`ConcentricRectangle(corners: .concentric(minimum: 8))` evita que o canto zere quando o padding é grande. Antes do iOS 26, faça a conta:

```swift
let raioFora: CGFloat = 24
let pad: CGFloat = 12
// ...
.background(.tint, in: RoundedRectangle(cornerRadius: max(raioFora - pad, 4), style: .continuous))
```

Referência: [ConcentricRectangle](https://developer.apple.com/documentation/swiftui/concentricrectangle), [containerShape(_:)](https://developer.apple.com/documentation/swiftui/view/containershape(_:)).

### UIKit

```swift
view.layer.cornerRadius = 24
view.layer.cornerCurve = .continuous

botao.layer.cornerRadius = max(24 - 12, 4)
botao.layer.cornerCurve = .continuous
```

### Flutter (3.32+)

```dart
const raioFora = 24.0;
const pad = 12.0;

Container(
  padding: const EdgeInsets.all(pad),
  decoration: ShapeDecoration(
    color: Colors.black,
    shape: RoundedSuperellipseBorder(borderRadius: BorderRadius.circular(raioFora)),
  ),
  child: ClipRSuperellipse(
    borderRadius: BorderRadius.circular(raioFora - pad),
    child: Image.asset('foto.jpg'),
  ),
)
```

`RoundedSuperellipseBorder` é o formato mais próximo do iOS no Flutter; no Flutter web ele ainda desenha o arredondado comum. Evite `ContinuousRectangleBorder` para imitar o iOS: a curva não bate. Referência: [RoundedSuperellipseBorder](https://api.flutter.dev/flutter/painting/RoundedSuperellipseBorder-class.html).

### React Native

Sem canto contínuo nativo no estilo. Faça a conta:

```tsx
const R = 24, PAD = 12;
<View style={{ borderRadius: R, padding: PAD }}>
  <Pressable style={{ borderRadius: Math.max(R - PAD, 4) }} />
</View>
```

No iOS, `borderCurve: 'continuous'` dá o canto contínuo.

### Jetpack Compose

Sem squircle nativo. Faça a conta com `RoundedCornerShape` e, se o design exigir squircle, use uma biblioteca de shape (verifique manutenção e licença antes).

```kotlin
val raioFora = 24.dp
val pad = 12.dp
Box(Modifier.clip(RoundedCornerShape(raioFora)).padding(pad)) {
    Box(Modifier.clip(RoundedCornerShape(maxOf(raioFora - pad, 4.dp))))
}
```

### Figma

- Selecione a camada → painel de raio → **Corner smoothing**. 60% é o valor que o Figma marca como "iOS".
- Raio de dentro: a mesma conta. Com Auto Layout, o padding do frame é a `distância`.
