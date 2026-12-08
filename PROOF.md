# Why four distinct encoded inputs cannot sum to zero

These proofs restate the encoding image and zero-square theorem (Theorem 3), the full-degree lemma and uniform-basis rank bound (Lemma 4 and Theorem 5), and the linear character bounds (Theorem 6) from DOOM manuscript revision `508dc27e50289f001049459b74e37c54bd2ea51b`.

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

## Maximal Boolean degree

Choose any binary bases of $F$ and $K$. In the vector-valued Boolean polynomial for $E$, the coefficient of the product of all $m$ input coordinates is $\sum_{x\in F}E(x)$. Indeed, every other square-free monomial is one at an even number of inputs and cancels in characteristic two. The coefficient of $Y^q$ in $Y^{q+1}-1$ vanishes, so the sum over $T$ is zero. Removing $1$ gives $\sum_x E(x)=1$, which is nonzero in $K$. Thus the Boolean degree is exactly $m$.

## Rank separation for a uniformly random basis

At $q=2^{128}$, let $n=256$ and let $A_c$ be the binary matrix for multiplication by $c\in T\setminus\{1\}$. Every proper subfield of $K$ is contained in $F$ since every proper divisor of $256$ divides $128$. The intersection of $F^\times$ and $T$ is trivial because $q-1$ and $q+1$ are coprime. Hence each such $c$ has irreducible minimal polynomial of degree $n$.

For any $n$-coordinate permutation matrix $Q$, the map $G\mapsto A_cG-GQ$ is injective. To see this, suppose $A_cG=GQ$ and take a basis vector $e$ in a cycle of length $\ell$. Then $(A_c^\ell-I)Ge=0$. The minimal polynomial of $c$ is coprime to $X^\ell-1$: for $\ell<n$ this follows by degree, and $X^n-1=(X-1)^n$ in characteristic two. Bézout's identity makes $A_c^\ell-I$ invertible, so $Ge=0$ for each basis vector. Equal finite domain and codomain sizes give bijectivity.

For $G$ uniform over all binary matrices, $A_cG-GQ$ is therefore uniform. The probability that it kills a fixed $h$-dimensional subspace is $2^{-nh}$, since the images of $h$ independent vectors specify $nh$ independent bits. Union-bound over all $h$-dimensional subspaces, all $q$ nonidentity values of $c$, and all $n!$ permutations. Conditioning on invertible $G$ increases the upper bound by a factor of at most $1/p_n$, where $p_n=\prod_{j=1}^n(1-2^{-j})$ is the probability of invertibility. Since $A_cG-GQ=G(G^{-1}A_cG-Q)$, a uniform random basis gives

$$
\Pr\left[\min_{c\in T\setminus\{1\},\ Q\text{ permutation}}\operatorname{rank}(G^{-1}A_cG-Q)\le n-h\right]
\le \frac{q\,n!\,{n\brack h}_2\,2^{-nh}}{p_n}.
$$

Here ${n\brack h}_2$ counts the $h$-dimensional binary subspaces of $\mathbb F_2^n$. Counting ordered independent vectors in both spaces gives ${n\brack h}_2=\prod_{i=0}^{h-1}(2^n-2^i)/(2^h-2^i)$. The resulting failure bounds for minimum rank at least 212, 213, and 214 are below $2^{-209}$, $2^{-120}$, and $2^{-33}$, respectively. These probabilities apply to the uniform distribution on invertible matrices.

## Linear character sums of the encoding

Write $\operatorname{tr}_K$ and $\operatorname{tr}_F$ for absolute traces to $\mathbb F_2$. For $a\in K^\times$ and $b\in F$ consider

$$
S(a,b)=\sum_{x\in F}(-1)^{\operatorname{tr}_K(aE(x))+\operatorname{tr}_F(bx)}.
$$

We have $|S(a,0)|\le 2\sqrt q+1$ and $|S(a,b)|\le4\sqrt q$ when $b\ne0$. Put $c=a(\theta+\theta^q)\ne0$. Expanding $aE(x)$ and applying the trace from $K$ to $F$ reduces the exponent, up to the constant $\operatorname{tr}_K(a)$, to the absolute trace of

$$
R_b(x)=\frac{c}{x+\theta^q}+\frac{c^q}{x+\theta}+bx.
$$

This lies in $F(x)$ and has two simple poles over the algebraic closure, neither over a finite $F$-rational point. For $b=0$ it takes the value zero at infinity. For $b\ne0$ it has a third simple pole there. A function of the form $u^2+u$ has even pole orders wherever it has a pole, so $z^2+z=R_b(x)$ defines a geometrically irreducible Artin–Schreier curve. Its smooth projective model has genus one for two simple poles and genus two for three simple poles, by the [Artin–Schreier genus formula](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/lower-bounds-on-the-maximal-number-of-rational-points-on-curves-over-finite-fields/F9CC36230910B12384D95C90CB8DFF4D).

Above each finite $x\in F$, the number of rational points is $1+(-1)^{\operatorname{tr}_F(R_b(x))}$. Above infinity there are two rational points if $b=0$, since $z^2+z=0$ splits, and one if $b\ne0$, by total ramification at the simple pole. The [Hasse–Weil bound](https://klein.mit.edu/~drew/Definitions.html) on the point count now gives the two bounds. At $q=2^{128}$ the bound for $|S(a,b)|/q$ with $b\ne0$ is $2^{-62}$. This estimate concerns binary input and output masks of $E$.

## Torus order and compact sampler

At the protocol field size the cyclic norm-one group has order $2^{128}+1=59649589127497217\cdot5704689200685129054721$. The integer product is checked in CI. Primality of the two factors is the published factorization of the seventh Fermat number. [Morrison and Brillhart](https://doi.org/10.1090/S0002-9904-1971-12711-8)

The compact sampler chooses 90 independent uniform field coefficients for the linearized polynomial $G(z)=\sum_{i=0}^{89}g_i z^{2^i}$ on the 256-dimensional binary field. Reject singular $G$ and use $G^{-1}$ for the mixer. This takes 2,880 bytes of coefficients, compared with 8,192 bytes for a dense binary matrix. Evaluation on up to 90 independent binary vectors is uniform because their Moore evaluation matrix has full row rank. For an $h$-dimensional candidate kernel $U$, the test in the rank proof uses only the restriction to $U+QU$, of dimension at most $2h$. For $h=43,44,45$ that distribution agrees with the dense case before conditioning.

For $N=2^{256}$ and kernel dimension $d$, the truncated subspace sieve gives a lower bound on the indicator of invertibility:
$$
\mathbf 1_{d=0}\ \ge\ \sum_{j=0}^{3}(-1)^j2^{j(j-1)/2}{d\brack j}_2 .
$$
For $d=0$ the sum is one. For $d>0$ the Gaussian-binomial recurrence reduces the sum to $-64{d-1\brack3}_2$. By uniformity on each $j$-space, the expected number of such kernel subspaces is ${256\brack j}_2 N^{-j}$. Taking expectations yields $2/7+1/(3N)+8/(21N^3)$ as a lower bound on acceptance. Divide the previously derived **unconditioned** union bound by this lower bound. Exact arithmetic gives the same three stated rank thresholds after rejection sampling. These are setup probabilities over random coefficients.

## Six-point observation

Six binary vectors with XOR zero have even weight in each coordinate. The possible nonconstant weights are two and four, with different residues modulo three. One centering constant cannot cancel both. The original manuscript reports a projected rank of 82 out of 82 from 120 sampled torus six-tuples. This is a historical sample statistic. The elementary residue argument is general and the sample statistic has no universal-rank implication.
