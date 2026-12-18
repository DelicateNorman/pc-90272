# Controlling rows and columns

Let $k(x,u)=(1+|x-u|)^{-1}$. For a fixed component candidate $U$ write
$$
 R(U)=\left\{x\in U\cap B:
 \sum_{u\in U\cap W}k(x,u)\le H\right\},
 \qquad H=A r\log(2r)
$$
where $A\ge1$ will be a sufficiently large constant. Here $R$ is a set, unrelated to the partition function ratio in the first proof. Let $I_x$ indicate that $C_x$ is marked and $x\in R(C_x)$.

For $x,u\in W$, switching, the infrared bound and the covariance upper comparison give, as on p. 5,
$$
 P(u\in C_x)\le C\big[k(x,u)^2+M^2 k(x,u)\big].
$$
This includes $u=x$. Multiply by $k(x,u)$ and sum: shells at distance $j$ have at most $C(1+j)^2$ vertices, so
$$
 \mathbb E\sum_{u\in C_x\cap W}k(x,u)
 \le C\big(\log(2r)+M^2r\big).
$$
By Markov and (2), for $x\in B$,
$$
 \tfrac12 m_{2L}^2\le \mathbb E I_x+\tfrac CA (1/r+M^2). \tag{A}
$$

## A deterministic matrix estimate

Index columns by edges $(u,v)$ of $W$ oriented from $U$ to $W\setminus U$, rows by $x\in R(U)$ and put $K_{x,(u,v)}=k(x,u)$. Row sums are at most $6H$. Column sums are at most $2H$: unless there are no rows, take $x_0\in R(U)$ closest to $u$. For every row $x$,
$$
 |x-x_0|\le2|x-u|,\quad k(x,u)\le2k(x,x_0).
$$
Now sum and use the test at $x_0$, since every row lies in $U\cap W$. No test at $u$ is required. Applying Cauchy–Schwarz with weights $K$ row by row, then summing the columns, gives for any real vector $b$
$$
 \sum_x (Kb)_x^2\le6H\sum_{x,e}K_{x,e}b_e^2
 \le 12H^2\sum_e b_e^2 . \tag{B}
$$
