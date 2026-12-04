The Simplified Transformer block represented as:

$$
Attention
\rightarrow
Add\&Norm
\rightarrow
FFN
\rightarrow
Add\&Norm
$$

First:

$$
A = MultiHeadAttention(X)
$$

Residual + normalization:

$$
Z = LayerNorm(X+A)
$$

Feed-forward:

$$
F = FFN(Z)
$$

Second residual + normalization:

$$
Output = LayerNorm(Z+F)
$$

Therefore, the simplified complete Transformer block is:

$$
Output
=
LayerNorm
\left(
Z+FFN(Z)
\right)
$$

where:

$$
Z
=
LayerNorm
\left(
X+MultiHeadAttention(X)
\right)
$$