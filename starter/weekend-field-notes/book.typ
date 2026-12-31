#import "../../studio/themes/field-notes/lib.typ": setup-book, cover-page, entry-page

#let data = json("content.json")

#show: setup-book.with(title: data.title)

#cover-page(
  title: data.title,
  subtitle: data.subtitle,
  meta: data.meta,
  cover-img: data.cover_img,
)

#for entry in data.entries [
  #entry-page(entry)
]
