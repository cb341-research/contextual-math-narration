// AI author: Codex (OpenAI). Original linear algebra teaching passage, v1, 29 December 2026.
#let source-label(id, title) = [#strong(id) #h(0.6em) #emph(title)]
#let passage = (
  [#source-label("S1", "The fitting problem")
  Let $A in RR^(m times n)$ have linearly independent columns, with $m >= n$, and let $b in RR^m$. We seek the vector in $U = op("col")(A)$ which is closest to $b$ in Euclidean distance. Since the columns are independent, each vector in $U$ has unique coordinates $x in RR^n$. The fitting problem is therefore
  $ min_(x in RR^n) norm(A x-b)^2. $
  In particular, the unknown $x$ contains coefficients of the columns of $A$. It is generally not a vector in the ambient space.],
  [#source-label("S2", "Orthogonality condition")
  Let $r=b-A x$ be the residual. At a minimizer every perturbation $A h$, with $h in RR^n$, must have zero inner product with $r$. Indeed,
  $ norm(r-A h)^2 = norm(r)^2 - 2 h^T A^T r + norm(A h)^2. $
  Hence the condition is $A^T r=0$. It is also sufficient, since the middle term then vanishes and the remaining squared norm is nonnegative.],
  [#source-label("T1", "Solve")
  Substitution and rearrangement give
  $ A^T A x = A^T b,
    quad x = (A^T A)^(-1) A^T b. $
  The inverse exists because $z^T A^T A z = norm(A z)^2 > 0$ for every nonzero $z in RR^n$.],
  [#source-label("S3", "The map into the column space")
  The closest ambient vector is $p=A x$. Substituting the solution defines a linear map $b mapsto p$. Its image belongs to $U$, and its residual belongs to $U^perp$. Thus it is orthogonal projection onto $U$. Its matrix is
  $ P=A(A^T A)^(-1) A^T. $],
  [#source-label("T2", "Projection properties")
  The matrix satisfies
  $ P^T=P, quad ker(P)=U^perp. $
  Symmetry follows because $A^T A$ and its inverse are symmetric. If $b in U^perp$, then $A^T b=0$, and conversely if $P b=0$, the orthogonal decomposition gives $b in U^perp$.],
  [#source-label("S4", "Action on the image")
  Every vector of $U$ is fixed by the map: for $u=A z$, direct substitution yields $P u=u$. Let $P$ denote the matrix of this map.],
  [#source-label("T3", "Composition")
  It follows that
  $ P^2=P. $
  Applying the map twice has the same effect as applying it once.],
  [#source-label("S5", "An actual fit")
  Take $m=3$, $n=2$ and
  $ A=mat(1,1;0,1;1,0), quad b=vec(2,1,0). $
  Its columns are independent but not orthogonal. We obtain
  $ A^T A=mat(2,1;1,2), quad A^T b=vec(2,3). $
  Solving the two equations gives
  $ x=vec(1/3,4/3), quad p=vec(5/3,4/3,1/3),
  $
  $ r=vec(1/3,-1/3,-1/3). $
  The residual is orthogonal to both columns, as required.],
  [#source-label("S6", "Change the spanning coordinates")
  The same subspace can be spanned by the columns of $B=A S$, where $S in RR^(n times n)$ is invertible. If $y$ is the coefficient vector for the new columns, the same fitted vector satisfies $B y=A x$. Independence of the columns of $A$ implies $S y=x$.],
  [#source-label("T4", "Change of basis")
  Consequently,
  $ y=S^(-1) x,
    quad B(B^T B)^(-1) B^T=P. $
  Indeed, $(S^T A^T A S)^(-1)=S^(-1)(A^T A)^(-1)(S^T)^(-1)$, so all the extra factors cancel.],
  [#source-label("S7", "Calculate in the new coordinates")
  Choose $S=mat(1,1;0,1)$. Then
  $ B=mat(1,2;0,1;1,1), quad y=vec(-1,4/3). $
  Multiplying gives $B y=(5/3,4/3,1/3)^T=p$. The coefficient vector has changed, but the fitted vector and the residual have stayed the same.],
)
#let alternative = (
  [#source-label("A1", "A different projection")
  Let $U$ be the column space of $A=mat(1,1;0,1;1,0)$. Let $W=op("span")(vec(0,0,1))$. Since $RR^3=U plus.o W$, every $b in RR^3$ decomposes uniquely as $b=u+w$ with $u in U$ and $w in W$. Define $P b=u$. This projects along the vertical direction, so $ker(P)=W$. In standard coordinates,
  $ P=mat(1,0,0;0,1,0;1,-1,0). $
  The chosen complement is not orthogonal to $U$. In fact $P^T != P$.],
  [#source-label("S4", "Action on the image")
  Every vector of $U$ is fixed by the map: for $u=A z$, direct substitution yields $P u=u$. Let $P$ denote the matrix of this map.],
  passage.at(6),
)
