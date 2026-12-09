# Reiser Warm — tokens

A warm-neutral identity built on 60-30-10, separate from [`ana-blue`](../ana-blue/palette.md). Every value below is present in `reiser-warm.pptx`. Never introduce a colour that is not on this page.

## Theme colour scheme

The `.pptx` theme is named `Reiser Warm`:

| Theme slot | Hex | Role |
|---|---|---|
| `dk1` / tx1 | `#1F1E1D` | charcoal ink |
| `lt1` / bg1 | `#F5F1ED` | warm cream field |
| `dk2` / tx2 | `#5C5650` | muted ink |
| `lt2` / bg2 | `#E8E4DF` | warm grey inset |
| `accent1` | `#CC785C` | coral — **fill only** |
| `accent2` | `#6A9BCC` | sky — secondary, fill only |
| `accent3` | `#788C5D` | olive — secondary, fill only |
| `accent4` | `#C46686` | fig — secondary, fill only |
| `accent5` | `#9B8BC7` | heather — secondary, fill only |
| `accent6` | `#BCD1CA` | cactus — secondary, fill only |

Theme slots changed in v0.15: `accent2`–`accent6` now carry the secondary section family below. The earlier mid-tones (blue, sage, gold, violet, teal) stay in the palette as the extended chart categorical, so existing charts keep their colours when they set hex values explicitly.
| `hlink` | `#915542` | links — the text-safe coral |
| `folHlink` | `#5C5650` | visited |

## 60% — the field

Four neutrals carry the surface and almost never carry text.

| Token | Hex | Role | ANA Blue equivalent |
|---|---|---|---|
| Warm cream | `#F5F1ED` | The default page, set on the master. Everything else sits on this. | `#FFFFFF` |
| Cool white | `#FBF9F6` | Lifted surface — a card that reads as *above* the page; callout and takeaway bands. | `#E6F2FC` |
| Warm grey | `#E8E4DF` | Inset surface — panels, sidebars, code blocks, quiet bands. | `#F0F6FC` |
| Stone | `#D4D0C9` | Rules, borders, table gridlines, dividers. | `#C3D6EE` |

Cream against warm grey is 1.13:1. That is deliberate — the neutrals are one family. For a hard boundary use a Stone rule, not a fill change.

## 30% — the supporting layer

| Token | Hex | On cream | Role |
|---|---|---|---|
| Charcoal | `#1F1E1D` | **14.81** | Primary ink. Headings and body. The workhorse. |
| Muted ink | `#5C5650` | **6.44** | Captions, labels, sources, footers, page numbers. |
| Sage mist | `#B3CBC1` | 1.53 | Supporting tint. **Fill only, never text.** |

`#5C5650` is a derived value, not an original swatch colour. The source swatch had no readable secondary text colour — everything in it either sat at 14.81:1 or failed as small text, and a palette needs a muted ink between those or every caption either shouts or is illegible. This one clears 4.5:1 on all three neutral surfaces including Stone (4.71:1).

## 10% — the accent

| Token | Hex | On cream | Role |
|---|---|---|---|
| Coral | `#CC785C` | 2.92 | The one accent. Fills, badges, title rules, the emphasised row, the single highlighted number, chart series 1. **Fill only.** |
| Coral deep | `#915542` | **4.61** | Derived text-safe variant. Eyebrows, big numbers, KPI values, links — anywhere the coral hue must be text. |

One accent per page.


## Secondary — the section family (added v0.15)

Six warm-muted secondaries, taken from the colour field of Anthropic's *The Complete Guide to Building Skills for Claude* (one colour per chapter divider), so that a long deck has chapters you can see from across the room while the content pages stay cream. They sit in the 10% band with coral: **coral stays the deck's accent; a secondary marks the chapter.**

| Token | Fill | Charcoal on it | On cream as a mark | Text-safe variant | on cream | on warm grey | on cool white |
|---|---|---|---|---|---|---|---|
| Olive | `#788C5D` | 4.52 | 3.27 | `#5B6A47` | **5.19** | **4.61** | **5.55** |
| Fig | `#C46686` | 4.43 — ≥ 24px only | 3.34 | `#A94165` | **5.15** | **4.57** | **5.50** |
| Heather | `#9B8BC7` | **5.48** | 2.70 | `#6D56AD` | **5.21** | **4.63** | **5.57** |
| Sky | `#6A9BCC` | **5.69** | 2.61 | `#35689B` | **5.18** | **4.60** | **5.54** |
| Cactus | `#BCD1CA` | **10.39** | 1.43 | `#4A6C61` | **5.18** | **4.60** | **5.54** |
| Oat | `#E3DACC` | **12.02** | 1.23 | `#776241` | **5.18** | **4.60** | **5.54** |

Each text-safe variant was walked down its own hue until it clears 4.55:1 on the worst of the three neutral surfaces, the same method as the coral and categorical variants above.

**Where a secondary may go**

- **Section Divider field.** Full-bleed, in this fixed order: Olive → Fig → Heather → Sky → Cactus → Oat, then repeat. Text on it is charcoal `#1F1E1D`, never white or cream. Fig takes charcoal only at display size (the divider title and numeral qualify).
- **The chapter's content pages.** Each content slide in a chapter carries its chapter colour in two places only: the eyebrow, in the text-safe variant, and a short chapter tab (`56, 138`, `96 × 4`) sitting on the left end of the title rule. The title rule itself stays coral. Nothing else on the page changes colour.
- **Category coding.** When a deck compares a fixed set of things (three products, four teams), give each one a secondary and keep it for the whole deck: as a chip, a column header bar, a series fill. Use the text-safe variant for any name set in that colour.
- **Large fills only.** As a mark on cream, Heather, Sky, Cactus and Oat are below 3:1. Use them for areas (bands, bars at least 12pt thick, panel headers), never for hairlines, small icons or text.

**Never:** a secondary as body text (use the text-safe variant), white or cream text on any secondary, two secondaries in one chart series role, or a secondary as the page's emphasis colour on a slide that already uses coral for that job.

## Two traps

**Coral is a fill colour, not a text colour.** 2.92:1 on the cream field, fails at every size. Use `#915542`.

**A coral fill takes charcoal text, not white.**

| Combination | Ratio | Verdict |
|---|---|---|
| `#FFFFFF` on `#CC785C` | 3.28 | ≥ 24px only |
| `#F5F1ED` on `#CC785C` | 2.92 | fails at every size |
| **`#1F1E1D` on `#CC785C`** | **5.08** | **any size — use this** |

## Extended categorical

For charts and multi-category coding. As *fills* they are all fine — the gate only measures text. As text on cream none clear 4.5:1, so each has a derived text-safe variant.

| Name | Fill | On cream | Text-safe | on cream | on warm grey |
|---|---|---|---|---|---|
| Coral | `#CC785C` | 2.92 | `#915542` | **5.22** | **4.63** |
| Blue | `#5C7B9C` | 3.92 | `#4D6782` | **5.22** | **4.64** |
| Sage | `#6B8E5C` | 3.31 | `#516B45` | **5.28** | **4.69** |
| Gold | `#C28E3D` | 2.58 | `#825F29` | **5.17** | **4.59** |
| Violet | `#8B7BAB` | 3.39 | `#6C5F85` | **5.17** | **4.59** |
| Teal | `#5C9C8E` | 2.83 | `#416E64` | **5.14** | **4.56** |
| Mauve | `#B07A9C` | 3.06 | `#805871` | **5.26** | **4.67** |
| Tan | `#8C7355` | 3.98 | `#786249` | **5.13** | **4.56** |

**The text-safe variants were re-derived against the warm-grey inset tint, not the cream field.**
The original set was derived against cream only and landed at 4.50–4.61 there — which reads as
passing, and is, on the page. But card and panel text does not sit on the page; it sits on
`#E8E4DF`, where every one of those values fell to **4.00–4.10 and failed**. The palette said
they were safe and they were not. Each one has been walked down its own hue until it clears
4.55 on the worst of the three surfaces, which puts it at 5.13–5.28 on cream — margin rather
than a value balanced on the gate line.

`#915542` replaces `#9D5C47` for the same reason, and it matters more: coral deep appears 30
times across the 19 layouts as the accent-as-type — every eyebrow, panel heading and big
number. At 4.09 on the inset tint, panel headings inside a card were failing in the shipped
template.

Chart series order: Coral → Sky → Olive → Fig → Heather → Gold for a deck that uses the section family; Coral → Blue → Sage → Gold → Violet → Teal for a deck that does not. It alternates warm and cool so adjacent series separate. Mauve and Tan are held back for a seventh and eighth category; needing them usually means the chart should be split.

Project Status spine order: `#CC785C` → `#5C7B9C` → `#6B8E5C` → `#C28E3D`.

## Typography

Arial (Latin) + 微軟正黑體 (中文) for everything except two display slots. **Cover and Section Divider titles set the Latin text in Georgia, regular weight** — a serif display face, as in the source guide, available on every Windows and macOS install; 中文 in those titles stays 微軟正黑體 bold. Sizes on the 1440 × 810 pt canvas:

| Size | Role | Colour |
|---|---|---|
| 130pt | Quote opening glyph | `#915542` |
| 96pt | Big Number | `#915542` |
| 54pt | KPI value | `#915542` |
| 54pt | Cover title, Georgia regular | `#1F1E1D` on coral |
| 120pt | Section numeral, Georgia regular | `#1F1E1D` on the section colour |
| 44pt | Section title, Georgia regular | `#1F1E1D` on the section colour |
| 34pt | Section / Closing title | `#1F1E1D` on coral |
| 30pt | Slide title | `#1F1E1D` |
| 28pt | Quote body | `#1F1E1D` |
| 24pt | Agenda numeral | `#915542` |
| 21pt | Cover subtitle, takeaway, rationale | `#1F1E1D` |
| 20pt | Eyebrow (bold) | `#915542` |
| 18pt | Body, panel heading, table header | `#1F1E1D` / `#5C5650` |
| 13pt | Footer, page number, source, caption | `#5C5650` |

Bullet ramp on the master: 18 → 16 → 15 → 14 → 13pt, `#1F1E1D` at level 1 and `#5C5650` below. Bold is the only weight variation.

## Word (.docx) mapping

| Element | Spec |
|---|---|
| Page background | `#F5F1ED` warm cream |
| Body | Arial 10.5pt `#1F1E1D`, 1.15 line spacing |
| Heading 1 / 2 | `#1F1E1D` — weight carries the hierarchy, not colour |
| Caption, footnote, source | Arial 9pt `#5C5650` |
| Table header row | fill `#E8E4DF`, charcoal bold text — *not* a coral fill |
| Table banding | `#FBF9F6` |
| Table borders | `#D4D0C9` hairline |
| Emphasised row / total | fill `#CC785C` with **charcoal** text, or a `#CC785C` top border only |
| Hyperlink | `#4D6782` |

Set `font.ea=微軟正黑體` alongside `font.latin=Arial` for any 中文 content.

## Excel (.xlsx) mapping

| Element | Spec |
|---|---|
| Sheet background | `#F5F1ED` |
| Header row | fill `#E8E4DF`, Arial 10pt bold `#1F1E1D`, frozen |
| Banding | `#FBF9F6` alternate rows |
| Total / highlight row | fill `#CC785C` with charcoal text, or top border `#CC785C` only |
| Key metric cells | font `#915542` bold |
| Body | Arial 10pt `#1F1E1D` |
| Borders | `#D4D0C9` thin; no heavy grids |
| Negative numbers | parentheses, not red — `#,##0;(#,##0)` |

## Verification

Every ratio here was computed against WCAG relative luminance, not estimated. Re-run after any change — snippet in [`../../references/contrast.md`](../../references/contrast.md).
