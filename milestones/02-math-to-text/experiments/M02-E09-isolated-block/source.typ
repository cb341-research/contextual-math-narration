// AI author: Codex (OpenAI). Original synthetic linear algebra fixture.
#import "/docs/templates/academic-article.typ": academic-article, article-title
#show: academic-article.with(title: "Solving an invertible linear system")
#set math.equation(numbering: "(1)")
#article-title([Solving an invertible linear system], credits: [AI author: Codex (OpenAI)])
Let $K = RR$ be the field of real numbers. Let $A in M_(2 times 2)(K)$ be an
invertible matrix, and let $b, x in K^2$ be column vectors. We seek the unique
vector $x$ satisfying the following equation.
$ A x = b $

The inverse matrix $A^(-1)$ exists because $A$ is invertible. Multiplying the
equation by this inverse from the left yields the solution.
$ x = A^(-1) b $

We can now use the solution to calculate the two unknown coordinates.
