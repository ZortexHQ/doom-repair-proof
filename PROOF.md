# Why four distinct encoded inputs cannot sum to zero

This is a standalone presentation of Theorem 3, “Unique differences and zero squares,” from the DOOM research paper, based on manuscript revision `508dc27e50289f001049459b74e37c54bd2ea51b` of the DOOM proof collection.

Let $q=2^m$ with $m\ge 2$, let $F=\mathbb F_q$ and $K=\mathbb F_{q^2}$, and choose $\theta\in K\setminus F$. Conjugation in this extension is $z\mapsto z^q$. Write $T=\{z\in K^\times:z^{q+1}=1\}$.

## Image of the encoding

For $x\in F$ define

$$
E(x)=\frac{x+\theta}{x+\theta^q}.
$$

The denominator is nonzero because $\theta^q\notin F$. Conjugation exchanges numerator and denominator, so $E(x)^q=1/E(x)$ and $E(x)\in T$. Also $E(x)\ne1$ because $\theta\ne\theta^q$. For each $y\in T\setminus\{1\}$, solving for $x$ gives

$$
x=\frac{y\theta^q+\theta}{y+1}.
$$

Substituting $y^q=1/y$ shows that this expression is fixed by conjugation, hence belongs to $F$. It is the unique preimage of $y$. This proves bijectivity onto $T\setminus\{1\}$.

## Uniqueness of pair sums

Suppose $a,b\in T$ are distinct, with sum $d$. In characteristic two, $d\ne 0$. We have

$$
d^q=a^{-1}+b^{-1}=d/(ab).
$$

The sum therefore determines the product $ab=d/d^q$. The elements $a,b$ are precisely the two roots of $X^2+dX+d/d^q$, so no other unordered pair in $T$ can have that sum. If four distinct encoded points summed to zero, the first pair and the second pair would have equal sums. This contradicts uniqueness. In particular, the image has no binary affine square, since the four vertices of every such square sum to zero.
