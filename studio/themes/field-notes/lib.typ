// Vibe Book — Brand-Free "Field Notes" Landscape Theme (240 x 180 mm)
// Features: Mirrored Folio, 9pt / 1.75x locked leading, 10mm gutter, 1.5mm rounded frames, clickable source pills.

#let PAPER = rgb("#FFFDF6")
#let INK = rgb("#1A1A1A")
#let MUTED = rgb("#6B655E")
#let ACCENT = rgb("#E84047")
#let SAND = rgb("#F4EFE4")
#let LINE = rgb("#E2DACC")

#let setup-book(title: "", body) = {
  set page(
    width: 240mm,
    height: 180mm,
    margin: (top: 16mm, bottom: 16mm, left: 15mm, right: 15mm),
    fill: PAPER,
    header: context {
      let n = counter(page).get().first()
      if n > 1 {
        set text(size: 7.5pt, fill: MUTED)
        if calc.even(n) {
          grid(
            columns: (auto, 1fr),
            align: (left + horizon, right + horizon),
            box(fill: INK, inset: (x: 5pt, y: 2.5pt), radius: 2pt, text(fill: white, weight: "bold", "FIELD NOTES · P." + str(n))),
            text(title),
          )
        } else {
          grid(
            columns: (1fr, auto),
            align: (left + horizon, right + horizon),
            text(title),
            box(fill: INK, inset: (x: 5pt, y: 2.5pt), radius: 2pt, text(fill: white, weight: "bold", "FIELD NOTES · P." + str(n))),
          )
        }
      }
    },
    footer: context {
      let n = counter(page).get().first()
      if n > 1 {
        let num = text(size: 8.5pt, weight: "bold", fill: ACCENT, if n < 10 { "0" + str(n) } else { str(n) })
        let tag = text(size: 7.5pt, fill: MUTED, title + " · VIBE BOOK")
        if calc.even(n) {
          grid(columns: (auto, 1fr), align: (left, right), num, tag)
        } else {
          grid(columns: (1fr, auto), align: (left, right), tag, num)
        }
      }
    },
  )
  set text(
    font: ("PingFang SC", "Noto Sans CJK SC", "Hiragino Sans GB", "Helvetica Neue", "Liberation Sans"),
    size: 9pt,
    fill: INK,
  )
  set par(leading: 0.92em, spacing: 1.15em, justify: true)
  body
}

#let source-pill(url, label: "↗ Source Note") = {
  if url != none and url != "" {
    link(url)[
      #box(
        stroke: 0.6pt + ACCENT,
        fill: rgb("#FFF4F4"),
        inset: (x: 6pt, y: 2.5pt),
        radius: 8pt,
        text(size: 7pt, weight: "bold", fill: ACCENT, label),
      )
    ]
  }
}

#let resolve-asset(asset-root, p) = {
  if p == none or p == "" { none }
  else if p.starts-with("/") { p }
  else { asset-root + p }
}

#let cover-page(title: "", subtitle: "", meta: "", cover-img: none, asset-root: "/") = {
  let img-path = resolve-asset(asset-root, cover-img)
  set page(margin: 0mm, fill: PAPER)
  place(top + left, dx: 18mm, dy: 18mm)[
    #box(fill: ACCENT, width: 10mm, height: 1.8mm)
    #v(6mm)
    #text(size: 24pt, weight: "bold", fill: INK, title)
    #v(3mm)
    #text(size: 11pt, fill: MUTED, subtitle)
    #v(4mm)
    #text(size: 8pt, fill: ACCENT, weight: "bold", meta)
  ]
  if img-path != none {
    place(bottom + left, dx: 18mm, dy: -16mm)[
      #box(width: 204mm, height: 96mm, radius: 1.5mm, clip: true, stroke: 0.5pt + LINE)[
        #image(img-path, width: 100%, height: 100%, fit: "cover")
      ]
    ]
  }
  pagebreak(weak: true)
}

#let entry-page(entry, asset-root: "/") = {
  let fig = if "figures" in entry and entry.figures.len() > 0 { entry.figures.at(0) } else { none }
  let img-path = if fig != none { resolve-asset(asset-root, fig.src) } else { none }
  grid(
    columns: (100mm, 10mm, 100mm),
    [
      #grid(
        columns: (1fr, auto),
        align: (left + horizon, right + horizon),
        text(size: 8pt, weight: "bold", fill: ACCENT, entry.location + "  ·  " + entry.date),
        source-pill(entry.at("source_url", default: "")),
      )
      #v(4mm)
      #text(size: 15pt, weight: "bold", fill: INK, entry.headline)
      #v(5mm)
      #for p in entry.body [
        #p
        #parbreak()
      ]
      #if "pull_quote" in entry and entry.pull_quote != "" [
        #v(4mm)
        #box(fill: SAND, inset: 8pt, radius: 1.5mm, width: 100%, stroke: (left: 2pt + ACCENT))[
          #text(size: 9pt, style: "italic", fill: INK, "“" + entry.pull_quote + "”")
        ]
      ]
    ],
    [],
    [
      #if fig != none and img-path != none [
        #box(width: 100mm, height: 112mm, radius: 1.5mm, clip: true, stroke: 0.5pt + LINE)[
          #image(img-path, width: 100%, height: 100%, fit: if fig.at("keep_full", default: false) { "contain" } else { "cover" })
        ]
        #v(3mm)
        #text(size: 7.5pt, fill: MUTED)[
          #text(weight: "bold", fill: ACCENT, fig.figure_id) · #fig.caption
        ]
      ]
    ],
  )
  pagebreak(weak: true)
}
