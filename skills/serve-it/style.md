# Fallback report style

Minimal, with clay.com's colours, for users with no default style. It is the user's own report:
use no Clay logo, mascot or artwork, and never present it as published by Clay.

## Layout

One centred column, max width 720px, 32px between sections.

1. A small lowercase line: the period, and anything to flag such as partial data.
2. A headline with the workflow name and the main result. Put only the result in `<em>`,
   in the accent colour.
3. One plain sentence on what ran.
4. Up to four headline numbers in a row, between two thin lines.
5. One small table per breakdown: name, number, share. No charts, bars, coloured cards or
   badges.

## Colours

| Use | Light | Dark |
|---|---|---|
| Background | `#fffcfa` | `#1b1a18` |
| Panel | `#f9f8f6` | `#24221f` |
| Text | `#1b1a18` | `#f9f8f6` |
| Muted text | `#55534e` | `#c0bbaf` |
| Line | `#dad4c8` | `#3c3933` |
| Accent | `#0667d9` | `#4ca8fd` |

## Type and shape

- `DM Sans` for text and `Fragment Mono` for small lowercase labels, from Google Fonts, with
  `system-ui` and `ui-monospace` as fallbacks.
- Headline `clamp(34px, 6vw, 54px)`, weight 500, tight letter spacing. Headline numbers 30px.
- Tables sit in a panel with a 1px border and 24px corners, rows split by 1px lines, numbers
  right-aligned and tabular. No shadows.
