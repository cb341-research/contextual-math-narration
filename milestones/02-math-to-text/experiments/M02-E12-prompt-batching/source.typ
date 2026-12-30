// AI author: Codex (OpenAI); original controlled source document.
#import "/docs/templates/academic-article.typ": academic-article, article-title
#let data = json("source.json")
#show: academic-article.with(title: data.title, numbering: none)
#set text(hyphenate: false)
#set math.equation(numbering: "(1)")
#article-title(data.title, credits: [AI author: Codex (OpenAI)])
#for r in data.regions {
  if r.kind == "heading" {
    heading(level: 1, numbering: none, r.text)
  } else if r.kind == "prose" {
    r.text
    parbreak()
  } else {
    eval("$ " + r.typst + " $", mode: "markup")
  }
}
