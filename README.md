# NIST PQC Round 2 Small-Prime Signature Circuits (CROSS, LESS, SDitH, & PERK): Zero-NOT Boolean Netlists over $\mathbb{F}_{127}$, $\mathbb{F}_{251}$, $\mathbb{F}_{509}$, and $\mathbb{F}_{1021}$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25139694.svg)](https://doi.org/10.5281/zenodo.25139694)

Forty-four verified **unmasked** straight-line Boolean circuits strictly over the 2-input gate basis `{AND, XOR, XNOR}` (**`0` NOT gates, `0` dead gates**, including **`9`** circuits strictly over pure `{AND, XOR}` with `0` XNOR gates) implementing the core finite-field arithmetic and restricted-group exponentiation primitives of four **NIST Additional Digital Signatures Round 2** candidates *(note: the netlists themselves are unmasked combinational circuits designed as low-AND, low-AND-depth building blocks for Boolean masking such as ISW/DOM/HPC or MPC/garbled-circuit protocols, not pre-masked gadgets)*:

- **CROSS (R-SDP)** & **LESS** over the Mersenne prime field $\mathbb{F}_{127}$ ($p = 2^7 - 1$, restricted subgroup $E = \langle 2 \rangle \subset \mathbb{F}_{127}^\times$ of order $z = 7$).
- **SDitH** over the sparse pseudo-Mersenne prime field $\mathbb{F}_{251}$ ($p = 2^8 - 5$).
- **CROSS (R-SDP(G))** over the sparse pseudo-Mersenne prime field $\mathbb{F}_{509}$ ($p = 2^9 - 3$, restricted subgroup $E = \langle 16 \rangle \subset \mathbb{F}_{509}^\times$ of order $z = 127$).
- **PERK** over the sparse pseudo-Mersenne prime field $\mathbb{F}_{1021}$ ($p = 2^{10} - 3$).

Every circuit in this release is **100% exhaustively verified** across its entire valid input domain—including all `16,129` pairs for $\mathbb{F}_{127}$, all `63,001` pairs for $\mathbb{F}_{251}$, all `259,081` pairs for $\mathbb{F}_{509}$, and all `1,042,441` pairs for $\mathbb{F}_{1021}$—using exact bit-sliced evaluation with mandatory last-gate mutation controls.

## Headline Verified Metrics

- **Mersenne Prime $\mathbb{F}_{127}$ ($p = 2^7 - 1$, CROSS R-SDP & LESS — `12` circuits, `9` strictly pure `{AND, XOR}`):**
  - `gf127_add` / `gf127_sub`: **`19`** / **`19`** ANDs (`min_and`) and **`AD = 5`** (`min_ad`, `GD = 10` / `12`, `31` ANDs).
  - `gf127_mul`: **`103`** ANDs (`min_and`, `276` gates, `AD = 17`) vs **`AD = 9`** (`min_ad`, `115` ANDs, `GD = 21`) — both strictly pure `{AND, XOR}`.
  - `gf127_sqr`: **`54`** ANDs (`min_and`, `AD = 16`) vs **`AD = 8`** (`min_ad`, `66` ANDs, `GD = 17`) — both strictly pure `{AND, XOR}`.
  - `gf127_inv` ($a^{-1} = a^{125} \bmod 127$, $0 \mapsto 0$): **`585`** ANDs (`min_and`) vs **`AD = 75`** (`min_ad`, `741` ANDs) via an exact `6S + 3M` addition chain with deferred Mersenne canonicalization — both strictly pure `{AND, XOR}`.
  - **CROSS R-SDP restricted group ($g = 2$, $z = 7$):** `cross_gf127_exp2` ($e \mapsto 2^e \bmod 127$) uses **`4`** ANDs (`AD = 2`, `10` gates, `GD = 5`); secret scaling `cross_gf127_mul_exp2` ($(x, e) \mapsto x \cdot 2^e \bmod 127$) uses **`21`** ANDs (`AD = 3`, `63` gates, `GD = 9`, strictly pure `{AND, XOR}`).
- **Pseudo-Mersenne $\mathbb{F}_{251}$ ($p = 2^8 - 5$, SDitH — `10` circuits):**
  - `gf251_add` / `gf251_sub`: **`22`** / **`21`** ANDs (`min_and`) and **`AD = 6`** / **`5`** (`min_ad`).
  - `gf251_mul` / `gf251_sqr`: **`181`** / **`109`** ANDs (`min_and`) and **`AD = 19`** / **`17`** (`min_ad`).
  - `gf251_inv` ($a^{-1} = a^{249} \bmod 251$, `6S + 4M` chain): **`1,378`** ANDs (`min_and`) and **`AD = 178`** (`min_ad`, `1,418` ANDs).
- **Pseudo-Mersenne $\mathbb{F}_{509}$ ($p = 2^9 - 3$, CROSS R-SDP(G) — `12` circuits):**
  - `gf509_mul` / `gf509_sqr`: **`218`** / **`125`** ANDs (`min_and`) and **`AD = 16`** / **`14`** (`min_ad`).
  - `gf509_inv` ($a^{-1} = a^{507} \bmod 509$, `8S + 4M` chain): **`1,872`** ANDs (`min_and`) and **`AD = 176`** (`min_ad`).
  - **CROSS R-SDP(G) restricted group ($g = 16$, $z = 127$):** `cross_gf509_exp16` ($e \mapsto 16^e \bmod 509$) uses **`427`** ANDs (`min_and`) and **`AD = 74`** (`min_ad`, `503` ANDs).
- **Pseudo-Mersenne $\mathbb{F}_{1021}$ ($p = 2^{10} - 3$, PERK — `10` circuits):**
  - `gf1021_mul` / `gf1021_sqr`: **`268`** / **`151`** ANDs (`min_and`) and **`AD = 15`** / **`14`** (`min_ad`).
  - `gf1021_inv` ($a^{-1} = a^{1019} \bmod 1021$, `9S + 4M` chain): **`2,431`** ANDs (`min_and`) and **`AD = 186`** (`min_ad`).

## Complete Verified Circuit Tables

All metrics below are generated programmatically from `circuits/index.json` (`0` NOT gates and `0` dead gates across all `44` circuits).

### 1. $\mathbb{F}_{127}$ ($p = 2^7 - 1$) — CROSS (R-SDP) & LESS

| Circuit | I/O Bits | Profile | `#AND` | `AD` | Total Gates | `#XOR` | `#XNOR` | `#NOT` | `GD` | Verification |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `gf127_add_min_and` | `14 -> 7` | `min_and` | **`19`** | **`13`** | `52` | `33` | `0` | `0` | `27` | exhaustive 16,129/16,129 |
| `gf127_sub_min_and` | `14 -> 7` | `min_and` | **`19`** | **`13`** | `54` | `27` | `8` | `0` | `29` | exhaustive 16,129/16,129 |
| `gf127_mul_min_and` | `14 -> 7` | `min_and` | **`103`** | **`17`** | `276` | `173` | `0` | `0` | `38` | exhaustive 16,129/16,129 |
| `gf127_sqr_min_and` | `7 -> 7` | `min_and` | **`54`** | **`16`** | `143` | `89` | `0` | `0` | `34` | exhaustive 127/127 |
| `gf127_inv_min_and` | `7 -> 7` | `min_and` | **`585`** | **`139`** | `1,630` | `1,045` | `0` | `0` | `299` | exhaustive 127/127 |
| `gf127_add_min_ad` | `14 -> 7` | `min_ad` | **`31`** | **`5`** | `61` | `30` | `0` | `0` | `10` | exhaustive 16,129/16,129 |
| `gf127_sub_min_ad` | `14 -> 7` | `min_ad` | **`31`** | **`5`** | `69` | `30` | `8` | `0` | `12` | exhaustive 16,129/16,129 |
| `gf127_mul_min_ad` | `14 -> 7` | `min_ad` | **`115`** | **`9`** | `285` | `170` | `0` | `0` | `21` | exhaustive 16,129/16,129 |
| `gf127_sqr_min_ad` | `7 -> 7` | `min_ad` | **`66`** | **`8`** | `152` | `86` | `0` | `0` | `17` | exhaustive 127/127 |
| `gf127_inv_min_ad` | `7 -> 7` | `min_ad` | **`741`** | **`75`** | `1,767` | `1,026` | `0` | `0` | `165` | exhaustive 127/127 |
| `cross_gf127_exp2` | `3 -> 7` | `exact` | **`4`** | **`2`** | `10` | `5` | `1` | `0` | `5` | exhaustive 7/7 |
| `cross_gf127_mul_exp2` | `10 -> 7` | `exact` | **`21`** | **`3`** | `63` | `42` | `0` | `0` | `9` | exhaustive 889/889 |

### 2. $\mathbb{F}_{251}$ ($p = 2^8 - 5$) — SDitH

| Circuit | I/O Bits | Profile | `#AND` | `AD` | Total Gates | `#XOR` | `#XNOR` | `#NOT` | `GD` | Verification |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `gf251_add_min_and` | `16 -> 8` | `min_and` | **`22`** | **`9`** | `78` | `52` | `4` | `0` | `25` | exhaustive 63,001/63,001 |
| `gf251_sub_min_and` | `16 -> 8` | `min_and` | **`21`** | **`9`** | `82` | `42` | `19` | `0` | `26` | exhaustive 63,001/63,001 |
| `gf251_mul_min_and` | `16 -> 8` | `min_and` | **`181`** | **`24`** | `582` | `396` | `5` | `0` | `56` | exhaustive 63,001/63,001 |
| `gf251_sqr_min_and` | `8 -> 8` | `min_and` | **`109`** | **`22`** | `366` | `252` | `5` | `0` | `51` | exhaustive 251/251 |
| `gf251_add_min_ad` | `16 -> 8` | `min_ad` | **`53`** | **`6`** | `128` | `69` | `6` | `0` | `13` | exhaustive 63,001/63,001 |
| `gf251_sub_min_ad` | `16 -> 8` | `min_ad` | **`54`** | **`5`** | `142` | `74` | `14` | `0` | `14` | exhaustive 63,001/63,001 |
| `gf251_mul_min_ad` | `16 -> 8` | `min_ad` | **`185`** | **`19`** | `579` | `389` | `5` | `0` | `52` | exhaustive 63,001/63,001 |
| `gf251_sqr_min_ad` | `8 -> 8` | `min_ad` | **`113`** | **`17`** | `363` | `245` | `5` | `0` | `47` | exhaustive 251/251 |
| `gf251_inv_min_and` | `8 -> 8` | `min_and` | **`1,378`** | **`228`** | `4,515` | `3,096` | `41` | `0` | `530` | exhaustive 251/251 |
| `gf251_inv_min_ad` | `8 -> 8` | `min_ad` | **`1,418`** | **`178`** | `4,485` | `3,026` | `41` | `0` | `481` | exhaustive 251/251 |

### 3. $\mathbb{F}_{509}$ ($p = 2^9 - 3$) — CROSS (R-SDP(G))

| Circuit | I/O Bits | Profile | `#AND` | `AD` | Total Gates | `#XOR` | `#XNOR` | `#NOT` | `GD` | Verification |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `gf509_add_min_and` | `18 -> 9` | `min_and` | **`25`** | **`10`** | `88` | `58` | `5` | `0` | `28` | exhaustive 259,081/259,081 |
| `gf509_sub_min_and` | `18 -> 9` | `min_and` | **`24`** | **`10`** | `91` | `48` | `19` | `0` | `29` | exhaustive 259,081/259,081 |
| `gf509_mul_min_and` | `18 -> 9` | `min_and` | **`218`** | **`26`** | `703` | `479` | `6` | `0` | `60` | exhaustive 259,081/259,081 |
| `gf509_sqr_min_and` | `9 -> 9` | `min_and` | **`125`** | **`24`** | `417` | `286` | `6` | `0` | `55` | exhaustive 509/509 |
| `cross_gf509_exp16_min_and` | `7 -> 9` | `min_and` | **`427`** | **`123`** | `1,632` | `1,178` | `27` | `0` | `264` | exhaustive 127/127 |
| `gf509_add_min_ad` | `18 -> 9` | `min_ad` | **`60`** | **`7`** | `145` | `79` | `6` | `0` | `16` | exhaustive 259,081/259,081 |
| `gf509_sub_min_ad` | `18 -> 9` | `min_ad` | **`65`** | **`6`** | `170` | `88` | `17` | `0` | `14` | exhaustive 259,081/259,081 |
| `gf509_mul_min_ad` | `18 -> 9` | `min_ad` | **`266`** | **`16`** | `799` | `518` | `15` | `0` | `38` | exhaustive 259,081/259,081 |
| `gf509_sqr_min_ad` | `9 -> 9` | `min_ad` | **`173`** | **`14`** | `513` | `325` | `15` | `0` | `33` | exhaustive 509/509 |
| `cross_gf509_exp16_min_ad` | `7 -> 9` | `min_ad` | **`503`** | **`74`** | `1,736` | `1,205` | `28` | `0` | `182` | exhaustive 127/127 |
| `gf509_inv_min_and` | `9 -> 9` | `min_and` | **`1,872`** | **`296`** | `6,137` | `4,204` | `61` | `0` | `680` | exhaustive 509/509 |
| `gf509_inv_min_ad` | `9 -> 9` | `min_ad` | **`2,448`** | **`176`** | `7,289` | `4,672` | `169` | `0` | `416` | exhaustive 509/509 |

### 4. $\mathbb{F}_{1021}$ ($p = 2^{10} - 3$) — PERK

| Circuit | I/O Bits | Profile | `#AND` | `AD` | Total Gates | `#XOR` | `#XNOR` | `#NOT` | `GD` | Verification |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `gf1021_add_min_and` | `20 -> 10` | `min_and` | **`28`** | **`11`** | `98` | `65` | `5` | `0` | `31` | exhaustive 1,042,441/1,042,441 |
| `gf1021_sub_min_and` | `20 -> 10` | `min_and` | **`27`** | **`11`** | `102` | `54` | `21` | `0` | `32` | exhaustive 1,042,441/1,042,441 |
| `gf1021_mul_min_and` | `20 -> 10` | `min_and` | **`268`** | **`28`** | `867` | `593` | `6` | `0` | `63` | exhaustive 1,042,441/1,042,441 |
| `gf1021_sqr_min_and` | `10 -> 10` | `min_and` | **`151`** | **`26`** | `504` | `347` | `6` | `0` | `60` | exhaustive 1,021/1,021 |
| `gf1021_inv_min_and` | `10 -> 10` | `min_and` | **`2,431`** | **`346`** | `7,992` | `5,495` | `66` | `0` | `792` | exhaustive 1,021/1,021 |
| `gf1021_add_min_ad` | `20 -> 10` | `min_ad` | **`67`** | **`7`** | `161` | `88` | `6` | `0` | `16` | exhaustive 1,042,441/1,042,441 |
| `gf1021_sub_min_ad` | `20 -> 10` | `min_ad` | **`73`** | **`6`** | `191` | `99` | `19` | `0` | `16` | exhaustive 1,042,441/1,042,441 |
| `gf1021_mul_min_ad` | `20 -> 10` | `min_ad` | **`321`** | **`15`** | `973` | `637` | `15` | `0` | `37` | exhaustive 1,042,441/1,042,441 |
| `gf1021_sqr_min_ad` | `10 -> 10` | `min_ad` | **`204`** | **`14`** | `610` | `391` | `15` | `0` | `34` | exhaustive 1,021/1,021 |
| `gf1021_inv_min_ad` | `10 -> 10` | `min_ad` | **`3,120`** | **`186`** | `9,370` | `6,067` | `183` | `0` | `454` | exhaustive 1,021/1,021 |

> **Bit-ordering convention:** Every field element and exponent is encoded in unsigned little-endian (LSB-first) bit order (`bit 0` is the least significant bit). For binary operations, operands are concatenated as `a[0..k-1] || b[0..k-1]` (or `x[0..6] || e[0..2]` for `cross_gf127_mul_exp2`). For `inv`, `0` maps to `0` and every $a \in \{1, \dots, p-1\}$ maps to $a^{-1} = a^{p-2} \bmod p$.

## Algebraic Constructions

1. **End-Around-Carry Parallel-Prefix Addition & Subtraction in $\mathbb{F}_{127}$ ($p = 2^7 - 1$):**
   For $a, b \in [0, 126]$, $a + b \ge 127 \iff a + b + 1 \ge 128$, and whenever $a + b \ge 127$, $(a + b) \bmod 127 = (a + b + 1) \bmod 128$. Letting $(P_i, G_i) = (a_i \oplus b_i, a_i \land b_i)$ and $(P_{i:0}, G_{i:0})$ denote the Sklansky prefix propagate/generate pairs, mutual exclusivity $G_{i:0} \land P_{i:0} = 0$ gives the single overflow/canonicalization selector $\mathrm{sel} = G_{6:0} \oplus P_{6:0}$ (handling both $\ge 128$ and exact `127 -> 0` simultaneously) and output bits
   $$s_0 = P_0 \oplus \mathrm{sel}, \qquad s_i = P_i \oplus G_{i-1:0} \oplus (\mathrm{sel} \land P_{i-1:0}) \quad (1 \le i \le 6),$$
   requiring only `6` mux AND gates and `+1` AND-depth beyond a single 7-bit prefix adder (`AD = 5`, `0` XNOR, `0` NOT). Subtraction uses $-b \equiv 127 - b = \overline{b} \pmod{127}$, reducing $(a - b) \bmod 127$ identically to $(a + \overline{b}) \bmod 127$ across all `16,129` pairs with the same AND count and AND depth.
2. **Cyclic Mersenne Bit-Heap Folding & Deferred Canonicalization in $\mathbb{F}_{127}$:**
   Because $2^7 \equiv 1 \pmod{127}$, every partial product $a_i b_j$ wraps directly into column $(i + j) \bmod 7$ (height `7`), and squaring places $a_i^2 = a_i$ in column $2i \bmod 7$ (`0` ANDs) plus `21` off-diagonal products $a_i a_j$ ($i < j$) in column $(i + j + 1) \bmod 7$ (height `4`). Arrival-sorted 1-AND 3:2 full adders compress the cyclic heap with carry wraparound from column `6` to column `0` down to two 7-bit words summed by a single `gf127_add`. Inside `gf127_inv`, all `9` intermediate squarings/multiplications in the `6S + 3M` addition chain $[1, 2, 4, 5, 10, 20, 25, 50, 100, 125]$ remain in redundant $[0, 127]$ representation (where `0` and `127` both represent $0 \bmod 127$), deferring canonicalization to the final multiplication.
3. **CROSS Restricted-Group Exponentiation Gadgets:**
   - For CROSS R-SDP ($p = 127$, $g = 2$, $z = 7$), `cross_gf127_exp2` decodes $e \in [0, 6]$ to one-hot $2^e$ in `4` AND gates (`AD = 2`), and `cross_gf127_mul_exp2` computes $x \cdot 2^e \bmod 127$ as a 3-stage 7-bit cyclic barrel shift (`21` ANDs, `AD = 3`, strictly pure `{AND, XOR}`).
   - For CROSS R-SDP(G) ($p = 509$, $g = 16$, $z = 127$), `cross_gf509_exp16` initializes $16^{e_0 + 2 e_1} \bmod 509 \in \{1, 16, 256, 25\}$ (`1` AND) and multiplies conditionally by the five fixed constants $16^{2^j} \bmod 509$ ($j = 2, \dots, 6$) using zero-partial-product-AND constant-folded bit-heaps.
4. **Sparse Pseudo-Mersenne Folding ($p = 2^k - c$, $c \in \{3, 5\}$) & Exact Inversion Addition Chains:**
   For $\mathbb{F}_{251}$ ($2^8 \equiv 5$), $\mathbb{F}_{509}$ ($2^9 \equiv 3$), and $\mathbb{F}_{1021}$ ($2^{10} \equiv 3$), upper partial products at weight $2^m$ ($m \ge k$) are folded directly into the low $k$ columns via $2^m \bmod p$. For `min_ad`, 2-stage bit-heap compression with cyclic carry wrap ($2^k \mapsto c$, terminating strictly by lexicographic decrease of $(\sum h_j 2^j, \sum h_j)$) produces two $k$-bit rows $u, v$ with $u + v \le 2^{k+1} - 2 < 3p$, resolved in one parallel stage evaluating $u + v$, $u + v + c$, and $u + v + 2c$ via 3:2 CSA + Sklansky prefix adders. Field inversions use minimum-multiplication addition chains:
   - $\mathbb{F}_{127}$ ($e = 125$, `6S + 3M`): `[1, 2, 4, 5, 10, 20, 25, 50, 100, 125]`
   - $\mathbb{F}_{251}$ ($e = 249$, `6S + 4M`): `[1, 2, 4, 8, 16, 17, 33, 66, 83, 166, 249]`
   - $\mathbb{F}_{509}$ ($e = 507$, `8S + 4M`): `[1, 2, 4, 8, 16, 32, 64, 128, 160, 168, 169, 338, 507]`
   - $\mathbb{F}_{1021}$ ($e = 1019$, `9S + 4M`): `[1, 2, 4, 8, 16, 32, 33, 66, 99, 198, 230, 460, 920, 1019]`

## Prior-Art Context & Scope Note

- **Public Circuit Catalogs:** Neither the NIST Circuit Complexity Project (`usnistgov/Circuits`) nor the Bristol Fashion MPC-Circuits catalog publishes straight-line Boolean circuits for $\mathbb{F}_{127}$, $\mathbb{F}_{251}$, $\mathbb{F}_{509}$, or $\mathbb{F}_{1021}$ arithmetic or CROSS/LESS/SDitH/PERK primitives.
- **Related Side-Channel / Hardware Literature:** Higher-order masking of CROSS (e.g., IACR ePrint `2026/2278`), hardware implementations of SDitH (ePrint `2024/069`), and optimizations of LESS (ePrint `2025/1424`) and PERK primarily work with arithmetic masking, lookup tables, or word-level hardware datapaths rather than standalone zero-NOT 2-input Boolean netlists. The circuits here instantiate standard modular-arithmetic techniques (Wallace carry-save trees, Sklansky parallel-prefix adders, end-around-carry Mersenne reduction, and Fermat addition chains) as concrete, self-contained, exhaustively verified zero-NOT netlists. No claim of global gate-count or depth optimality is made for any circuit in this release.

## Independent Verification

Run the standalone zero-dependency verifier and checksum manifest:

```bash
sha256sum -c SHA256SUMS
python3 verify_pqc_prime_circuits.py
```

`verify_pqc_prime_circuits.py` checks SHA-256 hashes against `circuits/index.json`, verifies exact gate counts (`0` NOT, `0` dead gates) and depths (`GD`, `AD`), exhaustively tests all `44` circuits across 100% of their valid domains (up to `1,042,441` input pairs for $\mathbb{F}_{1021}$), and verifies `44/44` last-gate mutation controls.

## References

- **CROSS (NIST PQC Additional Digital Signatures Round 2):** M. Baldi, A. Barenghi, S. Bitzer, P. Karl, F. Manganiello, A. Pavoni, G. Pelosi, P. Santini, J. Schupp, F. Slaughter, A. Wachter-Zeh, V. Weger, *CROSS: Codes and Restricted Objects Signature Scheme*, NIST Round 2 specification, 2025.
- **LESS (NIST PQC Additional Digital Signatures Round 2):** M. Baldi, A. Barenghi, J.-F. Biasse, E. Persichetti, G. Pelosi, P. Santini, *LESS: Linear Equivalence Signature Scheme*, NIST Round 2 specification, 2025.
- **SDitH (NIST PQC Additional Digital Signatures Round 2):** C. Aguilar Melchor, T. Feneuil, N. Gama, S. Gueron, J. Howe, D. Joseph, A. Joux, E. Persichetti, T. H. Randrianarisoa, M. Rivain, D. Yue, *SDitH: Syndrome Decoding in the Head*, NIST Round 2 specification, 2025.
- **PERK (NIST PQC Additional Digital Signatures Round 2):** N. Aaraj, S. Bettaieb, L. Bidoux, A. Budroni, V. Dyseryn, A. Esser, T. Feneuil, P. Gaborit, M. Kulkarni, V. Mateu, M. Palumbi, L. Perret, J.-P. Tillich, *PERK: Permuted Kernel Signature Scheme*, NIST Round 2 specification, 2025.
- **Related Hardware/Masking Context:** *Masked CROSS: Masking the CROSS Digital Signature Scheme at Arbitrary Order*, IACR ePrint 2026/2278; *SDitH in Hardware*, IACR ePrint 2024/069; *LESS is Even More: Optimizing Digital Signatures from Code Equivalence*, IACR ePrint 2025/1424.
- **Classical Circuit Primitives:** C. S. Wallace, *A Suggestion for a Fast Multiplier*, IEEE Trans. Electronic Computers, 1964; J. Sklansky, *Conditional-Sum Addition Logic*, IRE Trans. Electronic Computers, 1960.

## License

Released under the [MIT License](LICENSE).
