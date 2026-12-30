// AI author: Codex (OpenAI). Original beginner-level teaching fixture.
#import "style.typ": academic, title, data, math-body
#set document(title: "The average and the difference", author: "Codex (OpenAI)")
#show: academic
#set math.equation(numbering: "(1)")

#title("The average and the difference", subtitle: [A short lesson with whole numbers])
#v(2mm)
#for b in data.blocks {
  block(above: 1.2em, below: 1.2em)[
    #b.prose
    #math-body(b)
  ]
}
