# Zrenika design

Calm, clinical, warm. One product: an eye care supplement. The label sets the look: navy, eye blue, sky blue, a lot of white.

- Styles: `assets/zr.css`, every class starts with `zr-`. Behaviour: `assets/zr.js`.
- Colours: navy #163A6B, ink #12294F, eye blue #1F5FAA (buttons, icons, italics), sky #A9CBEA, ice #DDEAF7, page #EEF3F7, muted text #3B5378. No other accent colour. Yellow only for the macula and lutein.
- Type: Source Serif 4 for headings (second phrase in blue italics), Manrope for everything else. Both have Bulgarian letterforms and load from Google Fonts in `layout/theme.liquid`; Shopify's font picker is not used because its fonts lack Cyrillic.
- Icons: Lucide line icons through `snippets/zr-icon.liquid`. The 3D navy icons are only for delivery, payment, returns.
- Radius: cards 18 to 22 px, buttons fully round. Photos have real people, daylight, no text.
- Sections alternate page blue and white, with two dark photo sections on the product page.
- Prices: `snippets/zr-price.liquid`. Packs are variants of one product; pick them with the "Пакет" blocks.
- Copy: second person singular Bulgarian. Only label claims and approved EU health claims. Reviews section stays off until there are real reviews.
