# Walsh rigidity replaces the final eight-point enumeration

**Scope:** the four final configurations in the support-13, exact-maximum-14/15, at-most-93-point Round-11 certificate. The original 27-role classification and 96 earlier projected-period rejections remain upstream dependencies. This result does not prove the unrestricted 94-point bound.

## General theorem

Work in \(V=\mathbb F_2^n\), \(|V|=N\). Let \(A\subseteq V\) have \(a\) points and \(D\subseteq V\setminus\{0\}\) contain \(k\) directions. Write \(p_A(d)\) for the number of unordered pairs in \(A\) of difference \(d\), and \(e_D(A)=\sum_{d\in D}p_A(d)\). Define Walsh coefficients and Cayley eigenvalues by

$$
F_\chi=\sum_{x\in A}(-1)^{\chi\cdot x},
\qquad
\lambda_\chi=\sum_{d\in D}(-1)^{\chi\cdot d}.
$$

Fourier orthogonality and Parseval imply the exact identity

$$
2Ne_D(A)=\sum_\chi\lambda_\chi F_\chi^2,
\quad F_0=a,\quad \sum_\chi F_\chi^2=Na.
$$

Suppose that among nontrivial characters there is a **unique** highest eigenvalue \(\lambda_1\) at \(\chi_*\), and all the other eigenvalues are at most \(\lambda_2<\lambda_1\). Since \(F_{\chi_*}^2\le a^2\),

$$
2Ne_D(A)\le ka^2+\lambda_2(Na-a^2)
                 +(\lambda_1-\lambda_2)F_{\chi_*}^2
          \le \lambda_2Na+(k+\lambda_1-2\lambda_2)a^2.
$$

If equality holds at the last step, \(F_{\chi_*}^2=a^2\). Hence all \(a\) points lie in one coset of the index-two hyperplane \(\ker\chi_*\), and **every \(\chi_*\)-odd direction has zero pair count**. Therefore, whenever \(rk\) equals the edge upper bound and \(D\) contains a \(\chi_*\)-odd direction, no \(a\)-point set can have \(p_A(d)\ge r\) for every \(d\in D\).

## Four exact certificates

| Set | Directions \(D\) | \(\chi_*\) | Two odd directions |
|---|---|---:|---|
| 1 | 7, 19, 21, 22, 25, 26, 27, 31 | 15 | 7, 27 |
| 2 | 7, 16, 17, 18, 20, 24, 29, 30 | 31 | 7, 16 |
| 3 | 11, 19, 21, 22, 23, 25, 26, 31 | 15 | 11, 23 |
| 4 | 11, 16, 17, 18, 20, 24, 29, 30 | 31 | 11, 16 |

The character eigenvalues have the same exact histogram in each case:

| Eigenvalue | -6 | -4 | -2 | 0 | 2 | 4 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Multiplicity | 2 | 3 | 4 | 11 | 10 | 1 | 1 |

For \(N=32,a=k=8,\lambda_1=4,\lambda_2=2\),

$$
64e_D(A)\le 8\cdot64+4u+2(192-u)
          =896+2u\le1024,\quad u=F_{\chi_*}^2\le64.
$$

Thus \(e_D(A)\le16\). Eight requirements \(p_A(d)\ge2\) would force equality. But equality places \(A\) in one \(\chi_*\)-halfspace, making the two indicated \(p_A(d)\) zero: contradiction. This is a **written proof** with only a 32-character finite certificate, not a new SAT or multi-million-set search.

Each direction set is linearly equivalent to set 1. The images of basis \(1,2,4,8,16\) for the four maps are, respectively:

    (1,2,4,8,16)
    (4,14,13,1,27)
    (13,14,8,4,16)
    (8,14,13,1,23)

Each row defines an invertible \(\mathbb F_2\)-linear map carrying set 1 to the indicated set. These maps are also checked exactly.

## Replay and limits

Run python research/round11/verify_walsh_eight.py with standard Python 3.10+. It checks the eigenvalue histogram, the distinguished character and its two odd directions, each invertible linear transport, and the exact bound. The earlier full brute-force audit checked 2,629,575 translated eight-point sets and found a stronger numerical maximum of six qualifying directions. The present analytic lemma asserts only that all eight cannot qualify; **that is sufficient to contradict each of the final four records**. Keep the brute check for independent validation; do not confuse this lemma with closure of the remaining 30 profile cells or a general 94-point theorem.

## Sharpness and complete extremizer classification

The upper bound (e_D(A)\le16) is **sharp**, even though all eight pair requirements remain impossible. The independent script `verify_walsh_sharpness.py` searches both \(\chi_*\)-halfspaces, \(2\binom{16}{8}=25,740\) eight-point subsets per direction set. For every one of the four sets it finds exactly **12** maximizers of total edge count 16, and verifies that each is an affine three-dimensional subspace of \(\mathbb F_2^5\). Six lie in each halfspace. An example for set 1 is

    {0,3,12,15,21,22,25,26}.

This is an *exhaustive finite equality-case result* conditional only on the proved Fourier saturation reduction. The script's 25,740 tests are not a second proof of the general Fourier inequality: that inequality is proved algebraically above. The equality classification is stronger geometry, not needed for the four nonexistence conclusions. All 12 maximizers miss the required two cross-halfspace directions, so none satisfies the eight two-pair constraints.

Run `python research/round11/verify_walsh_sharpness.py` after running the 32-character validator. This smaller audit supersedes the need to brute-force 2,629,575 translated sets for the stated obstruction, while the older enumeration remains useful as an independent numerical control.
