# Conditional security of DOOM evaluation

## Statement and assumptions

The client supplies an input in the binary field of size $q=2^{128}$, and the server holds a key $k$ in its quadratic extension $K$. The intended output is the public ternary projection $B$ applied to the bits of the mixed product $\Psi\operatorname{vec}(kE(x))$, interpreted in the ternary field. The public encoding $E$ is defined in the [encoding proof](PROOF.md#image-of-the-encoding). The binary linear map $\Psi$ must be invertible.

The manuscript's Theorem 7 claims realization of the **non-verifiable OPRF evaluation functionality** against one statically corrupted party, in the ideal VOLE, correlated-bit (daBit), and QuickSilver hybrid model. The argument inherits commitment extraction and hiding, authentication, ternary opening simulation, and zero knowledge from the base protocol. It requires independent setup keys as specified by the base construction and fresh masks for each evaluation attempt. To treat the evaluated function as pseudorandom also requires the **Mixed-Moduli Möbius-Torus PRF assumption**. This is a conditional reduction. The finite checks exercise its algebraic steps. [Base functionality and protocol](https://doi.org/10.1109/SP63933.2026.00221) · [QuickSilver](https://doi.org/10.1145/3460120.3484556)

## Correctness

1. Authenticate the 128 input bits and form $x$ as their linear combination in a public subfield basis. With $\theta\in K\setminus\mathbb F_q$, check the single quadratic relation $y(x+\theta^q)=x+\theta$. Its multiplier is nonzero, so precisely one $y$ passes, namely $E(x)$.
2. To authenticate that same field element under the binary authentication key $D$, publish the session offset $D+k$. If the client's tag is $M=S+ky$ for server share $S$, the translated tag is $M+y(D+k)=S+Dy$ in characteristic two. The server share is unchanged.
3. Write $u=\operatorname{vec}(ky)$. The daBits represent a fresh uniform bit vector $r$ in both authentication systems. Open $c=u+\Psi^{-1}r$. Then $\Psi c=\Psi u+r$. The authenticated ternary bits of $r$ unmask each public bit $t$ of $\Psi c$ via $t+(1-2t)r_i$ modulo three. This recovers the bits of $\Psi u$ for projection by $B$. The linear transformations use local computation. Consume each mask before online I/O, including sessions that abort.

## Corrupted client

In the hybrid experiment the simulator extracts the committed bits and $y$ through the ideal interfaces. The subfield basis fixes $x$, and an inconsistent $y$ fails the quadratic check. For an accepted input the simulator requests the ideal evaluation at $x$, samples the uniform binary opening, and invokes the inherited ternary-opening simulator consistently with that output. With a secret uniform independent authentication key $D$, the setup offset has the distribution required by the base simulation. The tag conversion adds no opening of $y$. Replacing the ideal check with the manuscript's batched check adds a soundness error bounded by $(b+1)/2^{256}$ for batch size $b$, in addition to the base authentication errors.

## Corrupted server

The simulator extracts the server's keys through the ideal setup interface, initializes the ideal functionality with $k$, and uses a dummy client input. The commitments hide that input. The ideal quadratic check reveals no witness. For every fixed $u$, the map $r\mapsto u+\Psi^{-1}r$ is a bijection, so the binary opening is uniform and independent of $u$. The base integrity checks govern inconsistent tags or openings and the resulting abort. Consuming preprocessing before online I/O preserves the fresh-mask premise after an abort. These two simulations give the stated evaluation guarantee under the inherited interfaces. They do not establish the PRF assumption, adaptive security, or side-channel security of an implementation.

**Source.** Theorem 7 and Appendix C of DOOM proof manuscript revision `508dc27e50289f001049459b74e37c54bd2ea51b`. [Executable algebra checks](protocol_checks.py) · [Implementation test evidence](BENCHMARKS.md)
