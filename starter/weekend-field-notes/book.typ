#import "../../studio/themes/field-notes/lib.typ": setup-book, cover-page, entry-page

#let ASSET_ROOT = "/starter/weekend-field-notes/"
#let data = json("content.json")

#show: setup-book.with(title: data.title)

#cover-page(
  title: data.title,
  subtitle: data.subtitle,
  meta: data.meta,
  cover-img: data.cover_img,
  asset-root: ASSET_ROOT,
)

#for entry in data.entries [
  #entry-page(entry, asset-root: ASSET_ROOT)
]
