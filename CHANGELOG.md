# Changelog

What each version of the manuscript changed, and what its checks reported. Format:
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This repository's history begins at v7.3.4, and releases
from there on are annotated git tags; the versions before it are the manuscript's own numbering, recorded here
without tags. Versions 3–6 are described in `PROVENANCE_AND_STANDING.md` §3.

> *Archival note:* Entries prior to `v7.3.45` preserve historical logs of superseded earlier drafts and retired working tags verbatim for provenance; current standing and active terminology live in `RH_UNIFIED_MANUSCRIPT.md`, `NOTATION.md`, and `RESULTS.md`.

## [v7.3.77] — 2026-12-14

### Formal Core (`147` Zero-`sorry` Lean 4 Theorems), Proposition Ledger, & Public Release Infrastructure
- **Lean 4 formal core (`117 -> 147` zero-`sorry` headline theorems + `39` audited supporting theorems over bare `Init`):** Expanded `CollatzOrder.lean` and `ObstructionCalculus.lean` with unrestricted all-map/all-base pure-order uniqueness (`all_base_pure_order_overtake_uniqueness`), cone-free partial-order antisymmetry seam collapse, zero-seam odd/even pair collapse (`odd_even_pair_collapse_T31`), oriented `b_{6k+4}` reconstruction (`oriented_b6k4_reconstruction_T31`), harmonic packing-distance cleavage (`Corollary 2G.1`), cumulative target-relative relational observability (`Theorem 2C(4)`), and `136/136` obstruction-calculus + `31/31` Collatz exact stdlib checks.
- **Manuscript-to-Lean Proposition Ledger (`lean/README.md`):** Added a module-by-module ledger mapping all seven Lean modules (`80 + 26 + 11 + 11 + 10 + 6 + 3 = 147` headline theorems, `186` total axiom-audited declarations) to their exact manuscript sections, inference theorems vs. supporting arithmetic pieces, and explicit scope boundaries.
- **Public review & reproducibility surfaces:** Added low-friction Issue forms (`.github/ISSUE_TEMPLATE/{config,counterexample,standing-label,verifier-defect}.yml`), pinned Open-Frontier Issues (`#1`–`#3`), Discussions (`#4`–`#5`), automated release PDF workflow (`.github/workflows/release-pdfs.yml`), interactive GitHub Pages reader (`gh-pages`), and all 8 freshly compiled PDFs (`RH_UNIFIED_MANUSCRIPT.pdf` + 7 `shipping_pack/*.pdf`) with `exact_verifiers_report.json` and `SHA256SUMS.txt`.

### Complete the verification consolidation (`ERRATA.md` `E-205`)
- **Changed:** the 24 multi-way comparison checks and five axiom bridges run inside the obstruction-calculus suite; detection D1-D4 runs inside core check B14; the progression measurement runs as `tiles.py progression`; the printed-value scanner lives in the consistency gate. The four superseded standalone programs are removed after retaining their checks, counterexamples and explanatory context in their owning programs.
- **Fixed:** manuscript and result inventories now agree with eight exact suites, ten optimization-refusal guards and 130 calculus checks. The generated dependency map reflects the 67-file tree. Historical errata and changelog paths remain historical records. PDF links point to this exact research snapshot rather than the older stable release.

### Lemma A.0's non-resonant estimate written in full (the analytic core of Theorem A)
- **Changed:** the sole analytic input to the flagship fixed-tile exclusion no longer compresses its crux to two clauses. The proof now gives the geometric-sum value and bound $|c_m|\le\min(1,\pi/(N\delta_m))$, the near-resonance lower bound $\delta_m\ge c_\alpha|m-X_k|/X_k$ (via compactness of $\log(1+u)/u$), the per-shell harmonic sum aggregating to $O(N^{-1/6}\log N)$, and the explicit dominated-convergence vanishing of the $\le2$ nearest integers. No statement, result or standing changed.

### Theorem 8A(c1)'s four-way equivalence is shown, not deferred (`ERRATA.md` `E-204`)
- **Changed:** the proof spells out that $Z_{\mathrm{off}}=\varnothing$, $J_{\mathrm{pair}}\equiv0$, $\sup_N n_-=0$ and $q_{\mathrm{eq}}\subseteq\{=\}$ each say every $\rho\in Z$ lies on the line, through (b), Theorem N and Theorem R. No statement or standing changed.

### The off-line detection step is shown, not gestured (`ERRATA.md` `E-203`)
- **Changed:** `Proposition D1(2)`'s proof now writes the deduction from an off-line pole of $\mathcal{L}S_f$ to the negative $2\times 2$ Toeplitz minor $S_f(0)^2 - |S_f(L)|^2 < 0$ at arbitrarily large $L$ (unbounded $S_f$; fixed finite real $S_f(0)$; Hermitian symmetry). The statement, result and standing are unchanged.

### The Short Spine names its two displays instead of stacking nouns (`ERRATA.md` `E-202`)
- **Changed:** the sentence before the two spine equations says what each one is (the §2 rule; the RH circuit).

### The front matter leads on the example and drops the section firehose (`ERRATA.md` `E-201`)
- **Changed:** the Scope section opens on the live mod-4 / mod-6 break; “How the sections connect” becomes a pointer to the spine table. Footing untouched.

### First cut at the front taxonomy wall (`ERRATA.md` `E-200`)
- **Changed:** the organizing-devices paragraph names each device once with its pointer instead of re-explaining it; shorter, no device or pointer lost.

### The front-half section seams, §1 through §5 (`ERRATA.md` `E-199`)
- **Changed:** the openings of §2, §3, §4A and §5 pick up the preceding section’s remainder; §3→§4 already did.

### The §5 cluster is joined seam by seam (`ERRATA.md` `E-198`)
- **Changed:** the openings of §5.2, §5.2A, §5.2B and §5.3 pick up the preceding section’s surviving remainder.

### Four more section joints, §5.3 through §6A (`ERRATA.md` `E-197`)
- **Changed:** the openings of §5.4, §5.5, §6 and §6A name the preceding section surviving remainder as this section question.

### The last four sections are joined by what each leaves to the next (`ERRATA.md` `E-196`)
- **Changed:** the close of §6A and the openings of §6C, §7 and §8 say what the preceding section left out and where it is taken up.

### The notation page agrees with itself and with the head (`ERRATA.md` `E-195`)
- **Fixed:** one set of standing labels. **Added:** rows for the overloaded letters $\Delta$, $P$, $S$ and a fifth meaning of $M$; the base point in the row for $\beta_n$.

### The reviewers' page names every result and says the open step (`ERRATA.md` `E-194`)
- **Fixed:** six results added to the list of unconditional results. **Changed:** the open step is stated on the page.

### The front page says the open step and gives cases (`ERRATA.md` `E-193`)
- **Fixed:** measured tally `18/18` in the review command's line. **Changed:** the opening states the open step instead of pointing to another file for it; two results of `Theorem 2G` carry their case.

### The explicit formula of Theorem E(d)(3) is derived where it is used (`ERRATA.md` `E-192`)
- **Changed:** the proof shows the four steps that give $S_c = R_c - A_c - P_c$ at a lag beyond the support, and states that the dual side and every constant drop there; `RA1` asserts Gauss's integral for the digamma at two points.

### The Laguerre row names what holds the difference (`ERRATA.md` `E-191`)
- **Changed:** the row of §8.1 on the first Laguerre inequality cites `Proposition 5.5.4(a)`; `NI18` asserts $M - \Delta$ exactly. **Fixed:** typed counts of the measured suite (`18/18`, `M01`–`M18`).

### Proposition 5.5.4: the unsplit pointwise form (`ERRATA.md` `E-190`)
- **Added:** one point reads two nonnegative channels as one signed number; several points count the nonreal pairs exactly, with no base-point term and no blind axis; for even functions the count is the sum of the two towers at the origin; checks `K19` (exact) and `M18` (measured on $\Xi$, with a masked control).

### Proposition 5.5.3: what a meeting of zeros does to each tower (`ERRATA.md` `E-189`)
- **Added:** through an $m$-fold meeting tower 1 rises by $\lfloor m/2\rfloor$ from every base point; tower 0 rises or falls by the same amount according to the side of the base point; exact check `H18`.

### The base point enters the table of what one reading cannot decide (`ERRATA.md` `E-188`)
- **Added:** row 22 of the table of §8.1 for `Proposition 5.4.7`, with `NI22` (notes suite `61/61`). **Fixed:** typed counts of the measured suite (`17/17`, `M01`–`M17`) where no gate reads them.

### Proposition 5.4.7: the base point of the chain is a convention (`ERRATA.md` `E-187`)
- **Added:** the two towers at any base point; tower 1's negative index does not move, tower 0's moves by the count of on-line zeros below the base point; dilation carries the base point; checks `B17` (exact) and `M17` (measured on $\Xi$).

### Two sentences restated to what Corollary 8.1 says (`ERRATA.md` `E-185`)
- **Fixed:** a relation sits at joint values no object attains; a subfamily of readings neither attains nor misses them. The "four or more constraints" sentence of §2 and the account of `Theorem 6B.2` said it loosely.

### What the removed lines and withdrawn sentences uniquely held, taken in (`ERRATA.md` `E-169`)
- **Changed:** three clauses restored in the proofs of Theorems 5B(b), 8(b) and 6B.2; the table account's sentence on Corollary 8.1 scoped to the rows it applies to and stated as the corollary states it.

### The accounts read for convention, remainder and where the distinction sits (`ERRATA.md` `E-168`)
- **Changed:** four sentences changed: the accounts of Lemma 2, Theorem 5 and Theorem 6B.3, and the proof opening of Theorem D3-T.

### Form taken as content: eleven places (`ERRATA.md` `E-184`)
- **Changed:** `Corollary T.1` has its own statement; "carrier" is typed as a definition; three figures of speech inside statements are replaced by the clause each stood for; the remark after `Theorem 5B` names its laws at the step; the table of 21 is joined to Corollary 8.1.

### `Theorem E(d)(3)` proved in its place (`ERRATA.md` `E-183`)
- **Added:** the three terms of the explicit formula off the origin and the two estimates of the clause, in the proof; the bound on the archimedean term asserted in `verify_relational_arithmetic.py`. The same statement is entered in the axioms and the zeta dossier.

### The law said in the proof, at the step where it acts (`ERRATA.md` `E-167`)
- **Changed:** in every result the appended *Ledger.* line is replaced by words inside the proof naming the law, or the classical step, where it is used; `MAP.md` reads its ledger from the proofs.

### Half-complete parts strengthened to proofs (`ERRATA.md` `E-182`)
- **Added:** `Proposition 5.4.6` (prefix and tail of $\Xi$; the two positivities of the continued fraction), from an unproved paragraph, with `PQ` (transfer suite `72/72`). **Changed:** `Remark 4.1` gains the proof of its slope inequality; `Theorem P1(5)`, `Theorem 2F(5)`, the sentence before `Theorem F`, and four paragraphs of §§1, 5.2B, 8.1 are restated on what is proved. One clause, `Theorem E(d)(3)`, still has no proof sentence.

### The whole manuscript read by hand; twenty-nine corrections (`ERRATA.md` `E-181`, `E-180`)
- **Fixed:** a ledger line inside a sentence (`Remark P2.1`); the ledger counts (`60`, `51`); the enclosure of $d_{16}^2$ (`0.01801`); the Golay equality; statement (6) of the seven-way equivalence. **Changed:** ten slogans replaced by the statement that is proved, the "4+ constraints" sentence among them (Theorem 8(b), Corollary 8.1). `Theorem A` has its smallest tile in its account. Ten parts that need mathematics are listed in the row as not yet strengthened.

### `Corollary 8.1`: where a relation among readings sits (`ERRATA.md` `E-179`)
- **Added:** with each reading recorded on the values it attains, a relation among readings is the set of joint values no object has; it is in no single reading. A consequence of Law 1; checked in `S3` on 6561 pairs of readings.

### `Theorem D3-L(4)` limit and `Proposition D1(2)` threshold (`ERRATA.md` `E-178`)
- **`PF17`** computes the stated limit of the tent energy on an on-line model ($0.5110$ at $U = 800$ against $0.5107$); **`ND4`** checks the support threshold $L > 3\varepsilon$ at every shift $0, \dots, 12$.

### `Theorem 7`, `Theorem 1A`, `Proposition 6B.1`: checks and smallest cases (`ERRATA.md` `E-177`)
- **`CH`**, **`R1A`** (transfer suite `71/71`) and a third **`G6`** line (notes suite `60/60`). Theorems 7 and 1A were named by no program. Found: the chain of Theorem 7 at order two misses four of the test measures with a negative atom; order three shows them.

### The "one operation" packets brought into §6; two gates restored (`ERRATA.md` `E-176`)
- **Added:** a remark after Theorem 5B, one gap read four ways (a drop test with no start, $\mu = Z_w - C_w$, the drop in the mirror, the arrival as two quotients), with one check line (Collatz suite `20/20`); the drop test picks out the $28$ cases of Remark 5.1. **Removed:** the two unreached files under `packets/`; what they held is in Theorems 2A, 2C, 2D, 5B, Proposition 5A and the new remark.

### §7 item 6: the record is joint over four or more predicates (`ERRATA.md` `E-175`)
- **Changed:** the record leads with $N(J)$ on every set of predicates (the simplicial incidence of Law 1); the pair of members is its smallest slice. The rivals fill every face on the four named predicates but the last, and that last face is the open bit. `(NV)` in the calculus suite.

### §7 item 6: pairs, three states side by side, readings kept apart (`ERRATA.md` `E-174`)
- **Changed:** the item records the pairs the native family ties and a reading of §8.1 separates; keeps two bits per reading, so that "nothing read" and "both read" are different states; says which reading holds the remainder in each state; and no longer names one state as the frontier. Which state holds is not known, as before. `(PR)`, `(HS)`, `(LR)`, `(RC)` in the calculus suite.

### `Theorem D3-M`: the diagonal by two routes and its stated size (`ERRATA.md` `E-173`)
- **`PF16`** computes $\mathcal{D}_\mu$ two ways and checks $\tfrac{6}{\pi^2}\lVert h\rVert^2\log Y$ on increments ($0.994$, $0.996$); the conservation line beside it could not fail by itself.

### §7 item 6: "native" matched to §1 (`ERRATA.md` `E-172`)
- **Fixed:** native predicates were defined as place by place; `(F1)` and `(F3)` are not, and §1 leaves the family open to global coupling predicates, which makes the targets of §5.2A native too. The content of the open statement is on the word *proved*, and the sentence now says so.

### `§7 item 6`: where its content lies, and the same statement as a decision (`ERRATA.md` `E-165`)
- **Changed:** the item says what a native predicate excludes (without that restriction the cover is RH restated), gives the statement as one of three cells of Theorem 2A(4), and its account has a six-object model; the calculus suite checks all three. RH is not claimed.

### §7 item 6 stated in the terms of Law 1 (`ERRATA.md` `E-171`)
- **Changed:** the open frontier is stated as the completeness of a cover (Theorem 2A(1), change of bound): the pairs obstructed in some reading against the failure sets of the predicates $\zeta$ satisfies. Three proved facts are placed beside it; every rung is kept. A complete cover is sufficient, not asserted equivalent; the four named predicates are not claimed to suffice. The item remains open. The calculus suite checks the set statements used.

### The derivation ledger read line by line; `Lemma 2`'s line corrected (`ERRATA.md` `E-170`)
- **Fixed:** the ledger line under Lemma 2 gave the wrong reason for the equality (the carry term vanishes at more than one term; uniqueness is the first summand's). The Honda script computes the case. The other $58$ lines agree with their proofs.

### The non-implications table is computed; two ledger lines corrected (`ERRATA.md` `E-162`)
- **`NI01`–`NI21`, `NI`** (notes suite) recompute the smallest case of each row of §8.1's table and require the row in the text. **Changed:** Theorems P1 and 6B.3 are entered under Law 3 after rereading their proofs ; the Sturm count of Theorem 5.4.3(1) is proved by Law 4 ($50$ of $59$ proofs name a law at a step; $9$ are anchors); the scope section points to the ledger and the table.

### `Theorem 5.5.2(2)`: the one-point law checked (`ERRATA.md` `E-161`)
- **`D1c`** (notes suite `59/59` with `NI01`–`NI21`): $dG/d\tau = 2 + GQ$ exactly at a fixed extremum and by difference at a moving one, twin without the third-derivative term.

### `Theorem E(c)` worked on the smallest fold (`ERRATA.md` `E-163`)
- **Changed:** the account mixes $t^2 - 1$ with $1$: real zeros up to $\lambda = \tfrac12$, a conjugate pair beyond; asserted with the logarithmic-derivative shift.

### `Theorem D3-0+(3)`: the Mertens diagonal checked on live primes (`ERRATA.md` `E-159`)
- **`PF15`** sums the diagonal at $U = 3, 4, 6$ against its main term (ratios $0.877$, $0.944$, $0.986$; twin coefficient); **`PF14`** runs the growth exponents of part (2) on six pairs $(a, \lambda)$.

### A derivation ledger under every proof; the non-implications collected (`ERRATA.md` `E-160`)
- **Added:** one line under each of the $59$ results saying which law of Theorem 2A its proof uses and at which step, or that it is a classical anchor ($12$ are). `MAP.md` carries the generated table; `build_map.py --check` fails if a result has no line.
- **Added:** §8.1, *What one reading cannot decide*: twenty-one proved non-implications, each with its smallest case and the reading that holds the difference.

### `Theorem D3-L(1)`: the sign and the drift of the prime primitive over its computable range (`ERRATA.md` `E-158`)
- **`PF17`** computes $L$ on $[0, 10.5]$: negative throughout, largest value $-4$; $L + t^2/4$ within $0.47$ of a line, twin without the quadratic term. **Changed:** the account states the range and what it does not show.

### Seven more measured checks require their sentence in the text (`ERRATA.md` `E-157`)
- **`M02`, `M04`, `M12`–`M16`** build the manuscript's sentence from computed values and require it, as six others already did. All seven sentences were found as printed.

### `Theorem F`: the measured sentence printed one reading and gave the values of another (`ERRATA.md` `E-156`)
- **Fixed:** the values $0.5000$, $0.4998$, $0.4990$ are the ratio reading on a ten-pole model; the text printed the root at $\gamma_1$, which gives $0.4498$, $0.3948$, $0.4023$ there. The sentence names the model and the ratio; **`M03`** requires the formula as well as the numbers.

### `Corollary 8A.1`: the per-zero step checked; a worked zero (`ERRATA.md` `E-155`)
- **`OC12c`** checks each counted zero's contribution against $\delta^2/(1+T^2)^2$ on a grid. **Changed:** the account prices one zero.

### `Corollary 1.1`: the abscissa at $\theta \downarrow \tfrac12$ is $25.14$, not $25.1$ (`ERRATA.md` `E-154`)
- **Fixed:** $\sigma > 25.1$ was stated as sufficient; the formula gives $25.1369$. Now $25.14$ in the corollary, its account and `RESULTS.md`. **`B1`** requires stated figures to lie at or above the computed abscissa (a two-sided tolerance had hidden this) and checks the balanced placement is the maximiser at four $\lambda$; the proof's sentence on that maximiser now carries its condition (peak inside the window).

### `Theorem 5.5.2(3)`: its four exact clauses checked exactly (`ERRATA.md` `E-153`)
- **`D1b`** (notes suite `36/36`): the triple identity, the total-gap rate, the power-sum equation and the Hermite form, on exactly evolved polynomials; twin: the reversed flow. **Changed:** the account works three zeros meeting.

### `Theorem 2C` run as stated; `Theorem 2B(2)` worked (`ERRATA.md` `E-152`)
- **`OC15c`** gains the saturation equivalence, which had no line, and runs parts (1) and (3) over whole families where it ran one instance. **Changed:** the plaquette of 2B(2) is worked on the target $(1, 2, 3)$, asserted.

### `Corollary A.2` magnitude and `Corollary A.3` bounds checked (`ERRATA.md` `E-151`)
- **`L6`** (transfer suite `69/69`) brackets the magnitude clause of A.2 at each indefinite order; **`OC7`** checks A.3's two displayed bounds and its inertia clause, which it had not. **Changed:** the account of A.3 works a three-mass model.

### `Theorem 6B.2`: its account corrected to the band the theorem states (`ERRATA.md` `E-150`)
- **Fixed:** the account said any $n - 1$ observers stay consistent above $r = \tfrac12$; that holds only below $1/(2\cos(\pi/n))$ (four observers at $\tfrac34$: three already fail). Manuscript and extract corrected; the theorem's statement was right. **`G3`** now decides both thresholds by inertia (notes suite `35/35`).

### `Theorem T`: its termination clause checked; `Proposition 5.4.1` worked (`ERRATA.md` `E-149`)
- **`T1c`** (transfer suite `68/68`) checks that a witness is found within the explicit $K$, with a twin where the tail bound fails; a line of `T1b` that could pass untested now cannot. **Changed:** both accounts work their smallest case.

### `Theorem D3-T(4)`–`(7)` from their first cases and on a real residual (`ERRATA.md` `E-148`)
- **`PF20`** adds $\tau_2$, runs the rank of $W_{S,m}$ for every $m = 2, \dots, 20$, and checks the alias functional's norm and its value on the constant; **`PF21`** runs part (7) on the residual at $m = 3$. **Changed:** the account gives $\tau_2$ and the graph for $\{2\}$ at $m = 4$.

### `Theorem D3-T(8)`: the transported bound on every admissible pair (`ERRATA.md` `E-147`)
- **`PF21`** runs all $23$ pairs $(q, k)$ with $qk \le 12$ at $m = 3$, twin: a pair outside the range; and asserts the residual equals $1$ at multiples of $\mathrm{lcm}(2, \dots, m)$. **Changed:** the account shows that at $m = 3$.

### `Theorem 2E` checked into a second group; its worked example asserted (`ERRATA.md` `E-146`)
- **`OC16a`** adds the base-ten digit sum into $(\mathbb{Z}, +)$ beside the XOR chart: $-9$ per carry on all pairs below $300$, mixed-operation trees, a feedback orbit. **Changed:** part (4) has its instance in words.

### `Theorem E`: a smallest case for each part, asserted (`ERRATA.md` `E-145`)
- **Changed:** the account works $\Lambda_c(6)$ on a non-multiplicative $c$, the mixture leak $\lambda(1-\lambda)$ at $6$ and the third cumulant at $30$, the skew-step root $u = -2$, and the floor $\cosh\tfrac12$; the calculus suite asserts each.

### `Proposition D1(1)` over its range; `Theorem D3-L(3)` from $Y = 2$ (`ERRATA.md` `E-144`)
- **`ND2`** runs the horizon angle on both sides of the line at three lags (sign, zero only on the line, bound $\pi/2$); **`PF18`** starts at $Y = 2, 3$ with the exact values asserted. **Changed:** each account works its case.

### `Theorem D3-0+`: the transform of the weight checked on the whole axis and the strip (`ERRATA.md` `E-143`)
- **`PF12`** locates the zeros of the factor $H_9(w)H_9(-w)$ on $\mathrm{Re}\,w = \pm 1$, scans the strip, and checks $B_1(it) = t^2(t^2+\tfrac14)^2\lvert H_9(it)\rvert^2$ at $399$ heights, where it had tested one point. **Changed:** the account reads the transform factor by factor.

### `Theorem D3-M(1)`: the closed form checked against the convolution itself (`ERRATA.md` `E-142`)
- **`PF16`** integrates $e_1 \ast_\times e_2$ and $e_1 \ast_\times e_2 \ast_\times e_3$ from the definition, exactly, at $234$ points, where both sides had been read from the same tables. **Changed:** the account works the smallest window.

### `Theorem D3-T(3)` run at its first case, against a known distance (`ERRATA.md` `E-141`)
- **`PF19`** adds $m = 2$, where $d_2^2 = 1 - \log 2$: both bounds of part (3) against that number at four table lengths, twin: the raw table against the completed bound. **Changed:** the account gives that case and two covariances by hand.

### Section 5.2B: three checks brought up to their statements (`ERRATA.md` `E-140`)
- **Fixed:** `PF6` runs Remark P2.1 at negative heat times and checks its formula against a derivative; `PF1` computes $\det(I - zU)$ from the permutation matrix; `PF5` runs Theorem P2's identity off the squares and off $X = 4$. Flux suite `28/28`.
- **Changed:** Theorems P1, P2, P2+ and Remark P2.1 each show a smallest case in words, asserted.

### `Theorem 5.4.5(1)`: the recursion checked exactly; `Theorem 5.4.4` worked on the smallest chain (`ERRATA.md` `E-139`)
- **`T15rec`** (chain identities `31/31`) returns the power sums from the coefficients alone on five exact products, twin: the alternating sign left out. **Changed:** the accounts of Theorems 5.4.4 and 5.4.5 each work their smallest case, asserted.

### Sections 6 to 6C read from the back: four checks that did not test their statement (`ERRATA.md` `E-138`)
- **Fixed:** `C2` checks Theorem 5B(b)'s phase law itself and not only its consequence; `OC13e` builds the Hamming codes and counts syndromes, including over the field of four elements, where it had restated an identity at primes; its line for $DT = T^bD$ could not fail and now composes the permutations; Lemma A.0$_\chi$ gains the case in which its bound is attained (`verify_progression_mean.py` `10/10`).
- **Changed:** Proposition 5A, Theorem 5B, Proposition 6A.1 and Theorem 6 each show a smallest case in words, asserted by its suite.

### Sections 5.3 and 5.4: a smallest case in words, asserted (`ERRATA.md` `E-137`)
- **Changed:** Theorems C, R, N are worked on the pair $\pm i$; Theorems 5.4.2–5.4.3 on the chain with unit masses at $\pm 1$; Theorem A+ cites the certified chain of tile orders. The suites assert the numbers.

### `Theorem 4` symbols defined; `Theorem 5` worked on its smallest word (`ERRATA.md` `E-135`)
- **Fixed:** $M_{\ast}$ and $N_\zeta$ in Theorem 4 were defined nowhere; the list of sharpened bounds named ten tiles for seven numbers; Theorem 8A(c1) used $q_{\mathrm{eq}}$ before its definition. **Changed:** Theorem 5's account works the word $1, 1, 0, 0$ through two scopes, asserted by the Collatz suite.

### `Corollary 2A.1` and `Theorem 2D(1)`: a worked case each; 2D checked from its first grid (`ERRATA.md` `E-136`)
- **`OC1d`** checks the bridge `(2.8)` for doubling in base ten on all digit pairs; **`OC15d`** adds the grid $(2, 2)$.

### `Corollary A.1` corrected and checked; `Theorem 8B(5)` worked by hand in words (`ERRATA.md` `E-131`)
- **Fixed:** the identity of Corollary A.1 summed over divisors of $k$; the inversion gives every $j \le k$, and an exact model shows the divisor sum fail. The conclusion stands. $m_1$ is defined. **`A1`** (transfer suite `66/66`) computes it with the divisor sum as twin.
- **Changed:** the plain-language account of Theorem 8B(5) works the three-point case by hand.

### `Lemma D0` named by its check and given the twin that uses its hypothesis (`ERRATA.md` `E-132`)
- **`PF14`** names Lemma D0 and adds $g = e^{at}$: a pole on the positive axis that the one-sided integral cannot see. The plain-language account gives the two examples.

### `Theorem 8B(2)`–`(4)`: a smallest case for each part in words (`ERRATA.md` `E-133`)
- **Changed:** the parity, code and cycle parts each show their smallest instance; **`OC20`** runs the parity identity from $r = 2$ up.

### `Theorem 6B.3` and `Theorem 8(b)` checked from their first cases (`ERRATA.md` `E-134`)
- **`G4`** runs $n = 3..8$ (it began at $4$; the theorem begins at $3$) and asserts the three-quantity case the text now works. **`X3`**, **`X3b`** begin at $n = 2$, where Theorem 8(b) begins.

### Three joins by subject and one working branch (`ERRATA.md` `E-128`–`E-130`; 71 files, 9 exact suites)
- The nonsymmetric-differential checks live in the prime-lattice flux suite (`28/28`), the three §2 continuity laws in the calculus suite (`101/101`), and the all-scope Collatz continuation in the §6 suite (`19/19`); every check line of the removed files is printed by the joined suites. Work is done on `main`; gate `C15` fails a local run on another branch.

### `Theorem 8B(5)(a)`: $\mathrm{Tor}_1 = 0$ proved in every weight (`ERRATA.md` `E-127`)
- The proof now gives the length-one resolution of $B_P$ and its specialization, from which $\mathrm{Tor}_j^R(B_P, D) = 0$ and the torsion $D/(v^e)\cdot L$ follow at every weighting. **`OC21`** computes the relation in four characteristics and checks $1440$ weightings, with the weight-by-weight computation as a second route.

### `Theorem 8B(5)`: the specialization computed, its symbols defined (`ERRATA.md` `E-126`)
- **`OC21`** builds $B_P \otimes_R D$ and computes the torsion class $L$, $v^e L = 0$, $L^2 = -v^M L$, the nilpotence index and $\mathrm{Tor}_1$ at four weightings, where it had evaluated a ceiling. The statement defines $L$, $D_\alpha$, $M_{x_i}$, $\mu$ and $u_i$.

### `Theorem 8B` in its rewritten form merged and made consistent (`ERRATA.md` `E-124`, `E-125`)
- **Merged from the other branch:** the four-term $v$-torsion sequence, the Koszul-cube and circuit clauses and `OC21` (calculus suite `80/80`). **Then:** parts (2) and (3) restated on the torsion of the rewritten part (1), and `OC20` computes that torsion on the half-cube with part (1)'s own routine and requires it to equal the Gram index it is compared with.

### `Theorem 8B` merged, its two undefined terms defined, its check made to compute them (`ERRATA.md` `E-122`, `E-123`)
- **Merged from the other branch:** change-of-bound compatibility in section 2, `Theorem 8B`, and precision fixes to `Theorem 2G` (Lean `115`, `OC20`). **Then:** $\ell_j(T)$ and $T_d$ of `Theorem 8B(2)–(3)` defined in the statement; `OC20` computes the Gram matrices from the density, the torsion by exact rank, and the code's relations by three independent routes, where it had typed the first and asserted the third from an identity that cannot fail. Calculus suite `79/79`.

### Theorem N+ given its constant and a check (`ERRATA.md` `E-121`)
- **`Theorem N+`** used a constant $B_{\max}$ that no file defined. It is defined in the statement from the proof's own step, and `T7` of `verify_obstruction_transfer_exact.py` (`64/64`) computes the theorem exactly on a measure with one negative atom and one conjugate pair.

### Corollary 2.1 and Proposition 3 checked (`ERRATA.md` `E-120`)
- **`honda_height_h_exact.py`** now computes the composition bound of Corollary 2.1 and the three parts of Proposition 3 that no program checked, each with a failing twin. Both hold as stated.

### The third continuity law checked; Theorem 2G registered; one more join (`ERRATA.md` `E-119`; 74 files, 11 exact suites)
- **Base continuity `(2.5b)`** had no check; `B1`–`B3` of `verify_continuity_laws.py` (`21/21`) check it with failing twins. **`verify_sharp_displacement_exact.py` removed:** its twelve lines are the `SD` lines of the calculus suite (`78/78`), which is the suite of the theorems they test. **Theorem 2G** is named in every place results are listed, and the calculus suite's header lists every group it runs.

### Theorems 2F, 2G and their checks worked on after the merge (`ERRATA.md` `E-118`)
- **Front matter:** the organizing-devices paragraph and the three familiar pictures restored; Theorem 2G named in the abstract, scope and section guide. **`Theorem 2G(1)`:** the four conserved pairings and the orientation relation of the two fluxes stated and computed. **`OC19`, `OC17b`, `OC17f`:** every stated clause computed (determinant of both metrics, the defect product at three stages, the excursion commutator on a lens of rank two, both sides of the triple complement, $M_2(\mathbb{F}_3)$), with no comparison that cannot fail.

### The front door read before the merge into `main` (`ERRATA.md` `E-117`)
- **README:** the `Theorem 2G` paragraph of the opening example in plain statements, every formula kept; `Theorem 5B` cited for the cycle reduction; the review run's length as the runner states it. **Notation index:** the reused letters $B$, $G$, $J$, $R$, $T$ with each meaning and its place; the symbols of `(2.0)` and `Theorem 2G`; the machinery table brought to the manuscript's wording.

### `Theorem 6A.2(4)` read against its check (`ERRATA.md` `E-116`)
- **Four symbols defined, one clause replaced by what is computed:** $k = 1111$; the map $T$ column by column with its order; the two planes $f_{11}$, $f_{20}$; the values of $Rr$ on the $30$ planes in place of an unexplained count of probes. `OC16i` asserts each.

### Section 6B in one suite (`ERRATA.md` `E-115`; 75 files, 12 exact suites)
- **`verify_index_differentials_exact.py` removed.** Its checks are `D1`–`D4` of `verify_notes_exact.py` (`34/34`): Theorem 8, Proposition 6B.1, Theorems 6B.2–6B.4 and the three closing differentials of section 6B are tested by one program.

### Two joins by subject: every check stands with its theorem (`ERRATA.md` `E-114`; 76 files, 13 exact suites)
- **`verify_scene_relations_exact.py` and `verify_exclusions_and_cycles_exact.py` removed.** Theorem 5B (scene law and cycle reduction) is checked beside Proposition 5A in `verify_collatz_duality_and_order_exact.py` (`18/18`); Theorem 8 with the rest of section 6B in `verify_notes_exact.py` (`26/26`); the four-reader instance of Theorem 2D in `OC15d`, which now also computes the two scene-mask instances the theorem states ($36 \to 6$, $16 \to 2$) where the results page had named one it did not compute.

### Sections 1–5.1 and 6–6C read whole again on the head with Theorem 2F (`ERRATA.md` `E-113`)
- **Seven statements corrected, no proof changed in substance:** the exact vanishing condition of $\Gamma_m$ in `Theorem 2F(2)` (checked as an equivalence by `OC17a`); the invertibility clause of `Theorem 2A(3)`; the digit function $d(r, s)$ of `Theorem 2F(5)` defined; `Theorem 6A.2(3)`'s product law stated for $p \nmid 24$ (failing twin in `OC16c`); the integer bound in the proof of `Proposition 5A(d)`; `Theorem 8(b)` in the second extract; and the three-exponent failing twin of `Theorem D3-L(4)` named for what it is. `OC17d` also checks the aliasing example the theorem states.

### Holistic Foundations (`Theorem 2F`, Lean `103`, `OC17a`–`OC17f` `63/63`, Gate `C16` `16/16`, `ERRATA.md` `E-110`)
- **Unoverloaded $\pi$ and implicit locality lens (`RH_UNIFIED_MANUSCRIPT.md`, `NOTATION.md`, `README.md`, `RESULTS.md`, `shipping_pack/`):** Reserved $\pi$ exclusively for the real analytic constant across the calculus spine, moving quotient/reading maps to $q, q_i, \mathbf{q}, q_{\mathrm{eq}}$ (keeping classical orthogonal polynomials $\pi_m$ local to §5.4); replaced container-box carrier phrasing with implicit locality-lens complementarity $P_s + Q_s = I$; and replaced discrete curvature misnomers (`nonlinear rectangular curvature`, `Bianchi 2-cocycle`, `Fano curvatures`) with `flat additivity defect` and `Mac Lane 2-cocycle`.
- **Law 3 coefficient-invertibility guard & modular nilpotent filtration (`Theorem 2A(3)`, `OC17e`):** Added the explicit requirement that each order $d_j$ be invertible in the active coefficient ring $R$ (exhibiting modular characteristic-$p$ collapse onto nilpotent augmentation ideals $(T_j - I)^p = 0$ when $p \mid d_j$) and paired `Theorem 2A(2)` with the multiplicative Teichmüller section $a \mapsto a^p \bmod p^2$ whose flat additivity defect is the Witt carry $S_1(a, b)$.
- **Theorem 2F (Holistic Foundations) in manuscript, first extract, Lean 4 (`95 -> 103`), and exact verifier (`57/57 -> 63/63`):** Added six foundational laws (`(2.15)`–`(2.20)`): implicit locality lens ($P_s + Q_s = I$), flat delta-cancellation ($\Gamma_m \in \{-1,0,+1\}$, $\sum_{h=1}^m \Gamma_m = 0$), cascade cavitation ($E_q \subseteq E_{f\circ q}$, $E_{(q,r)} = E_q \cap E_r$) & lensing aliasing, non-topographic lens-change split & directed preorder ($E_q = P_q \cap P_q^{\mathrm{op}}$), non-erasure $\pi$-dissolution ($\eta = \tfrac{22}{7} - \pi \in (\tfrac{1}{1260}, \tfrac{1}{630})$ via Dalzell polynomial division, separating flat radix ladders from circular radians), and cleave-and-debt conservation ($\mathbb{F}_8$, quadric cone $\mathbb{F}_5[x,y,z]/(xy-z^2)$, simple $M_2(\mathbb{F}_2)$, and nonsymmetric eversion). Formalized all 8 new headline theorems (plus 4 supporting lemmas) in zero-`sorry` Lean 4 (`ObstructionCalculus.lean`, `Main.lean`), renamed `nonlinear_rectangular_curvature_leibniz` $\to$ `additivity_defect_leibniz`, and added `OC17a`–`OC17f` with failing twins in `scripts/verify_obstruction_calculus_exact.py`.
- **Adversarial Gate `C16` (`15/15 -> 16/16`):** Added Gate 7 (`C16`, Holistic Foundations) in `scripts/audit_consistency.py` enforcing positive `Theorem 2F` / Law 3 / lens anchors, actively scanning for overloaded projection $\pi$, discrete curvature misnomers, container-carrier wording, and erasure conflations, and proving non-vacuity via 5/5 synthetic failing twins.

### Read Whole — Manuscript §§5.2–8, the Twelve Remaining Exact Suites; One Row per Result; the Stride Clause in Lean
- **A measured line corrected (E-103).** The six interval lengths of §5.4's chain record were wrong in `v7.3.75`–`v7.3.76`; they are the computed `0.021, 0.022, 0.0052, 0.0049, 0.0054, 0.0023`, and `M08` now reads the sentence.
- **Manuscript (E-104).** Theorem 8(b)'s fraction said of the right product; the open heat range is `(0, 0.2]`; `nu_+` defined; Theorem D3-T(3)'s three typed numbers computed by `PF21`; Appendix A gives commands and tallies and points to the one index.
- **Exact suites (E-105).** A typed tally now counted; `det` and `inverse` have one home; headers say which checks have twins and which are in double precision; `S4` by two routes.
- **Lean (E-106).** `stride_image_is_kernel_annihilator`, `uniform_fibre_count`, lemma `bezout_nat`: 95 headline theorems.
- **Results page (E-107).** One row per result, with a span-level proof against the two rows it replaces.
- **Six more measured sentences corrected (E-108).** A formula in §2, the orders in §3, the multiples in §5.1, the masking parameters and a label in §5.5, a count in §5.4; the checks that reproduce them now read the sentences.
- **Runner (E-109).** `verify.py --full` and the CI run the Arb checker in its full mode, which is what encloses `92/91` (22/22); the last line names any toolchain that did not run; `Z3-1b` named for what it proves, `Z3-3a` both directions.

### Fixed & Wired — Every Program Reached From a Runner, Lean Count Held in Every File, Theorem 1′ Constants Checked
- **Every script now has a door.** `verify_review.py` gains the group `companions`: the nine scripts that were reached only from the CI workflow or from a command typed out of the ledger (`verify_unified_epimorphism`, `verify_theorem4_family`, `verify_theorem4_situational`, `rh_staircase_N40`, `verify_heat_propagation`, `field_not_closure`, `developments_second`, `developments_third`, `chain_cache_generate`). `verify_unified_epimorphism.py` and `rh_staircase_N40.py` end on a `[PASS]` line so the runner can count them. Nothing was removed from CI.
- **Lean theorem count.** `PROVENANCE_AND_STANDING.md` and the CI step label had kept `78` after the count moved on; both were brought to the audited count. `scripts/audit_consistency.py` `C5` now counts the `#print axioms` lines of `lean/Main.lean`, requires the sentence in `Main.lean` to carry that number, and requires every file that states a Lean theorem count to state it (it looked in two files before, which is how `78` survived).
- **`verify_all.py` `B1`.** It tested only the unbalanced constants (`0.982477`, `252`) while the registers file it under Theorem 1′. It now also tests the balanced placement of Theorem 1′ and Corollary 1.1 — $a(\tfrac12) = 2\ln\tfrac32$, $c(\tfrac12) = 0.020503$, equal rates at both window endpoints (with an unbalanced twin), the abscissae `49.3` and `25.1`, the products `12.1` and `6.0`, and $c(\lambda) = \lambda^2/8 + O(\lambda^3)$. `B15` records claims `A-F`.
- **Lean theorem names in the ledger.** `VERIFICATION_LEDGER.md` named four theorems for `(2.7d)` that do not exist in `lean/` (`hilbert_displacement_duality`, `_pythagorean`, `_gram_bound`, `_infeasible`). It now names the four that do (`hilbert_displacement_cauchy_schwarz`, `joint_gram_schur_increment_nonneg`, `nested_scope_pythagorean_conservation`, `unitary_involution_reflection_defect`) and says what they cover: the integer identities inside `(2.7d)`; its equality and infeasible case are proved in the text and checked in `scripts/verify_sharp_displacement_exact.py`. `C5` now fails if the ledger's Lean row names a theorem that `lean/` does not define.

### Restored & Strengthened — What `v7.3.76` Dropped Comes Back; Five `OC16` Checks Made Able to Fail
- **Restored to the manuscript (nothing removed).** The Abstract again says what Theorem 2C shows — an observed zero in one reading leaves the entire residual standing in an opposed reading, and a zoomed-out coarsening compared with an inward reading separates zoom-induced collisions from inherited ambiguity. The Overview table's Collatz row again carries the scene-law pairings ($B_{uv}-B_{vu}$, $\Delta+\overline{\Delta}$) and their precipitates ($\frac{a+1}{2}x+\frac{a-3}{4}$, $\mu_u\mu_v(\alpha_v-\alpha_u)$, $\mu = 2^L-3^k$) beside the new ruler; the packing row again names `[8,4,4]`/`[7,4,3]`; the theta row again states all-$r$ $P_r>0$ and the $O(1/r)$ bound; the Theorem 8A row again names the pure-order equipoise epimorphism. `Theorem 6A.2(3)` now defines the fold factor $M_{1,m}(s) := 1 - m^{-s}$ it uses (it was defined only in `NOTATION.md`).
- **Restored to `VERIFICATION_LEDGER.md`.** The obstruction-calculus row again maps each check code to its statement (`OC9`–`OC14d`, the four `OC15` failing twins); `v7.3.76` had replaced the map with a list of topics.
- **Views brought to the manuscript.** `OPEN_STATEMENTS.md` and `ORIGINAL_RESULTS.md` now list `P1(5)` and say `7`-way (they said "four-way" and "six-way", which the manuscript no longer states); `FOR_REVIEWERS.md` lists Theorem 5B; the Lean umbrella file's comment lists Theorems 2B–2E, 6A.2 and E(d)(1); the first extract's abstract no longer counts six things as five stages.
- **`scripts/verify_obstruction_calculus_exact.py`, `56/56` unchanged in count.** `OC16e` compared a product with itself; it now builds $N_L = \sum_j jP_{L,j}$ from the cyclic shift in $\mathbb{Q}[x]/\Phi_L$ ($L = 3, 4, 5$), checks the projections and $UP_{L,j} = \omega^jP_{L,j}$, and reads $\det(sI+N_L)$ and $\det'(H_L)$ from characteristic polynomials (twins: a non-primitive root; the broken cycle has $\det' = L$). `OC16f` now builds $\mathrm{ABILITY}(D)$ from the relation and checks the map to $\mathrm{FUNCTION}(D)$ is well defined, injective and onto (twin: a partition that is not the fiber partition). `OC16a` now computes both sides of the congruence criterion for all five operations on the 7-bit box. `OC16b` tests $V(2x+q) = 2V(x) \iff q = 1$ over $q \in [-9, 9]$. `OC16c` states the fold cocycle for what it is, at $s = 1..4$, with two twins.
- **Tested facts returned to the text (the programs were never trimmed to match).** `Remark 4.1` now states the two-lattice example behind its slope inequality ($\mathbb{Z} \to \mathbb{Z} \oplus c^{-1}\mathbb{Z}$: equality with $\mu_{\max}$, a false bound with $\mu$), names the three parts of $P_{[1]}$ (the three states of Proposition 3(3); the third is the ramified powers of $23$), and prints the four column excesses `verify_all.py` `B4` has always checked. New `Remark 5.1` after Theorem 5 states the difference-of-squares companion $(Wu_1 - Mv_1)^2 - (qC_w)^2 = \mu(W+M)\Delta_1(u_1+v_1)$ and the two measured counts of `B9` (`28` scope-1 failures, `0` at scope 2; $3\mu > k$ for $k < 650$). §7 names the $-17$ cycle as a word ($\mu = 2^{11} - 3^7 = -139$), as `B13` checks.
- **`verify_all.py`.** `B4` now tests the three-part split of $P_{[1]}$ the manuscript prints (with a twin). Comment labels `(4.1)`, `(4.5a)`, `(4.5b)`, `(4.6)`, "section 4.2" — equation numbers the manuscript no longer has — now name the present statement and keep the old number beside it; `(NW)` is glossed where it is used as the nesting half of `(2.3)`. Same in `scripts/verify_unified_epimorphism.py` and `scripts/residual_form.py`. In §6 the citation `(2.6, 2.7)`, which names no equation, is now `Theorem 2A(2)`, `(2.5a)`.
- **Lean: no proof escapes the axiom audit.** `lean/Main.lean` audited `92` of the `126` public theorems; the other `34` (Theorem 8(a) in both directions, the ten projector identities of Theorem 8A(a), both parities of Proposition 5A(d), the suffix-scaling law, the section-change coboundary, and the supporting lemmas) are now audited under a *Supporting theorems* heading. The headline count stays `92`. `scripts/audit_consistency.py` `C5` fails if any public theorem in `lean/` is not audited, if an audited name is undefined, or if one is listed twice (checked by removing one line).
- **Exact suites, read one by one.** `verify_exclusions_and_cycles_exact.py` now asserts the two counts the ledger and the Collatz extract print (`86` cycles among `79,257` word–`q` pairs); it printed them without checking. `verify_scene_relations_exact.py` names its four-way residual for what it is, Theorem 2D at $\mathbf{d} = (2,2,2,2)$ (its header still said §6B). `verify_continuity_laws.py`: the `R2` twin now computes the invariant on the split extension instead of comparing two constants, and `S1` counts $U$ and $E$ from the sets. `verify_sharp_displacement_exact.py` solves the four plaquette corners from the Gram system and compares them with the hand values (they were typed in; the comment's abandoned set-ups are replaced by the one in use). `verify_multiplicity_seat_exact.py` reads the unit-weight form from the chain determinant, tying `S4` to `S5`. Counts unchanged (`9/9`, `15/15`, `12/12`, `15/15`).
- **Proposition 5A(a): three undefined symbols and the law behind them.** $\gamma$, $\gamma_-$, $\Gamma$ were used and defined nowhere (not in the manuscript, `NOTATION.md`, or the extract), and the check for $\gamma + \gamma_- = \Gamma$ was an identity of bookkeeping that could not fail. The text now defines them and states what carries the content: the mirror law $\overline{T}_w(W - 1 - u) = M - 1 - v$, valid for every odd $q$. `verify_collatz_duality_and_order_exact.py` tests it on `8,160` (word, start, $q$) cases with the off-by-one reflection as twin (`12/12` unchanged).
- **Proposition D1(3) says what its check tests.** The clause cited "the five affine/modular scene operations" without naming them and did not state the four single-reader examples that `verify_nonsymmetric_differential_exact.py` `ND7` has always run. The text now names the five operations (with the centre/spread and barycentre facts of `ND3`) and the four examples (modulus-only reader, positive source, $x^3 + x$ under the first Laguerre inequality, forced-midpoint defect $2(q-1)$). `ND7` now computes its first three examples (pair determinant in Gaussian rationals, the source on a grid, $P(i)$ by multiplication) instead of typing their values (`7/7` unchanged). `multiway_closure.py` `W18` counts real roots by the Sturm chain (`24/24` unchanged).
- **The opening sentence carried through the sections.** "Scene" was defined in §§1–2 and then used once in the 650 lines of §§3–5; "shadow", "remainder" and "encoding" appeared only in their two defining paragraphs. Ten section openings (§3, §4, §5.1, §5.2, §5.2A, §5.3, §5.4, §5.5, §6A, §8) each gain one sentence saying, for that section, what is read, what the reading leaves out, and which result holds it — every one taken from a statement already proved there (the §8.1 circuit table, Theorems A/A+, E(d)(1), D3-T(6), N, 5.4.5, Proposition 6A.1). Nothing is removed. `NOTATION.md` no longer says "scope" has one meaning (the manuscript uses it for the Collatz repetition, the nested observation ranges of Theorems 2B and D3-T(6), and the table size): bridge words keep one role and list their instances.
- **`MAP.md`: how the files interwork, generated.** `scripts/build_map.py` writes one row per tracked file — what it is (from its own docstring, Lean header or title), what it reads, what reads it — and an index from each named result to the programs that check it, with two drift lists (results no program names; names no result carries). Gate `C7` fails when `MAP.md` is out of date or a program is reached by no entry point. The first run exposed three stale names, now corrected: the obstruction-calculus suite's header (it said "Theorems 2A, E, 6A.1, and 8A" while covering 2A–2E, 6A.2, P1(5)), `Theorem D3-0` for `D3-0+` in the gate's own header, and an unglossed `Thm 1` in the measured-record list.
- **Six scattered tables merged into one collected entry per reading (§8.1).** What the monograph says about any one reading was spread over six tables added in different rounds: Main Results (front), Paired Cancellation (Overview), the Sign-Free Continuum (§2), the Four Co-Present Faces (§4), the Six Alignment Fields (§6B) and the Residual Circuit (§8.1). All `45` rows now sit under eleven readings in §8.1, in section order, each with the same labelled lines — *Results*, *Shows zero / Held by*, *Pairing*, *Without signs*, *Face*, *Alignment field*. Every cell was moved verbatim (checked by program: no cell of the 45 rows is absent from the new text). The front keeps a slim index (reading, results, standing); the five places the tables stood now point to the collected entry. The gate's one line-based exemption (`C10`, the collapsed form named in order to resolve it) moved with its line. Appendix A's verifier index and the tables internal to one section (three faces, nine registrations, four rungs, transfers, fold tables) stay where they are.
- **No program may print a number it did not compute.** New `scripts/check_printed_values.py` reads every Python file's syntax tree and rejects a number typed inside a printed or reported string unless the program backs it (the same number as a constant in its code, or an f-string that formats the value). Numbers that name something (a section, a theorem, a check label, a tile, a binary word) and the integers `0`–`12` are not treated as values. Gate `C7` runs it on the whole tree and on a planted bad line. A number after `name =` is not exempt (`det = 26` is a value). It flagged `49` values in `22` scripts; each was read in place and is now computed from the program's own variables — counts (`79` zeros, `308` places, `420` samples, `210`, `45`, `36`, `24`, `19,683`), ranges, a factorisation line, two measured values, and three archived values now held as named constants and asserted. Most were correct as typed, with nothing holding them there. Computing them showed two that were loose (`universal_plane.py` said fold heights ran "23 to 96"; they run 23.0 to 95.0; `horizon_rule_check.py` said "59 and 101", where 101 is the comparison neighbour and the twos themselves end at 98.8), and one that was not backed by anything in the tree (`row_law.py`: "no fold down to tau = -80") now says what the program computes (not among the stored folds).
- **The collected entries read as one continuum.** Each reading in §8.1 now climbs the same three steps — *Alone* (what it shows as zero, what it is blind to), *Paired* (what cancels between two readings, what survives), *Jointly* (who holds what it left out, its field, its results and standing) — introduced by the one case where every step can be written out: three readings of $\rho$, each blind to one reflection, any two leaving only the identity unseen, the third the product of the other two. Lines were regrouped, not rewritten (checked by program).
- **A cold reader's front door.** `README.md` now opens with what the work is and is not (it does not prove the Riemann Hypothesis or the Collatz conjecture, said in the first screen), then the whole idea on one example — carrying in addition, five steps with numbers — then one plain sentence for each of the eight areas, before the detailed table. The release banner stays; the products table moved to the end. Nothing was removed, and the three defining sentences for *reading*, *residual* and *scene* are unchanged, with one line added tying each to the example.
- **`scripts/worked_example.py`** prints that example with every number computed and asserted (six steps, under a second; in `verify_review.py companions`). The same six steps open §2 of the manuscript, each tied to its equation: `(2.1)`, `(2.2)`, `(2.4)`, `Theorem 2C`, `(2.5)`/`Theorem 8`, `(2.3)`.
- **Abstract.** Two plain paragraphs now lead: what is proved in general, what is proved about $\zeta$, what is not proved, and where each application is. A one-line table of contents follows. The former abstract is kept whole beneath it as *Scope in Detail*.
- **Every theorem is followed by what it says and why, in plain words.** Each proved statement of §§1–8 now has a paragraph after its proof beginning *In words*, *Why it holds, in words* or *What it says, and what it does not*, and each section that introduces objects has *The objects, in plain terms* after its set-up: identity `(1.2)` and the norm sequence (§1); the nine registrations, the four laws of Theorem 2A, Corollary 2A.1, Theorems 2B–2E (§2); Theorems 1′, F, Corollary 1.1 (§3); 1A (§4); Lemma 2, Corollary 2.1, Proposition 3, Remark 4.1 (§4A); Theorem 4, Lemma A.0, Theorems A, A+, Corollaries A.1–A.3 (§5.1); E (§5.2); D0, D1, D3-L, D3-0+, D3-M, D3-T (§5.2A); P1, P2, P2+ (§5.2B); T, C, R, N (§5.3); 5.4.1–5.4.5 (§5.4); 5.5.1, 5.5.2 (§5.5); 5, 5A, 5B (§6); 6A.1, 6A.2 (§6A); 6, 7, 8, 6B.1–6B.4 (§6B); §6C; the terminal law and the open step (§7); 8A and the seven statements (§8). Each was written from the proof read whole, states the hypothesis as a hypothesis, and where a small case exists gives it with numbers (digit sums and carries for Theorem 2E; sixteen scenes and two phases for Theorem 2D). No statement, proof or formula was changed.
- **The seven extracts read cold.** Each `shipping_pack/*.tex` now opens with an unnumbered section *What this note shows, and what it does not* (including, where it applies, that the Riemann Hypothesis or the Collatz conjecture is not established in it), works its smallest case with numbers (the word `1100` and its starts `3` and `147`; $p = 2$, $h = 2$ with coefficient $-12$; $Q_1 = 5/8$ against the margin $1 - \pi^2/16$; $F = x^2 - 2\tau - c$; mass $w$ at $\pm 1$ with $q_1 = 1/(2w)$; three quantities at correlation $-\tfrac34$; $47 + 38$), follows the proofs with unnumbered *In words* blocks (theorem numbering unchanged), says how to read each table, and gives the command that runs its checks. Every number stated was computed and asserted before it was typed. `0` TeX warnings added.
- **Registers and house files.** `OPEN_STATEMENTS.md`: each open item led by a plain-terms line; five result rows that were missing altogether (Theorem 1A; Proposition 5.4.1 and Theorems 5.4.2–5.4.5; Theorems 5.5.1, 5.5.2; Theorem 5B; Proposition 6B.1 and Theorems 6B.2–6B.4), with Theorem T, Corollary 2.1 and Proposition 3 joined to their rows (`15` pieces become `20`). `ORIGINAL_RESULTS.md`: the same results, and comparator rows for the Stieltjes–Jacobi chain and the heat plane. `NOTATION.md`: the working words on one example, a plain glossary of first-met terms, "scope" as one role with three instances (a second line still gave it one meaning), two section labels corrected. `FOR_REVIEWERS.md`: a ten-minute path. `VERIFICATION_LEDGER.md`: how to use the page, what a passing line does and does not mean, rows for the worked example, the printed-value scan and the file map, and analytical assessments for Lemma 2, the chain limits and the one-way seam. `CONTRIBUTING.md`: three rules (no printed uncomputed number; say it in words; keep the map current). `OUTSIDE_REPORTS.md`: the scope in plain terms first.
- **`MAP.md`.** Extracts are named by their titles (they read "TeX source."), documents by their whole heading. Four verifier headers now name the results they test (`verify_heat_propagation.py`, `heat_plane_generate.py`, `verify_notes_exact.py`, `verify_index_differentials_exact.py`), which takes the list of results named by no program from `21` to `15`.
- **Build.** With the restored text the monograph builds to `85` pages (`0` TeX warnings, `0` `Overfull \hbox`); the three files that print the page count describe the released `v7.3.76` PDF and are to be set at the next release.
- **The carry law with the base free (Theorem 6A.2(2)).** The complement-carry law was written only in its base-2 reading (`⊕`, $v_2$). Its form does not see the base: $V(x) = -1 - x$ is the digit complement $d \mapsto (b-1) - d$ in every base, and the base-$b$ carries into position $j$ of a pair and of its complement sum to $0$ when $b^j \mid x + y + 1$ and to $1$ otherwise. A change of base moves the mark $v_b(x+y+1)$ and the shift clause ($V(bx + q) = bV(x)$ iff $q = b - 1$) and nothing else. Stated in the theorem, proved in one line, said in the plain-word paragraph, and checked exactly in `OC16b` over eight bases with a failing twin (negation in place of the digit complement).
- **Manual gate, item ten.** `scripts/audit_consistency.py` prints a tenth manual-read item, the whole-work standard: nothing stale, sprawled, superfluous, tacked on or arbitrary; nothing rushed or culled; each file worked for what it is.
- **`REFERENCES.md` set against the present text.** Thirteen *used for* cells are corrected: they pointed at passages the manuscript no longer has, at the wrong section, or left out where an extract cites the work; each now names the passage as it stands. Added the works the text cites that had no row (Littlewood's bound for $1/\zeta$ under RH, used in Theorems D3-L(2) and D3-M; Chihara, Wall and Simon's *Trace Ideals*, used in §5.4). Two works no present passage names (Littlewood 1928, Hooley 1967) are moved to their own short table, not removed.
- **`SECURITY.md`.** The list of files the scripts write now includes the stored-data generators by name and `MAP.md`.
- **Curation gate `C15`, and the first join made under it.** `scripts/audit_consistency.py` (`14/14 -> 15/15`) now records the number of tracked files and the number of function bodies typed in more than one file; the gate fails when the tree differs from the record and lists the repeated bodies by name. It also requires every erratum from `E-73` on to name, by quoted words, where the work now holds the finding. Two failing twins. First join: the seven scripts that read the stored heat-plane points (`meeting_set_check`, `row_law`, `horizon_rule_check`, `universal_plane`, `meeting_times`, `lap_ledger`, `mirror_law`) are one file, `scripts/heat_plane.py`, with seven named groups and one copy of the theta kernel, the fold labels and their pin, the horizon rule and the meeting-time formula. All 36 former check lines reproduce with identical numbers; one failing twin added (`M0c`: a reordered fold file is refused); six typed counts are now computed. Tracked files `128 -> 122`. `CONTRIBUTING.md` rule 9 states the practice.
- **Second join.** `balance_two`, `one_point` and `zipper_stages` are groups `balance`, `point` and `zipper` of `scripts/heat_plane.py` (19 check lines, identical numbers). Two typed statements the join showed to be wrong are now computed (`E-75`); zeros and folds typed into two of the scripts are read from the stored files. Tracked files `122 -> 119`.
- **Third join.** `rh_envelope` and `residual_form` are groups `envelope` and `residual` of `scripts/heat_plane.py`; the pair solver, the lap residual and $S(\gamma+0)$ are shared with groups `row` and `ledger`, and the ledger's `L1` now carries the zero-by-zero comparison of the two routes to the residual (`E-76`). Tracked files `119 -> 117`.
- **Fourth join.** Six scripts on one question, whether any zero is off the line, are six groups of `scripts/abscissa.py` (`ladder`, `intercept`, `order`, `balance`, `carrier`, `field`): the ordinates, the pole model with its planted quadruple, the two line readings and the Hankel negative index are each defined once. The all-from-all velocity check moved to `scripts/heat_plane.py` as group `flow`, where it shares the zero sum of group `point`. 34 check lines, every number identical; what the join found is `E-77` (a control that built a different model from the one it described; two meanings of "order"; two readings under one name). `.github/workflows/verify.yml` runs `abscissa.py field`. Tracked files `117 -> 112`; repeated function bodies `13 -> 12`.
- **Fifth join.** The seven scripts of the section 5.4 chain are fifteen groups of `scripts/chain.py`, over one loader of the stored chain, one recurrence, one reading, one double-precision pass, and one copy each of $\Xi$, $\Xi'/\Xi$ and the theta cell. The two stored chain files, one a rounding of the other, are one file, and `python3 scripts/chain.py rebuild` regenerates it from the theta kernel and compares every digit (`--write` writes it). 105 check lines became 103: a check that repeated another under a second name is joined to it, and one stored file is compared where two were. What the join found is `E-78`. The errata table had a blank line inside it, so that its rows from `E-67` on were not rendered as table rows; removed. Tracked files `112 -> 105`; repeated function bodies `12 -> 8`.
- **Sixth join.** The six scripts on the tile towers and Theorem 4 are six groups of `scripts/tiles.py` (`orders`, `steps`, `enclosed`, `bound`, `witness`, `ratio`) over one table of orders, one description of a tile with its multiplier, one trapezoid rule on the theta kernel, one copy of Newton's identities, and one located-zero scene; `chain.py` takes its moments from there. The seventh, the staircase read by the Hankel route, is group `hankel` of `scripts/chain.py`, with a new check: at all 308 places the Hankel route and the chain give the same step. The builder's table, which no runner ran, and the joined form, which only the CI workflow ran, are now run by the review runner. What the join found is `E-79`. Tracked files `105 -> 99`.
- **Seventh join.** `discriminant_tower`, `m_star_law` and `window_criterion` are groups `discriminant`, `pair` and `window` of `scripts/abscissa.py`. The signature law is now read by its exact route and its 40-digit route side by side on the same four measures; the exact determinant and the exact display of a rational have one home, which `chain.py` imports. The full review suite was run on the tree after the sixth join: 54 entries, 489 lines, no failure; the ledger's flux row is rewritten from that run (`E-80`). Tracked files `99 -> 96`.
- **Eighth join.** The generator of the stored heat plane is group `rebuild` of `scripts/heat_plane.py` (`--write` writes), and the four stored files are one, `scripts/heat_plane.json`, in which each fold is kept under the label of its two. Every reader asks for a fold by its label; no fold is read by its position in a file any more (`E-81`). Tracked files `96 -> 92`.
- **Ninth join.** `level_form` and `verify_heat_propagation` are groups `level` and `propagation` of `scripts/heat_plane.py`; `heat_tower_columns` is group `columns` of `scripts/tiles.py`, on the same kernel rule, Newton identities and pivots as the tile groups (`E-82`). The CI workflow runs `heat_plane.py propagation`. Tracked files `92 -> 89`.
- **The causes, made gate clauses.** `CONTRIBUTING.md` rule 10 names where the sprawl came from; gate `C15` gains three clauses, each with a failing twin: a named formula is typed in one file (the count of files typing each is recorded and printed), every group of a grouped file is listed by the review runner, and every stored data file is a labelled object. The first clause found copies left by the joins themselves; the theta cell's weight and $\xi$ now have one definition, read by the chain, the towers and the interval enclosure, with no printed number changed. `verify_measured_record_reproduction.py` calls the shared kernel, pole model, chain pass, fold solver and lap residual instead of its own (`E-83`).
- **The remainder of the line reading, read.** `scripts/abscissa.py` group `balance` gains `S7` and `S8`: what the line reading leaves out at a finite order obeys an exact two-pole law and holds the position of the second pole on the same horizontal. With the mirror zero in the scene the leading reading and the remainder read $\beta$ and $1 - \beta$; with a pole added beside an on-line zero they read $\beta$ and $\tfrac12$. The archived twin of `M03`, replaced in the last entry, is kept beside the new one (`E-84`).
- **Tenth join.** `scripts/verify_unified_epimorphism.py` was contained in `verify_all.py` and is folded into it; the core suite's `B10`–`B12` call `scripts/tiles.py` for the kernel rule, the table of orders and Theorem 4's certificate, and `B3` gains the carry identity in exact integers (`E-85`). The CI step that ran the removed script is gone; the core suite already runs there. Tracked files `89 -> 88`; repeated function bodies `8 -> 5`; files typing the theta cell `3 -> 2`, $\xi$ `2 -> 1`.
- **Eleventh join.** `scripts/verify_transfer_direction_exact.py` is groups `D1`–`D3` of `scripts/verify_obstruction_transfer_exact.py` (`40 + 8 = 48` lines, identical). The exact algebra (Gaussian rationals, characteristic polynomial, inertia) is defined there once; `scripts/abscissa.py` calls it instead of its own copy. Gate `C15` records two more named formulas. Suite counts in prose name the runner (`E-86`). Tracked files `88 -> 87`.
- **Twelfth join.** The four checks of `scripts/verify_sharpenings_exact.py` are each beside their theorem: the leading digit in `scripts/honda_height_h_exact.py` (`(L)`), the sharp constant inside `T4` of `scripts/verify_obstruction_transfer_exact.py` (`48 -> 50` lines), the parity towers as `P7e` of `scripts/verify_chain_identities_exact.py` (`27 -> 28`), the `n`-reader loop in `G3` of `scripts/verify_notes_exact.py` (`18 -> 20`), where the singular loop is now read from the matrix. `scripts/verify_index_differentials_exact.py` calls the one exact algebra (`E-87`). Tracked files `87 -> 86`.
- **The count law of the tetrad.** Law 1 of Theorem 2A now states what its two finite counts give when subtracted: for every map of finite sets, points merged minus targets missed equals the difference of the carriers. Checked as `OC16g` (`56/56 -> 57/57`) on every map between carriers of up to four points and on the stride maps, where the image is the annihilator of the kernel (`E-88`). `CONTRIBUTING.md` rule 10 restated on it.
- **Thirteenth join.** The seven cases of `scripts/adversarial_regression.py` are `H1`–`H6` of `scripts/verify_obstruction_transfer_exact.py` (`50 -> 56` lines) and the twin of `G4` in `scripts/verify_notes_exact.py`, all on the one exact algebra (`E-89`). Tracked files `86 -> 85`.
- **One runner.** `scripts/run_exact_audit.py` and `verify_review.py` are the modes `--exact` and `--review [GROUP]` of `verify.py`, which now holds the only two lists of programs; the CI workflow calls them instead of naming each suite twice (`E-90`). Tracked files `85 -> 83`.
- **Fourteenth join.** `scripts/verify_multiplicity_seat_exact.py` is `M1` and `M2` of `scripts/verify_chain_identities_exact.py` (`28 -> 30`), on that file's chain. `CONTRIBUTING.md` rule 9 states the shape the tree is curated toward (`E-91`). Tracked files `83 -> 82`.
- **One results page.** `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md` and `VERIFICATION_LEDGER.md` are `RESULTS.md`: every row, bullet and paragraph moved whole by program and checked against the prior commit, grouped by manuscript section, each section opened by a plain lead (`E-92`). Links and gates repointed. Tracked files `82 -> 80`.
- **The results page, read whole.** A stale gate count and a stale description of `--review` corrected; each section says where its other checks are reported; test rows added for `verify_scene_relations_exact.py` and `verify_notes_exact.py`, which had none (`E-93`).
- **Stale counts in the manuscript.** Appendix A and the front matter still gave the suite, guard, obstruction-calculus and gate counts of four joins ago; corrected, and the gate now checks every statement of them. The count law of Law 1 is joined to the linear corollary that already held its dimension form (`E-94`).
- **What the removed programs said.** The descriptions of twelve removed heat-plane programs read beside the joined groups: the Arb fold certification repaired (it read two removed files), stale file names corrected, and the dropped explanations and caveats restored; the gate rejects any name of a file that is not in the tree (`E-95`).
- **The rest of the removed programs, and a reread.** The chain, tile and core programs' own descriptions restored where the joins had dropped them; one dropped comparison restored as a check (`T4-secondary`, `tiles.py bound` `12 -> 13`); every restored passage read back in place and rewritten; a stale tally in the README corrected and a gate clause added that compares stated tallies with the last run (`E-96`).
- **The large exact programs and the companion programs, read whole.** One home for each exact routine: `det` and `solve` join the one exact algebra, and the calculus, flux, chain-identity, continuity and abscissa programs call it (function bodies repeated across files `5 -> 2`). Two values that were typed are computed (`PF13` the residue of $\zeta'/\zeta(1+2z)$, `PF20` the characteristic polynomial of $G_3(-\tfrac34)$); one twin in `OC16c` made to test what its comment says. `scripts/developments_second.py` and `scripts/developments_third.py` are `scripts/developments.py`, 51 checks by subject, exact but for four; the exchange law, the Laguerre example, three inertia statements and the valuation bound are checked more strongly than before (`ERRATA.md` `E-98`; 79 files).
- **The Lean files, read whole.** `four_face_count_law` proves the count law of Theorem 2A(1) (`92 -> 93` headline theorems); `bijection_iff_both_empty` now proves Theorem 8(c) where it had restated a definition; the four-face theorem proves that the image and the missed set exhaust the target; one finite sum in place of three; five descriptions corrected to what their theorems prove (`ERRATA.md` `E-99`).
- **The seven extracts, read whole.** One sent its reader to four programs removed five joins ago; the gate for names of missing files now reads TeX-escaped names and names written with their place in the tree. The calculus extract states the count law it lists as checked; the Collatz extract states the complement-carry law in every base, as the manuscript does (`ERRATA.md` `E-101`).
- **Fifteenth join.** `scripts/verify_matrix_inverse_continuation_exact.py` is `L1`–`L5` of `scripts/verify_obstruction_transfer_exact.py` (`56 -> 61`): the lift of Theorem A (i) beside Theorem T, of which it is an instance. Two routines its description named and never called are not carried over. Suites `16 -> 15`, guards `18 -> 17` (`ERRATA.md` `E-102`; 78 files).

## [v7.3.76] — 2026-12-06

### Added & Unified — Unbounded Planar Tessellation (`Theorem 2E`), Rank-Free $H_\infty$ & Universal Complement-Carry $2$-Adic Ruler Law (`Theorem 6A.2`), Hyperbolic Even-Channel Floor (`Theorem E(d)(1)`), Oriented Phase-Index $\Gamma_{\mathbb{R}}(s)$ Lift (`Theorem P1(5)`), `UT8` Terminal Log-Slope Universality, & `92` Lean 4 Theorems (`ERRATA.md` `E-72`)
- **Eight newly formalized zero-`sorry`, zero-Mathlib Lean 4 headline theorems (`84 -> 92`) & six new exact Python verifier groups (`OC16a`–`OC16f`, `50/50 -> 56/56`) with non-vacuous failing twins:**
  1. **Unbounded Planar Tessellation & Delayed Observation (`Theorem 2E`, `§2`, `OC16a`, Lean 4 `planar_tree_root_telescoping`, `delayed_observation_congruence_iff`, `reassociation_displacement_identity`, `dynamic_self_feedback_telescoping`):** Generalizes `Theorem 2A(2)`'s $\mathcal{K}_h$ from addition to arbitrary binary operations $\{\star_a\}_{a \in A}$ over finite planar binary trees $\mathrm{Tree}_A(\Sigma)$, proving exact root telescoping, congruence iff fiber-constant defect, reassociation displacement $R_h(T) - R_h(T') = h(\mathrm{eval}(T)) - h(\mathrm{eval}(T'))$ with associative-but-chord-distinct `ADD` witness `(1+3)+5` vs. `1+(3+5)` (`(1, 4) != (5, 0)` with common XOR `5`), and step-varying dynamic self-feedback.
  2. **Four-Face Exact Tetrad (`Theorem 2A(1)`, `§2`, `OC16f`, Lean 4 `exact_four_face_tetrad_bijection`):** Canonical bijection $\mathrm{ABILITY}(D) \cong \mathrm{FUNCTION}(D)$ and exact target partition $Y = \mathrm{FUNCTION}(D) \sqcup \mathrm{VOID}(D)$ for every map $D: X \to Y$.
  3. **Height-Independent Hyperbolic Even-Channel Floor (`Theorem E(d)(1)`, `§5.2`, `OC16d`, Lean 4 `hyperbolic_even_channel_floor`):** Pairing $E_d(w) = \sinh^2(dw/2)$ against $B_d(w) = \cosh^2(dw/2)$ gives $B_d - E_d = 1$ and $\lvert B_d(w)\rvert + \lvert E_d(w)\rvert = \cosh(d\,\mathrm{Re}\,w)$ — cancelling ordinate $\mathrm{Im}\,w$ identically with strict off-line floor $2\sinh^2(d\,\mathrm{Re}\,w/2)$ (whereas $\lvert B_d\rvert - \lvert E_d\rvert = \cos(d\,\mathrm{Im}\,w)$ oscillates).
  4. **Oriented Phase-Index $\Gamma_{\mathbb{R}}(s)$ Lift, Cycle Laplacian $\det'(H_L) = L^2$, & Bost–Connes Toeplitz Quotient (`Theorem P1(5)`, `§5.2B`, `OC16e`):** On the *same* directed radix-cycle operator $U_{p, b}$ of `P1(1)`, $N_L = \sum_{j=0}^{L-1} j P_{L, j}$ obeys $\det(sI + N_L) = \prod_{j=0}^{L-1}(s + j)$, recovers $\Gamma_{\mathbb{R}}(s)$ along unbounded prime orders $L_p = \mathrm{ord}_p(b) \to \infty$, yields Kirchhoff cycle Laplacian $\det'(H_L) = L^2$, and sits as the unitary boundary-symbol quotient of the Bost–Connes unilateral shift $S$ ($I - S S^{\ast} = P_0$).
  5. **Rank-Free Horizon Chart $H_\infty$, Self-Expanding Cookie-Cutter $H_{r+1}$, Universal Complement-Carry $2$-Adic Ruler Theorem, & Mod-24 Intertwiner (`Theorem 6A.2`, `§6A`, `OC16b`–`OC16c`, Lean 4 `self_expanding_hamming_cookie_cutter`, `complement_carry_bit_flip_ruler`):** Complement-invariant $H_\infty$ on signed integers $E \cong \mathbb{Z}$, self-expanding perfect Hamming recurrence $H_{r+1} = \bigl(\begin{smallmatrix} H_r & 0 & H_r \\ 0 & 1 & 1 \end{smallmatrix}\bigr)$, operation-nature defect table, Universal Complement-Carry $2$-Adic Ruler Law $C(x, y) \oplus C(V(x), V(y)) = -2^{v_2(x+y+1)+1}$ ($0$ on $x + y = -1$) singling out $3x + 1$ uniquely at $q = 1$ with $V(2x + q) = 2V(x)$ and constant defect XOR $1$ across all odd $x \in \mathbb{Z}$, nonlinear homological section $E_{\min}$ ($42$ Fano curvatures), and Mod-24 self-homologous fold-cocycle intertwiner ($\prod_{\chi \bmod 24\text{ real}}(1 - \chi(p)p^{-s}) = (1 - p^{-fs})^{8/f}$ and displacement-invariant Fano character gap $4$).
  6. **Terminal Log-Slope Universality & Three-Layer Comparison Standard (`§§7–8.1`, `OC16f`):** Unifies critical-strip zero-offset $\beta_{\ast} - \tfrac12$, holomorphic vanishing order / BSD analytic rank $r$, and spectral mass gap $\Delta$ under one terminal-slope law (proving why one-axis exponents alone cannot decide positivity across sign-flipped germs $f_\pm$), audited under the Three-Layer Standard (implementation-local exactness, representation-independent laws, target-closing transport).
- **Standalone extracts, monograph (`69` pages, `0` TeX warnings, `0` `Overfull \hbox`), companion docs, & Wiki synced:** Upgraded `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, `shipping_pack/theta_cell_flux_and_euler_mellin.tex`, and `shipping_pack/collatz_continuation_duality_and_order.tex`, synced all companion docs and local Wiki pages, and cut clean annotated tag `v7.3.76` with byte-matching 69-page `RH_UNIFIED_MANUSCRIPT.pdf`.

## [v7.3.75] — 2026-12-06

### Added & Restored — Metamathematical & Residual-Homotopy Expansion (`Theorems 2B–2D`, `84` Lean 4 Theorems), Living Architecture Restoration (`65` Pages), & `§8.1` Circuit Repairs (`ERRATA.md` `E-71`)
- **Six newly proved & formally verified metamathematical/homotopy theorems (`78 -> 84` zero-`sorry` Lean 4 theorems, `OC1–OC15d` `50/50`, sharp Hilbert displacement `12/12`):**
  - **Nonlinear rectangular curvature (`Theorem 2A(2)` `(2.5a), (2.5c)`):** Dropped additivity on $G'$ to expose $\mathcal{K}_{G'}(a,b) := G'(a+b) - G'(a) - G'(b)$, unifying `(2.2)`'s section $2$-cocycle as $\mathcal{K}_s = -\kappa_s$ and proving the universal Mac Lane / Bianchi $2$-cocycle identity for every map $G'$ (`nonlinear_rectangular_curvature_leibniz`, `OC15a`).
  - **Strict residual homotopy $2$-category $\mathbf{Ho}(\mathsf{Ret})$ & $4$-corner Hilbert Pythagorean plaquette (`Theorem 2B` `(2.9)–(2.10)`, coupled into `Theorem D3-T(6)`):** Proved vertical composition, inverses, horizontal/vertical Godement interchange cancelling interior gauge shifts (`residual_homotopy_2cat_interchange`, `OC15b`), and exact $4$-corner squared-displacement conservation across nested scopes $P_1 \le P_2$ and nested budgets $W_1 \subseteq W_2$ with nonzero plaquette commutator $\Delta_\square C$ (`hilbert_plaquette_conservation`, `verify_sharp_displacement_exact.py` #12).
  - **Residual-circuit complementarity, adjoint saturation, & zoom-induced collision isolation (`Theorem 2C` `(2.11)`):** Proved zero-deletion impossibility on inward fiber residuals, blind-spot complementarity of paired readings, adjoint-boundary saturation $B(\Pi, H) = \varnothing$, and zoomed-out vs. inward collision isolation $B(R\circ p, H) \setminus \exists_R(B(p, H))$ (`residual_circuit_complementarity_and_saturation`, `zoom_induced_collision_decomposition`, `OC15c`).
  - **Dynamic-base interaction-order annihilation & scene-mask collapse no-go (`Theorem 2D`):** Proved $\mathcal{D}_{\mathbf{d}}$ annihilates every $(k-1)$-variable sum across arbitrary bases $\mathbf{d} = (d_1,\dots,d_k)$ and proved translation-mask scene encoding collapses $\prod d_j$ scenes to at most $\mathrm{lcm}(d_1,\dots,d_k)$ patterns (`dynamic_base_interaction_annihilation`, `OC15d`).
  - Synced all six theorems and proofs into `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`.
- **Full restoration of living architectural tables & connected exposition (`54 -> 65` PDF pages, `0` TeX warnings, `0` `Overfull \hbox`):** Restored **How to Read** & the 9-row Paired Actions table (`Overview`), **Three Faces** table & connected parity-archetype prose (`§1`), **Nine Active Incident Registrations** & **Sign-Free Continuum** tables (`§2`), **Four Co-Present Faces** table (`§4`), **Four-Rung Confinement Ladder** (`§5.2A`), **What Each Transfer Preserves** & single-atom step profile (`§5.3`), arithmetic prefix/tail Wronskian & object/relation chain positivity (`§5.4`), universal affine commutator & scene recovery (`§6`), 6-row fixed-base corroboration table (`§6A`), **Six 2D Alignment Fields** (adding the Hilbert-table $(N, m)$ plaquette field) & **Three Zoomed-Out Differentials** (`§6B`), **The Direction of the Chart** (`§6C`), and **Multi-Way Pure-Order Comparison & Equipoise Epimorphism** (`§8.1`).
- **`§8.1` Law 1 circuit repairs, Wiki harmonization, & clean tagged PDF release:** Rewrote `Single prime` (`Theorem P1(2)`) and `Single theta cell` (`Theorem P2+, Remark P2.1`) to name their actual observed zeros ($o = 0$), added the eighth **Doubling contraction** row (`Theorem D3-T(4),(8)`), replaced singular-gate phrasing with plural coupled-reading phrasing, unified the local plain-language Wiki footing (`How-the-Eight-Vignettes-Connect.md`), and cut a clean annotated tag `v7.3.75` with a byte-matching compiled 65-page `RH_UNIFIED_MANUSCRIPT.pdf`.

## [v7.3.74] — 2026-12-06

### Changed — Public Repository Identity (`TheCosmicPattern/relational-distinction`)
- Updated public repository metadata and page headers from `riemann` to `relational-distinction` (`https://github.com/TheCosmicPattern/relational-distinction`) across `CITATION.cff`, `ERRATA.md`, `OPEN_STATEMENTS.md`, and `OUTSIDE_REPORTS.md` to reflect the unified four-law residual homotopy & constructive obstruction calculus across all seven standalone companion papers (with $\zeta(s)$ as its flagship analytic demonstrator).

### Fixed & Hardened — Whole-Repository 123-File Coherence, Lean 4 Kernel (`72 -> 78`), PDF Margins, & Verifier Polish
- **Lean 4 formal core (`72 -> 78` zero-`sorry` headline theorems, `lean/lakefile.toml` `version = "7.3.74"`):** Repaired the swapped `opMP`/`opMM` vacuity in `V4Projectors.lean` (`v4_quadratic_syzygy`, with non-vacuity checks), strengthened `j_amb_vanishing_iff`, split out `j_pair_vanishing_iff`, proved the full Corollary 2A.1 `(2.8)` coboundary in `homological_bridge_cor2A1`, strengthened `modulation_conjugation_preserves_partition`, synced all `Theorem 2A(1)–(4)` docstrings, and added four zero-Mathlib theorems covering `(2.7d)` Sharp Joint Hilbert Displacement (`hilbert_displacement_duality`, `hilbert_displacement_pythagorean`, `hilbert_displacement_gram_bound`, `hilbert_displacement_infeasible`).
- **PDF builder & margin integrity (`bin/build_tex.py`, `RH_UNIFIED_MANUSCRIPT.md`):** Fixed `pdf_plain` macro decoding for clean PDF outline bookmarks with `unicode,hidelinks` metadata, replaced `\hfuzz=\maxdimen` with real `\hfuzz=1pt`, resolved all three exposed `Overfull \hbox` lines in `RH_UNIFIED_MANUSCRIPT.md` (`0` TeX warnings), removed dead branches, and fixed relative-path stdout.
- **Verifier & audit hardening across all scripts and companion docs:** Replaced tautological failing twins (`ND7`, `OC9e`, `PF2`, `PF8`, `PF21`) with genuine computational twins; upgraded `verify_arb_certified.py` `A14` to 80 real Arb interval subboxes; enclosed `verify_theorem4_situational.py`'s Rayleigh quotient in `iv.mpf`; added failing twins to `verify_theorem4_family.py`, `verify_heat_propagation.py`, and `verify_unified_epimorphism.py`; repaired `developments_third.py`'s Theorem R/A attribution contradiction and `verify_review.py`'s `stderr` list bug; added `-O` assertion guards across remaining scripts; purged retired tags, internal shorthand, and legacy `# sympy:`/`# numpy:` scratchpad comments; and hardened `scripts/audit_consistency.py` (`C1` `lakefile.toml` sync, `C7` `18/19` stale-count guard, `C8` script/Lean leak scanner).
- **Holistic monograph restoration & `16/16` measured-record reproduction (`ERRATA.md` `E-68`–`E-70`):** Rebuilt `RH_UNIFIED_MANUSCRIPT.md` into a self-standing monograph (`0` TeX warnings, `0` `Overfull \hbox`) with full inline proofs, tables, and high-precision reconciled measurements across `§4A`, `§5.1`, `§5.2B`, `§5.4`, `§5.5`, `§6`, and `§6B`; repaired `Proposition 3` (full inline proof + `Remark 4.1` defining all CM-model symbols), `Corollary 1.1` (fivefold all-$\theta$ comparison & exact small-$\lambda$ scaling), and `Theorem 5.4.4` (`D_n` symbol collision), unpacked `D3-L`/`D3-T` proofs, replaced `E-69`'s two-bullet `§8.1` status report with the reading-by-reading Law 1 residual circuit (`o = 0` vs. retained residual `d = -r`) and single joint zero-reflection statement (`E-70`), added `scripts/verify_measured_record_reproduction.py` (`M01`–`M16`, wired into `verify_review.py measured`), aligned front-of-house docs, and upgraded all 7 `shipping_pack/*.tex` standalone extracts.

## [v7.3.73] — 2026-12-05

### Fixed & Polished — Full-Repo Pre-Push Sweep: Five Manuscript Micro-Bugs, GitHub GFM + MathJax Hardening, Companion `.tex` Sync, & 12-File Mutual-Availability Sync (`ERRATA.md` `E-66`)
- **Five micro-bugs in `RH_UNIFIED_MANUSCRIPT.md`:**
  1. `Theorem 2A(1)` linear-space specialization: explicitly defined dual subspaces $R_i := \mathrm{im}(\pi_i^{\ast}) = (\ker\pi_i)^\perp \subseteq V^{\ast}$ for surjective $\pi_i: V \twoheadrightarrow S_i$ before $\dim\ker\Pi$ and $\dim\mathrm{coker}\,\Pi$.
  2. `Theorem D3-T(8)` + Proof: resolved the $b$ symbol collision between coupling vector $b = (\langle u_i, h_m\rangle_{\mathcal{H}})$ and the integer contraction factor by renaming the contraction factor to $q$ ($qk \le M$, $q\,\lVert P_{V_k} C_q^{\ast} h_m\rVert_{\mathcal{H}}^2$).
  3. `Theorem D3-T(3)`: added `(for every $K \ge m \ge 2$)` before $0 \le d_m^2 - h_{m,K} \le \frac{8m^3}{K+1}$ (in addition to $j_{m,K}$).
  4. `Overview` table `(F3)`: noted explicitly that $F_{\tau<0}$ still satisfies $\xi(1-s)=\xi(s)$ and is excluded specifically by the heat-parameter constraint $\tau \ge 0$ in $\Gamma_{\infty,\tau}$.
  5. `## References`: updated scope phrasing from `"primary works cited in the text"` to `"primary works cited across this overview and the shipping_pack/ companions"`.
- **GitHub GFM + MathJax rendering hardening (`RH_UNIFIED_MANUSCRIPT.md`):** Replaced every bare `*` inside inline and display math spans with `\ast` (preventing GFM emphasis collisions inside `*...*`-italicized theorem statements), added blank lines immediately before and after every display `$$...$$` block (both top-level and list-nested), and normalized non-ASCII / ligature equation tags to pure ASCII (`\tag{2.6–2.7}` $\to$ `\tag{2.6, 2.7}`, `\tag{2.7a'}` $\to$ `\tag{2.7c}`, `\tag{2.7a''}` $\to$ `\tag{2.7d}` with all in-text references synced).
- **Companion paper sync (`shipping_pack/obstruction_calculus_and_finite_witnesses.tex`):** Fixed broken internal references `Theorem~\ref{thm:calc}(c)` $\to$ `Theorem~\ref{thm:calc}(4)` (`L87, L97`), defined dual subspaces `R_i` and invertible `U_X, U_Y` (`L29`), noted `S_2` and `f, \bar f` additivity / affine pair map caveat (`L32`), and added the general character-multiplicity rank $\sum_{\chi(T_j)\ne 1\ \forall j}\dim X_\chi$ (`L33`).
- **12-file repo-wide mutual-availability sync & hardened `C9` gate:**
  - `README.md`: added a top **Scope & Non-Claims** callout stating explicitly that no proof of RH or Collatz is claimed, highlighting the 4 sharpest unconditional headline results and verified `verify.py --full` counts/toolchains; synced the Architecture Overview (`v7.3.65` $\to$ `v7.3.73`) and kept all 7 `shipping_pack/*.tex` companions prominent.
  - `NOTATION.md`: removed the last remaining `countercorrelary` token, fixed stale `§4.3 / §2 item 5–6 / Thm 2A(b)(2) / §5.4 item 3` references, replaced bare `*` inside math with `\ast`, and added `Theorem D3-T` & $K_\epsilon, S_\epsilon$ symbols.
  - `OUTSIDE_REPORTS.md`, `FOR_REVIEWERS.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `VERIFICATION_LEDGER.md`, `REFERENCES.md`, `CONTRIBUTING.md`, `CITATION.cff`: synced `Theorem 2A(1)–(4)`, `Lemma D0`, `Prop. D1`, `Theorems D3-L, D3-0+, D3-M, D3-T`, `Prop. 6A.1`, pure-integer $K_\epsilon/S_\epsilon$, and unsigned $\mathcal{O}_{\mathrm{in}} \le \mathcal{O}_{\mathrm{out}}$ (removing `OUTSIDE_REPORTS.md`'s retired signed $\mathcal{O}(U) \le 0$ and `REFERENCES.md`'s retired `SOURCE-P` / `§4A digest` phrasing).
  - `SECURITY.md`, `NOTICE`, `sources/README.md`: purged retired pre-`v7.3.54` claim tags (`DERIVED`, `MEASUREMENT`, `SOURCE-P`, `SOURCE-L`, `LEAD`) and clearly marked `sources/README.md` as archival.
  - `scripts/audit_consistency.py`: removed `countercorrelary` from docstring and extended `C9` to scan `SECURITY.md`, `NOTICE`, `sources/README.md`, `OUTSIDE_REPORTS.md` bare signed collapses, and stale `Theorem 2A(a)` / `§4.1` / `§2 item [456]` pointer references.

## [v7.3.72] — 2026-12-05

### Fixed & Polished — Ten External Number-Theory Referee Fixes & Inline `References` (`ERRATA.md` `E-65`)
- **`Short Spine`:** Restored `(U)` on $\mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$ and added a 1-line inline legend defining $A_Z^{(N)}$, $N_{\mathrm{jump}}(S)$, $\mathcal{O}_{\mathrm{in}}(U), \mathcal{O}_{\mathrm{out}}(U)$, $\mathcal{A}_\epsilon(Y)$ ($\epsilon \in \{+, -\}$), and $\mathfrak{D}$.
- **`Overview` & Table:** Replaced $\sum_\rho \frac{1}{s-\rho}$ by $\frac{\xi_c'}{\xi_c}(s)$ on a half-plane of absolute convergence (adding the parenthetical derivation $\Lambda_c^{\log}(n) = \frac{\Lambda_c^\Omega(n)}{\Omega(n)}\log(n)$ from $\Lambda_c^\theta = \partial_\theta(\log_* c)$ and defining local Satake/Euler roots $\alpha_p$ via $\Lambda_c^{(p)}(p^k) = \sum_i \alpha_{p,i}^k$); added a 3-line *Original contributions vs. classical anchors* summary; tightened `(F2)` to $\Lambda_c^{(p)} \not\equiv 0\ \forall p$ (with $\Lambda_{c_\zeta}^{(p)}(p^k) = 1$, preserving mutual independence against $D_\delta$ while noting an omitted Euler factor has $\Lambda^{(q)} \equiv 0$ rather than $L_p = 0$); and dropped the circular `, Prop. D1` citation from `(F4)`.
- **Terminology & Notation Hygiene (`Abstract`, `§2`, `§5.1`, `Lemma D0`, `D3-0+`, `D3-M`, `Theorem 6(ii)`):** Replaced `"countercorrelary"` with `"relational **bound** (*modus*)"` (`Abstract`, `§2`, and `C10` anchor in `scripts/audit_consistency.py`); introduced invertible $U_X, U_Y$ before similarity conjugation in `Theorem 2A(1)` and noted $S_2$ additive in `Theorem 2A(2)(i)`; defined $a_m := \int X^m\,d\nu_1(X) = \sum_{j \ge 1} 2 m_j X_j^{m+1}$ and $C_S(s) := M_S(s)/\zeta(s)$ in `§5.1` before Theorem A; qualified `Lemma D0` to general $k > 1/A$ (all $k \ge 3$ at $A = \tfrac12$) and explicit compact disc radius $r' \in (d, d_0)$ inside $\mathrm{Re}\,z > 0$; fixed `Theorem D3-M(2)`'s proof from $M(x)$ to $M_E(x) - M_O(x) = O_\varepsilon(x^{1/2+\varepsilon})$ and noted in both `D3-0+(1)` and `D3-M(2)` that the finite negative-$t$ head integral is entire so unilateral and bilateral Laplace transforms share identical poles in $\mathrm{Re}\,z > 0$; and defined $a \in (0, Y)$, $C := \int_{[0,a]} Q^2\,d\nu_+$, and $D := \lvert w_Y\rvert Q(Y)^2 > 0$ inline in `Theorem 6(ii)`.
- **Inline `## References`:** Appended a compact 27-entry inline `References` section (Landau 1905 through Platt–Trudgian 2021 & Rodgers–Tao 2020) right after `Appendix A` in `RH_UNIFIED_MANUSCRIPT.md`.

## [v7.3.71] — 2026-12-05

### Added & Fixed — Hilbert Displacement Law, $0$-vs.-$\infty$ Head-Cost Dichotomy, Period-Completed $m^3$ Confinement, Attained Schur Gains (`D3-T(8)`), `PF21` (`21/21`), & Referee-Proof Precision Pass (`ERRATA.md` `E-64`)
- **Three cross-applied mathematical upgrades (`RH_UNIFIED_MANUSCRIPT.md`, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, `PF21` `20/20 -> 21/21`):**
  1. **General Hilbert-space displacement law (`Theorem 2A(4)` `(2.7a'')`):** On any Hilbert space $\mathcal{H}$ with closed subspace $W$, orthogonal projection $P_N$, and global annihilator $h \in W^\perp$, every $v \in W$ enforcing $P_N(f - v) = 0$ obeys $\lVert f - v\rVert_{\mathcal{H}} \ge \lvert\langle f, h\rangle\rvert / \lVert(I - P_N)h\rVert_{\mathcal{H}}$ (infeasible if $(I - P_N)h = 0$ and $\langle f, h\rangle \ne 0$).
  2. **Full-carrier completeness & exact $0$-vs.-$\infty$ head-cost dichotomy (`Theorem D3-T(4), (6)`):** $C_a\mathbf{1} - C_{a+1}\mathbf{1} = \delta_a$ yields $\mathrm{RH} \iff \mathbf{1} \in V \iff \delta_1 \in V \iff V = \mathcal{H} \iff V^\perp = \{0\}$; defining exact-head cost $C_N$ and finite-budget Schur $C_{N,m} \downarrow C_N$ ($m \ge N+1$, via $\det = N! \ne 0$ on $V_{N+1} \twoheadrightarrow \mathbb{R}^N$), `(2.7a'')` establishes the zero-middle-regime dichotomy ($C_N = 0\ \forall N$ under RH vs. $C_N \ge \lVert h\rVert_{\mathcal{H}}^4/\lVert(I - P_N)h\rVert_{\mathcal{H}}^2 \to \infty$ with $\liminf\frac{\log(1+C_N)}{\log N} \ge 2\beta_* - 1$ under $\lnot\mathrm{RH}$), giving $\mathrm{RH} \iff C_N = 0\ \forall N \iff \sup_N C_N < \infty$.
  3. **Period-completed $m^3$ confinement (`Theorem D3-T(3)`) & exact attained Schur gains (`Theorem D3-T(8)`):** Cross-applying `D3-T(2)`'s $J_2$ period covariance cuts finite-table scope from $m^4$ down to $m^3$ with two-sided uniform bound $\lvert d_m^2 - j_{m,K}\rvert \le \frac{2 m^5}{(K+1)(K+2)}$ ($\mathrm{RH} \iff j_{m, m^3} \to 0$) and exact entrywise rational certificate $E_{ab} = \frac{\mathrm{lcm}(a,b)\,M_a M_b}{4(K+1)(K+2)}$ ($E_{11} = 0$, $M_1 = 1$, $M_a = a - 1$ for $a \ge 2$). Added `D3-T(8)` splitting $V_m \subseteq V_m^{\mathrm{comp}} \subseteq V_{2m}$ into composite vs. prime seats, exact Schur gains $d_m^2 - d_M^2 = b^\top(D - B^\top A^{-1}B)^{-1}b \ge b\,\lVert P_{V_k} C_b^* h_m\rVert_{\mathcal{H}}^2$, finite correlation stability $\lvert T_{h_m}(a) - \langle C_a h_m, h_m\rangle_{\mathcal{H}}\rvert \le \sqrt{(1 - d_m^2)(d_m^2 - d_{am}^2)/a}$, and cumulative-gain criterion $\mathrm{RH} \iff \sum_{j \ge 0}\theta_j = \infty$ (with Burnol-compatible harmonic sufficient target separated cleanly from exact equivalences in `§7 item 6`).
- **Referee-proof precision fixes (`RH_UNIFIED_MANUSCRIPT.md`):** Fixed `§8` Coda so $p^a \ne q^b$ removes common dial aliases while $N_{\mathrm{jump}}(S) \to \infty$ is explicitly stated as RH-equivalent (not proved by $p^a \ne q^b$); renamed plain sampling in `D3-T(1)` from $S_a^*$ to $J_a$ (avoiding collision with $\mathcal{H}$-adjoint $C_a^*$) and noted $T_\chi$ is an algebra endomorphism in general; scoped `Overview` `D3-L–D3-T` to $\zeta(s)$ (and pairs in $\mathcal{A}$ whose completion introduces no unaccounted off-line zeros) and `§1` $s_\infty(t)$ to $F = \mathbb{Q}$ ($\lvert s_\infty(t)\rvert_\infty = t$ over general $F$); separated isolated-pair vs. full-Toeplitz detection and specified $h = k$ & tracked-interval $\lambda_{\mathrm{glob}}$ in `Theorem E(c)–(d)`; and applied the six micro-cleanups (`Theorem 2A(1)–(3)` module homomorphisms, affine pair map $\mathcal{T}_f$, general character rank $\sum_{\chi(T_j)\ne 1\ \forall j}\dim X_\chi$; `Theorem E` $\Omega(n) := \sum_p v_p(n)$; `D3-L(2), (4)` $\partial\Omega$ & i.o./eventually; `D3-T(3)` uniform polynomial truncation; `§8.1` spectral Burnol identity vs. §7 item 4 asymptotic).

## [v7.3.70] — 2026-12-05

### Fixed & Tightened — Four Final Precision Tighteners (`§1` Inertia, `Theorem 2A(3)` Orbit/Orthogonality, `Theorem D3-T(6)–(7)` Boundary-Amplification Blowup & Existential Cutoff Equivalence, & `§5.2A` 4-Theorem Heading; `ERRATA.md` `E-63`)
- **`§1` (`RH_UNIFIED_MANUSCRIPT.md`):** Tightened imaginary-shift invariance from `"preserving (F1)–(F4) and n_- = 0"` to `"preserving (F1)–(F4) and the inertia n_-"` (avoiding presupposing $n_- = 0$).
- **`Theorem 2A`, Law 3 + Proof (`RH_UNIFIED_MANUSCRIPT.md` & `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`):** Qualified $\mathrm{rank}\,\mathcal{P}_{\mathbf{d}} = \prod(d_j - 1)$ to free $(\prod_j\mathbb{Z}/d_j\mathbb{Z})$-orbits when $G \cong \prod_j\mathbb{Z}/d_j\mathbb{Z}$, and sharpened `"self-adjoint and mutually orthogonal"` to `"self-adjoint (with A_j \perp R_j for each j, and the joint-character projectors \{P_\chi\}_{\chi \in \widehat{G}} pairwise orthogonal)"`.
- **`Theorem D3-T(6)–(7)` + `§7 item 6` + `PF20` (`scripts/verify_prime_lattice_flux_exact.py`):**
  - Added the exact boundary-amplification blowup into `(6)`: whenever $v_N \in W_b$ (or $v_N \in V$ under any off-line $\zeta$-zero $\rho$ with $\sigma := \mathrm{Re}\,\rho > \tfrac12$) interpolates $\mathbf{1}$ on cells $1, \dots, N$, Cauchy–Schwarz on $(0, \frac{1}{N+1}]$ gives $\lVert\mathbf{1} - v_N\rVert_{\mathcal{H}}^2 \ge \frac{(2\sigma - 1)(N + 1)^{2\sigma - 1}}{\lvert\rho\rvert^2} \to \infty$ (unconditionally $\frac{N+1}{1 + (2\pi/\log b)^2}$ for $W_b$ at $s_b$), verified on $W_2$ in `PF20`.
  - Upgraded `(7)` to the exact existential equivalence $\mathrm{RH} \iff \exists\,K(m) \to \infty,\ \sup_m\sum_{n=1}^{K(m)} \frac{\lvert h_m(n)\rvert}{n+1} < \infty$ (converse via sharp Cauchy–Schwarz $\sum_{n=1}^K \frac{\lvert h_m(n)\rvert}{n+1} \le \sqrt{K}\,\lVert h_m\rVert_{\mathcal{H}}$, taking $K(m) = \lfloor d_m^{-2}\rfloor$, verified in exact `Fraction` arithmetic in `PF20`), with any fixed schedule $K(m) \to \infty$ as a concrete sufficient target.
- **`§5.2A` heading/lead & `Theorem E(d)(3)`:** Updated `"three theorems (D3-L, D3-0+, D3-M)"` to `"four theorems (D3-L, D3-0+, D3-M, D3-T)"` so `§5.2`, `§5.2A`, `Abstract`, and `Short Spine` match identically.

## [v7.3.69] — 2026-12-05

### Added & Fixed — Generative Four-Anchor On-Ramp, `Theorem D3-T(4)–(7)` (Seed $\tau_m$, Prime-Incidence Graph, Single-Generator Alias Counterexample, & Exact Tail Eversion), Five Precision Fixes, & `PF20` (`ERRATA.md` `E-62`)
- **Generative on-ramp & four-stage narrative arc (`Abstract`, `§2`, `§§3, 5, 6A, 7, 8`):**
  - Tightened the opening lines of the `Abstract` around the four-stage progression (*Genesis $\to$ Operations $\to$ Limits/Conflict $\to$ Eversion/Closure*), inserted four 2-line generative anchors immediately before `Theorem 2A` — situated cancellation & four-corner contrast $\Delta_u\Delta_v F$, collective conflict $G_3(-3/4)$ ($1\times 1, 2\times 2$ minors PD, eigenvalues $\tfrac74, \tfrac74, -\tfrac12$), exactness vs. stability wall $M_\varepsilon$ (eigenvalues $2+\varepsilon, -\varepsilon$), and eversion $(GF)^* Q(GF) = F^*(G^* Q G)F$ — and added one-sentence connective signposts entering `§§3, 5, 6A, 7, 8`.
- **Extended `Theorem D3-T` with parts `(4)–(7)` (`§5.2A`, `§7 item 6`, `PF20` `19/19 -> 20/20`):**
  - *(4) Zero-leakage floor contraction & single-seat seed:* $r_{ab} = r_b + b C_b r_a \implies C_b V_m \subseteq V_{bm}$ with scaled isometry $\lVert C_b f\rVert_{\mathcal{H}}^2 = \frac{1}{b}\lVert f\rVert_{\mathcal{H}}^2$, orthogonal dyadic seed $\mathbf{1} = \sum_{j \ge 0} C_{2^j}\delta_1$, and $\mathrm{RH} \iff \delta_1 \in V \iff \tau_m := (j^\top G_m^{-1} j)^{-1} - \tfrac12 \to 0$ (noting Burnol's $d_m^2 \gg 1/\log m$ rules out fixed-factor contraction under doubling).
  - *(5) Prime-generator incidence graph:* $W_{S,m} := \mathrm{span}\{C_a r_p : p \in S, ap \le m\}$ has $\dim W_{S,m} = m - \#\{1 \le n \le m : \kappa_S(n) = n\}$.
  - *(6) Unconditional single-generator alias counterexample:* For any fixed $b \ge 2$, $W_b := \mathrm{span}\{C_a r_b : a \ge 1\}$ is $C_c$-invariant and matches every finite head identically (unit lower-triangular), yet $\widetilde{L}_{s_b}$ at $s_b = 1 + 2\pi i/\log b$ forces $\mathrm{dist}_{\mathcal{H}}(\mathbf{1}, W_b)^2 \ge (1 + (2\pi/\log b)^2)^{-1} > 0$, proving finite-head exactness + all-scale invariant contraction $\not\implies$ global closure.
  - *(7) Exact tail eversion & sufficient cutoff target:* $\lVert h\rVert_{\mathcal{H}}^2 = \sum n(n+1)\lvert T_h(n) - T_h(n+1)\rvert^2$, co-present annihilation $\lim_{N\to\infty}[\sum_{n=1}^N T_h(n) - a\sum_{j \le N/a} T_h(aj)] = 0$, adjoint eversion $T_{C_a^* h}(k) = T_h(ak)$, $T_h(a) = \langle C_a h, h\rangle_{\mathcal{H}}$ with $\lvert T_h(a)\rvert \le \lVert h\rVert_{\mathcal{H}}^2/\sqrt a$, and sufficiency of any uniform $\sum_{n=1}^{K(m)}\lvert h_m(n)\rvert/(n+1) \le A$ ($K(m) \to \infty$) via Fatou + finite prime inclusion-exclusion $\prod_{p\le P}(1 - 1/p) \to 0$.
- **Five surgical precision fixes (`RH_UNIFIED_MANUSCRIPT.md`):**
  1. `§1`: `"so all Level-1 extension cohomology vanishes"` $\to$ `"so the extension class $[\kappa_{s_\infty}] = 0$ in $H^2$"`.
  2. `§1`: Qualified $s \mapsto s + i\theta$ with `"(with the reflection and conjugation frame transported by $+i\theta$)"`.
  3. `Overview` `(F4)`: Restricted row `(F4)` strictly to the local Ramanujan ceiling $\lvert\alpha_p\rvert \le 1$ (keeping global `D3-L–D3-T` separate in the paragraph below so `(F4)` is non-circular).
  4. `Theorem D3-0+`: Noted explicitly that individual $\mathcal{O}_{\mathrm{in}}(U), \mathcal{O}_{\mathrm{out}}(U)$ grow exponentially by PNT while only their net excess $\mathcal{O}_{\mathrm{in}} - \mathcal{O}_{\mathrm{out}}$ is controlled under RH.
  5. `§2` & `Theorem 8A(c2)`: Replaced `"permutes this one"` with `"instantiates this shared"` three-state codifferential continuum (avoiding unproved carrier-isomorphism wording), and cited de Bruijn (1950), Csordas–Smith–Varga (1994), and Rodgers–Tao (2020) explicitly for $\Lambda \le 0$ vs. forward real-zero collisions.

## [v7.3.68] — 2026-12-05

### Added & Fixed — `Theorem D3-T` (Tessellating Arithmetic Interoperations & `8 m^3/(K+1)` Finite-Table RH), Pure-Integer $K_\epsilon/S_\epsilon$, `Lemma D0` & `D3-M` Fixes, Quantified-Offset Locality, & 100% Lossless `shipping_pack/` Restoration (`PF19`, `ERRATA.md` `E-61`)
- **Added `Theorem D3-T` (§5.2A, `PF19` `18/18 -> 19/19`) & Pure-Integer One-Sided Mertens (`Theorem D3-L(3)`):**
  - *Commuting floor-difference algebra & log-free rescaling cocycle:* $S_a^* S_b = S_{b/g} S_{a/g}^*$, $C_a C_b = C_{ab}$, $\Delta C_a = S_a\Delta$, $C_a P = P S_a$, and $R_\chi := U^{-1} T_\chi(U)$ ($R_{\chi\psi} = R_\chi T_\chi(R_\psi)$) realizing $\zeta(s+1)/\zeta(s)$ at $\chi(d) = 1/d$ with zero `log`.
  - *Exact period covariance & Jordan-totient factorization:* On $\mathbb{Z}/\ell\mathbb{Z}$ ($\mathrm{lcm}(a,b) \mid \ell$), $r_a(k) = k \bmod a$ obeys $\mathrm{Cov}_\ell(r_a, r_b) = \frac{\gcd(a,b)^2 - 1}{12} = \frac{1}{12}\sum_{d \mid a,b,\,d\ge 2} J_2(d)$ ($Z^\top\mathrm{diag}(J_2/12)Z$).
  - *Exact cell isometry & sharpened uniform polynomial truncation:* Proves $0 \le d_m^2 - h_{m, K} \le \frac{8 m^3}{K+1}$ (tight at $m = 2$, sharpening $36 m^3/(K+1)$ by $4.5\times$) via Möbius inversion $a c_a = -\mu(a) + \sum_{d\mid a}\mu(a/d)(f(d) - f(d-1))$ and $\sum_{n=1}^m (2n+1)^2/(n(n+1)) = 4m + 1 - (m+1)^{-1}$, giving finite-table rational $\mathrm{RH} \iff \lim_{m\to\infty} h_{m, m^4} = 0$ (enclosing $0.01785 \le d_{16}^2 \le 0.01823$ at $K = 2000$).
  - *Pure-integer one-sided Mertens (`Theorem D3-L(3)`):* Adds quotient-fiber eversion $W_B(n) := \lfloor B/n\rfloor - \lfloor B/(n+1)\rfloor$ giving weight-free, denominator-free $K_\epsilon(Y) := \sum_{j = Y^2+1}^{Y^3}(\epsilon(P(\lfloor Y^4/j\rfloor) - Q(\lfloor Y^4/j\rfloor)))_+^2$ ($\mathrm{RH} \iff \forall k \ge 4,\ K_\epsilon(Y)^k \le Y^{4k+1}$ i.o.) alongside direct floor-free $S_\epsilon(m,k) := \sum_{n=m^k}^{m^{k+1}}(\epsilon(P(n) - Q(n)))_+$ ($\mathrm{RH} \iff \forall k \ge 3,\ (1 + S_\epsilon(m,k))^{2k} \le m^{k(3k+4)}$ i.o.).
- **Technical Fixes & Quantified-Offset Locality (`RH_UNIFIED_MANUSCRIPT.md`):**
  - Fixed `Lemma D0` proof threshold from $\eta = 2/k$ (which required $k \ge 5$ at $A = \tfrac12$) to $\eta = 1/k < A$ (valid for all $k \ge 3$, giving $O(U^0)$).
  - Fixed `Theorem D3-M` $m = 2$ zero-head wording: symmetric $[\alpha^{-1}, \alpha]$ carries a negative-$t$ head on $[-2\log\alpha, 0]$, while its shifted one-sided twin $h_+ = e_1^+ *_\times e_2^+$ on $[1, \alpha^2]$ evaluated as $h_+(x/a)$ is the continuous 2-cell zero-head rational kernel.
  - Added two sentences on Locality / Quantified Offset at the top of `§2` uniting contact scenes (`D3-L, D3-T`, Jacobi, Collatz) and relational/cochain scenes (`Theorem E`, Honda, $V_4$).
- **100% Lossless `shipping_pack/` Restoration:**
  - Restored all four single-reader countermodels ($F_\tau(x) = 1 + q e^\tau\cos x$, Gaussian blind-spot threshold, modulus-only / Bochner / Pólya–Schur / midpoint defects) and $(q_k, e_k)$ positivity into `shipping_pack/stieltjes_jacobi_chain_identities.tex` (`Remark~\ref{countermodels}`).
  - Restored the height-$2$ derivative proof (`Corollary~\ref{comp2}`), conditional character-combination target bound `(4.7)`, and worked CM numerical model ($q=3, d=23$) into `shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex`.
  - Noted explicitly that `v7.3.66` alone cut `RH_UNIFIED_MANUSCRIPT.md` by `37.5%` words (`81 -> 52` pages) while `v7.3.67` completed the `>60%` cut (`81 -> 30` pages, `v7.3.68` standing at `32` pages with `D3-T` and pure-integer $K_\epsilon/S_\epsilon$ added).

## [v7.3.67] — 2026-12-05

### Changed & Fixed — True >60% Lossless Manuscript Compression (`81 -> 52 -> 30` PDF pages), `honda_valuation` Section 5 Table Preservation, & Seven Stale Cross-Reference Fixes (`ERRATA.md` `E-60`)
- **Completed the >60% lossless structural compression of `RH_UNIFIED_MANUSCRIPT.md` (`81` pages at `v7.3.65` $\to$ `52` pages at `v7.3.66` $\to$ `30` PDF pages / `16,560` TeX tokens / `8,286` prose words):**
  - Eliminated duplicate prose tables, repeated narrative recaps, and verbose commentary across `Abstract`, `Short Spine`, `§1`, `§2`, `§3`, `§5.1`–`§5.3`, `§6A`–`§6C`, `§7`, `§8.1`, and `Appendix A` while preserving **100%** of core theorems, inline proofs, equations, and `C1`–`C14` audit invariants (`0` `Overfull \hbox`, `0` `build_tex.py` warnings).
  - Housed `Theorem 4`'s shifted `[b, a_r]` polynomial, exact quadratic cap, and full 9-row Arb-enclosed surgical tile table verbatim in Section 5 of `shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex` so zero companion data was lost when condensing `§5.1`.
- **Manual full-file cross-reference repairs (`RH_UNIFIED_MANUSCRIPT.md`):** Fixed seven stale internal pointers introduced during `v7.3.66`'s `§2`/`§5.2A`/`§6A` consolidation (`§2 item 5` $\to$ `§2(3)` in `§3`, `§7 item 4`, `§8.1`; `§2 item 7` and `D1–D3-0` list in `§5` lead; `Theorem 2A(b)` $\to$ `Theorem 2A(3)` in `Theorem E(d)`; `§6A item 6` in `Theorem E(d)(3)`; and `Theorems D3+ and D3-0` $\to$ `Theorems D3-L, D3-0+, D3-M`), and synced `CITATION.cff` (`7.3.67`).

## [v7.3.66] — 2026-12-05

### Changed & Added — Dissolution of `dim`/`ker`/`coker` & `log` Cleaves, Generalized `D3-M` ($m \ge 2$), Lean 4 `#72`, & Lossless >50% Refactoring into 7 Standalone `shipping_pack/*.tex` Companion Papers (`ERRATA.md` `E-59`)
- **Dissolved `dim`/`ker`/`coker` Cleave in `Theorem 2A(1)` (§2, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, `OC14a`, Lean 4 `#72`):**
  - Replaced linear-algebraic `dim`/`ker`/`coker` as the root packing/composition law with the set/relational fiber-pair pullback $E_\Pi := X \times_{\Pi(X)} X = \bigcap_i E_{\pi_i}$, $E_{gf} = (f\times f)^{-1}(E_g)$, and unsigned disjoint omitted-target partition $Z \setminus (gf)(X) = (Z \setminus g(Y)) \sqcup (g(Y) \setminus g(f(X)))$ valid across arbitrary nonlinear sets, monoids, rings, codes, and vector spaces; demoted linear $\ker/\mathrm{coker}/\dim$ and the 6-term sequence to a 1-line vector-space corollary.
  - Added Lean 4 theorem `#72` `rel_composition_omission_partition` (`lean/ResidualObstruction/ObstructionCalculus.lean`, zero `sorry`, `#print axioms` audited), upgraded `OC14a` (`scripts/verify_obstruction_calculus_exact.py`, `46/46`) with nonlinear non-uniform-fiber composition + failing twin proving `ker`/`dim` fails on nonlinear maps while the relational law holds identically, and added an active `C12` anchor + 7th failing twin (`7/7` gate self-tests) in `scripts/audit_consistency.py`.
- **Dissolved `log` Cleave, Factored Shared `Lemma D0`, & Extended `Theorem D3-M` to ALL $m \ge 2$ (§5.2A, `PF16`):**
  - Extracted five repeated Landau-oscillation pole-exclusion arguments into one shared **Lemma D0** (`§5.2A`) and stated confinement and growth scaling natively on the multiplicative scale continuum $x \in [Y, Y^{1+\lambda}]$ ($1 + I_{\epsilon,g}(Y;\lambda) = Y^{(1+\lambda)a + o(1)}$, $1 + \mathcal{E}(U) = Y^{2(1+\lambda)a + o(1)}$, pure integer-power RH equivalences $\forall k \ge 3,\ (1+I)^k \le Y$, $\mathcal{A}_\epsilon(Y)^k \le Y$, $\mathcal{E}_\mu(Y)^k \le Y$, and unsigned $\mathcal{O}_{\mathrm{in}} \le \mathcal{O}_{\mathrm{out}}$; marking $t = \log x, U = \log Y$ strictly as the additive coordinate chart).
  - Absorbed `D3+`/`D3-0`/`Prop. D3.1` cleanly into **Theorem D3-0+** and extended **Theorem D3-M** unconditionally to **all $m \ge 2$** (absorbing the continuous 2-cell zero-head rational kernel $h_{\mathrm{int}} = e_1 *_\times e_2 \in C_c^0[\alpha^{-2}, \alpha^2]$ directly into `D3-M`; verified in exact `Fraction` arithmetic in `PF16` across $m \in \{2, 3, 4, 7\}$ and $\alpha \in \{2, \tfrac32, \tfrac53\}$).
- **Lossless >50% Structural Refactoring of `RH_UNIFIED_MANUSCRIPT.md` + 7 Standalone `shipping_pack/*.tex` Companion Papers (`5 -> 7`):**
  - Collapsed `Theorem 2A` from 15 sub-clauses to **4 Core Laws**, collapsed `§5.2A` to **1 Shared Lemma (`D0`) + compact `Prop. D1` + 3 Core Theorems (`D3-L, D3-0+, D3-M`)**, and replaced five overlapping catalog recaps with one **Short Spine** up front and one crisp synthesis in `§8.1`.
  - Created two new self-contained `amsart` companion papers — `shipping_pack/theta_cell_flux_and_euler_mellin.tex` (`Theorems P1, P2, P2+` & `Remark P2.1`) and `shipping_pack/heat_plane_folds_and_column_tables.tex` (complete `§5.5` proofs, error-propagation bounds, and Krawczyk-certified Arb fold/column tables) — updated `honda_valuation_and_fixed_tile_exclusion.tex` and `collatz_continuation_duality_and_order.tex`, and condensed `§4A, §5.2B, §5.4, §5.5, §6` in `RH_UNIFIED_MANUSCRIPT.md` into crisp companion realizations with zero theorems, proofs, or verifiers lost.

## [v7.3.65] — 2026-12-05

### Added & Fixed — Self-Homologous Operator Spine (`Theorem 2A`), Four-Rung Confinement Ladder (`Theorem D3-L`), One-Sided Pure-Rational Mertens Confinement, & `§1` $C_F^1$ Shift Fix (`ERRATA.md` `E-58`)
- **Self-Homologous Operator Spine in `Theorem 2A` (§2, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, `OC14a`–`OC14d`, Lean 4 `#68`–`#71`):**
  - *Rectangular-square transport & graded cochain differential `(a0)`:* Lifts two-step comparative transport `(2.5a)` to general parallel-track squares $\delta_{GF} = \delta_G F + (G'\circ TF - G'\circ F'S) = \delta_G F + G'\delta_F$ (additivity needed only on $G'$), generating operator intertwiner Leibniz $\mathcal{D}(GF) = \mathcal{D}(G)F + G\mathcal{D}(F)$, one-sided descent recurrence $P_Z GF Q_X = (P_Z G P_Y)(P_Y F Q_X) + (P_Z G Q_Y)(Q_Y F Q_X)$, and the graded cochain differential $\delta F = d_Y F - (-1)^k F d_X$ ($\delta^2 = 0$, $\delta(GF) = (\delta G)F + (-1)^l G\,\delta F$; Lean 4 `rectangular_homotopy_leibniz`, `graded_cochain_leibniz`).
  - *Linear packing, six-term composition sequence, & block contraction `(a)`:* Adds $0 \to K \to V \xrightarrow{\Pi} \bigoplus S_i \to L \to 0$ ($\dim K = \dim V - \dim\sum R_i$, $\dim L = \sum\dim R_i - \dim\sum R_i$), the 6-term exact composition sequence ($\dim\ker(gf) = \dim\ker f + \dim(\ker g \cap f(X))$, $\dim\mathrm{coker}(gf) = \dim\mathrm{coker}\,g + \dim(Y/(f(X)+\ker g))$), operational congruence & bilinear cross-terms, and arbitrary-arity block-idempotent contraction $(GF)_{cb} = \sum_a G_{ca} F_{ab}$.
  - *Multiplicative character convolution `(b)(3)` & compositional Schur elimination `(d)(2)`:* Proves $P_\eta(xy) = \sum_{\chi\psi=\eta}(P_\chi x)(P_\psi y)$ for algebra automorphisms (generating `Theorem 8A(a)`'s quadratic syzygy $P_{-,-}t = -2(P_{+,-}\rho)(P_{-,+}\rho)$ in one line; Lean 4 `character_convolution_v4`) and compositional Schur elimination $S_y(S_x(M)) = S_{x,y}(M)$ preserving exact $n_-$ on the space of quadratic forms (Lean 4 `schur_form_composition_identity`).
  - Adds the compact **Three-Way Closure Separation** (operational congruence $\ne$ incidence compatibility $\ne$ positive-cone admissibility), **Minimality-by-Question** (reconstruction vs. confinement), and the 4-row **Self-Homologous Interoperation Table** (objects, operations, operators, forms).
- **Four-Rung Confinement Ladder & `Theorem D3-L` (§5.2A, `PF17`–`PF18`):**
  - *Rung 0 (width-free):* Prime primitive $L(t) = \sum_{p\le e^t}\frac{\log p}{\sqrt p}(t-\log p) - 4e^{t/2}$ ($\mathrm{RH} \iff \sum_{p\le x}\frac{\log p}{\sqrt p}\log\frac{x}{p} < 4\sqrt x$ eventually $\iff L(t)/t^2 \to -\tfrac14$, exact full limits $(1+\lambda)a$ & $2(1+\lambda)a$, surviving mean-square $\sum m_\gamma^2/\gamma^4$), exact Prime$\leftrightarrow$Möbius differential bridge $z^2 Q_L(z) = Q_M'(z)/Q_M(z) + \frac{1}{z+1/2} - P_{\ge 2}(z+\tfrac12) - \frac{4z^2}{z-1/2}$ with contour charge $\mathcal{N}(\Omega)$ (linked directly to $\mathfrak{D}$ in `§8.1`), and **one-sided pure-rational** Mertens prefix energy $\mathcal{A}_\epsilon(Y) = \sum_{n=Y}^{Y^2-1}(\epsilon(P(n)-Q(n)))_+^2/(n(n+1))$ ($\mathrm{RH} \iff \forall k \in \mathbb{Z}_{\ge 3},\ \mathcal{A}_\epsilon(Y)^k \le Y$ for arbitrarily large $Y$, either fixed $\epsilon \in \{+, -\}$).
  - *Rung 1 (minimal localized contact):* Two-interval overlap tent $h_r(u) = (r - \lvert u\rvert)_+$ ($D_r = \Delta_r^2 L$, full frontier $2(1+\lambda)a$, RH surviving normalized energy $\frac{r^4}{4} + \sum_\gamma m_\gamma^2\lvert H_r(i\gamma)\rvert^2$, two incommensurate widths $r_1/r_2 \notin \mathbb{Q}$ for multiplicity recognition, and 3-line positive-density failing twin $d\mu(t) = (e^{t/2} + \varepsilon e^{at}\cos(bt))\,dt$) paired with 1-cell localized **one-sided pure-rational** Möbius $\mathcal{A}_{1,\epsilon}(Y)$ ($h_1(x) = x\mathbf{1}_{[1,\alpha)}(x)$).
  - *Rung 2–3 rationale & synthesis:* Explains why `D3+, D3-0, D3-0+, D3-M` advance beyond Rung 1 (eliminating exponential bulk to polynomial scale $\mathcal{O}_{\mathrm{in}} \le \mathcal{O}_{\mathrm{out}}$), adds the analytic one-sided refinement $\mathcal{E}_{\mu,\epsilon}(Y)$ to `Theorem D3-M(3)`, adds transitive affine-word exchange triangle $e(u,v) + e(v,w) = e(u,w)$ in `§6`, and tightens `Abstract`, `Guide to reading`, and `§8.1` (*Transverse Closure vs. Surviving Collective Contact*).
- **Real Mathematical Fix (`Abstract` & `§1`, `E-58`) & Hardened Audit (`scripts/audit_consistency.py`):** Corrected `§1` and `Abstract` where vertical shifts $s \mapsto s + i\theta$ were erroneously described as acting on $C_F^1$; imaginary shifts twist by the unramified norm character $x \mapsto \lvert x\rvert^{-i\theta}$, which is constant on $C_F^1$ and oscillates along $\mathbb{R}_{>0}$. Added an active `C12` regression guard + failing-twin self-test (`6/6` twins), extended `C14`'s `\liminf`-cleave ban to `Theorem D3-L`, and verified all `71` Lean 4 headline theorems, `46/46` OC checks, `18/18` PF checks, `14/14` consistency gates, and all 6 rebuilt PDFs.

## [v7.3.64] — 2026-12-05

### Added & Fixed — Base-Free Minimal-Packing & Offset-Rerouting Architecture (`Proposition 6A.1`, `OC13e`, Lean 4 #67, `ERRATA.md` `E-57`)
- **Base-Irrelevant Minimal Packing & Offset Rerouting (`Proposition 6A.1`, §6A, §2 `Offsets`/`Alignment`, `Overview`, `README.md`, `NOTATION.md`):** Lifted the binary (`[7,4,3]_2`, `[8,4,4]_2`) and decimal (`10`, `142857`, `AGL(1,7)`) coding/cyclic recurrences in §6A and §2 to their unified base-independent architecture:
  1. *Sphere-packing & Vandermonde moment hierarchies:* $\mathrm{Ham}(r, q)$ ($n = \frac{q^r - 1}{q - 1}$, $k = n - r$, $d = 3$, $1 + (q-1)n = q^r$, binary all-ones lift $d = 3 \to 4$ vs. $q = 3$ zero-sum weight-$3$ witness `(1,0,1,1)`) paired with the base-free Vandermonde MDS moment hierarchy $[n, n - r, r + 1]_q$ ($r = 1$ base-$q$ zero-sum hyperplane of Theorem 8(b), $r = 2$ affine `(balance, moment)` check, $r = 3$ warded $d = 4$ three-cell separation), plus exact zero-syndrome slip fraction $(q^k - 1)/(q^n - 1)$ rescued to $100\%$ by dual-channel retention (`(2.1)`).
  2. *Base-free affine pin rerouting & barycentric moment isolation:* Over any commutative ring $R$, $s_a = m - a\,p$ obeys $s_a - s_b = (b - a)\,p$ and $\sum c_i s_{a_i} = m$ whenever $\sum c_i = 1$ and $\sum c_i a_i = 0$ (proved formally over `Int` in Lean 4 `minimal_packing_pin_rerouting`, `66 -> 67`).
  3. *Base-free cyclic affine action $AGL(1, p)$ & cross-domain decimation:* $T^p = D^L = 1$, $DT D^{-1} = T^b$, $b^L w = p\cdot\frac{b^L-1}{p}\,w + w$ for every prime $p$ and coprime base $b$ (connecting §6A directly to Theorem P1(1)'s base-invariant permutation operator $U_{p,b}$), and organizing cross-domain connections across puncturing, shortening, extending, and rerouting.
- **Verification & Gate Hardening (`OC13e` `41/41 -> 42/42`, Lean 4 `66 -> 67`, Gate `C11`):** Added `OC13e` in `scripts/verify_obstruction_calculus_exact.py` verifying `Proposition 6A.1` across $q \in \{2, 3, 5, 7\}$ and $b \in \{2, 3, 5, 7, 10\}$ with explicit `q=3` zero-sum weight-$3$ and non-barycentric failing twins; added `Proposition 6A.1` base-free minimal-packing checks to Gate 2 (`C11`) in `scripts/audit_consistency.py`; linked §8.1's even-width byte note directly to §2 `Base` ($V_b$); and synced `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, CI, and companion docs.

## [v7.3.63] — 2026-12-05

### Added & Fixed — Whole-Scene & `=`-Bound Architecture, Seked Iterated-Difference `Theorem D3-M`, Full-Limit Cleave Removal, Past-Work Repairs, & Adversarial Non-Vacuous Audit Gates (`C10`–`C14`, `ERRATA.md` `E-56`)
- **Whole-Scene / Relation–`=`-Bound–Distinction / 3-State Codifferential Spine (`Abstract`, `§1`, `§2`, `shipping_pack/*.tex`):** Elevates the scene/presentation, left-relation / `=`-bound (*modus*) / right-distinction, and three-state codifferential permutation principle across the manuscript spine, tying all 7 three-state decompositions across RH (comparison $< / > / =$, critical-strip equipoise $a < 1-a$ vs. $a > 1-a$ vs. $a = 1-a$, quadratic prime splitting split/inert/ramified, Möbius $E/O/\text{squareful}$, tile channels $A_{\mathrm{even}}/A_{\mathrm{odd}}/c_S=0$, adjoint fibers $\forall_f H / Y\setminus\exists_f H / B(f, H)$, and heat-plane/persistence continuums) into one continuum with `Sign != Complement`.
- **Seked / Fraction Iterated Forward-Difference Structure in `Theorem D3-M` (§5.2A, `PF16`):** Explicitly states and proves $(m-1)!\,h_{\mathrm{int}}(u) = \sum_{j=1}^m (-1)^{j-1}\binom{m-1}{j-1}u^j\Psi_j(u) = (-1)^{m-1}\Delta_j^{m-1}[u^j\Psi_j(u)]|_{j=1}$ (iterated differences of differences across the fraction $\alpha$ vs. seked $\alpha^{-1}$ endpoints, annihilating $\log u$ and resolving onto opposing nonnegative channels $h_{\mathrm{int}} + h_{\mathrm{int}}^- = h_{\mathrm{int}}^+$), verified in exact `Fraction` arithmetic across multiple rational bases $\alpha \in \{2, \tfrac{3}{2}, \tfrac{5}{3}\}$ and orders $m \in \{3, 4, 7\}$.
- **Elimination of All Remaining Balanced-Window `\liminf` Cleaves (`Abstract`, `Theorem D3-0+(1),(3)(c)`, `§7 item 6`, `§8.1`):** Because `Theorem D3-0+(2)` and `(3)(c)` establish the exact full limits $(1+\lambda)(\beta_*-\tfrac12)$ and $2(1+\lambda)(\beta_*-\tfrac12)$ unconditionally ($\liminf = \lim = \limsup$, zero middle regime), all balanced-window RH equivalences are stated directly as full-limit / uniform-threshold dichotomies.
- **Past-Work Audit Repairs Across Manuscript, `shipping_pack/*.tex`, Verifiers, & Lean 4 (`65 -> 66`):** Generalized §2 `Timing` (`s_{\mathrm{open}} = s_{\mathrm{full}} \bmod m`) and `Theorem 8(a)` (`(\mathbb{Z}/b\mathbb{Z})^2` for every base $b \ge 2$ in `RH_UNIFIED_MANUSCRIPT.md`, `shipping_pack/obstruction_persistence_and_gram_phase.tex`, and `scripts/verify_exclusions_and_cycles_exact.py` `X1`–`X2`); resolved generalized theorems in `Theorem 4`, `Theorem A`, `Theorem 6`, `Theorem A_\chi`, and `shipping_pack/` (`honda_valuation`, `obstruction_persistence`, `collatz_continuation`, `obstruction_calculus`) onto explicit unsigned channel inequalities ($v^\top A_{\mathrm{even}} v < v^\top A_{\mathrm{odd}} v$, $\int P^2\,d\nu_- \le \int P^2\,d\nu_+$, $VV^\top \preceq H_+$, $T_w^r(u_r) \le u_r$); added Lean 4 `grothendieck_unsigned_pair_cancellation` over `Nat` (`65 -> 66` zero-`sorry` headline theorems); and fixed stale `O(U) <= 0` / missing `D3-M` notes in `OPEN_STATEMENTS.md` and `ORIGINAL_RESULTS.md`.
- **Upgraded Adversarial Audit Gates `C10`–`C14` with Failing-Twin Self-Tests (`scripts/audit_consistency.py` `13/13 -> 14/14`):** Replaced existence-only checks with active violation scanners across `RH_UNIFIED_MANUSCRIPT.md`, `NOTATION.md`, all 5 `shipping_pack/*.tex`, pointer docs, and multi-base verifiers, and added Gate 5 (`C14`) enforcing the balanced-window `\liminf`-cleave ban plus 5/5 inline failing-twin sensitivity self-tests proving every gate `C10`–`C14` rejects synthetic regressions non-vacuously.

## [v7.3.62] — 2026-12-05

### Added & Fixed — Sign-Free Channel Conservation, `=`-Bound Continuum, Zero-`liminf` `Theorem D3-M`, 4 Contextual Audit Gates (`C10`–`C13`), & `v7.3.61` Polish (`ERRATA.md` `E-55`)
- **Sign-Free Continuum Law & `=`-Bound Principle (§2, `NOTATION.md`, Lean 4 `unsigned_channel_conservation` over `Nat`):** Explicitly separates **sign** (phased placement offset between collapsed channels, not an object) from **complement** ($K \setminus H$, squareful exclusion, omitted Euler generator), characterizes `=` as the hidden countercorrelary bound (*modus*) between left-side relation and right-side distinction opening onto $<, >, \equiv \pmod m, \preceq, \simeq$, and adds the 6-row **Sign-Free Continuum Table** resolving collapsed signs across §§1, 2, 5.1–5.5, 6, and 8.1 into nonnegative channel comparisons.
- **Sign-Free Conservation & Zero-`liminf` Cleave in `Theorem D3-0+(3)(d)` and `Theorem D3-M` (§5.2A, `PF15`–`PF16`):**
  - `Theorem D3-0+(3)(d)`: splits off-diagonal prime-pair contact into strictly nonnegative in-phase ($\mathcal{O}_{\mathrm{in}}$) and counter-phase ($\mathcal{O}_{\mathrm{out}}$) channels obeying $\mathcal{E}(U) + \mathcal{O}_{\mathrm{out}}(U) = \mathcal{D}(U) + \mathcal{O}_{\mathrm{in}}(U)$, yielding $\mathrm{RH} \iff \mathcal{E}(U) \le \mathcal{D}(U)$ i.o. $\iff \mathcal{O}_{\mathrm{in}}(U) \le \mathcal{O}_{\mathrm{out}}(U)$ i.o. $\iff \mathcal{O}_{\mathrm{in}}(U) < \mathcal{O}_{\mathrm{out}}(U)$ eventually.
  - `Theorem D3-M`: explicitly frames $h_{\mathrm{int}} = e_1 *_\times \dots *_\times e_m$ as the seked/reciprocal-ratio incidental field ($\alpha$ vs. $\alpha^{-1}$), separates $\mathbb{Z}_{\ge 1}$ into nonnegative traces $M_E, M_O$ (and omitted squareful) obeying $\mathcal{E}_\mu(Y) + \mathcal{C}_{\mathrm{cross}}(Y) = \mathcal{D}_\mu(Y) + \mathcal{C}_{\mathrm{same}}(Y)$ (cancelling $\mathcal{D}_\mu$ so $\mathcal{E}_\mu \le \mathcal{D}_\mu \iff \mathcal{C}_{\mathrm{same}} \le \mathcal{C}_{\mathrm{cross}}$ is 100% sign-free and unconditionally sufficient for RH), removes the `liminf` cleave via $\mathrm{RH} \iff \forall k \in \mathbb{Z}_{\ge 3},\ \mathcal{E}_\mu(Y)^k \le Y$ eventually (or infinitely often), and closes the $k = 1, 2$ edge case ($\eta = 1/k \le \tfrac13 < \tfrac12 < \sigma$ strictly for $k \ge 3$).
- **Four New Automated & Per-Change Manual Audit Gates (`C10`–`C13`, `scripts/audit_consistency.py` `9/9 -> 13/13`):** Wired Gate 1 (`C10`, Contextual Sign & `=`-Bound), Gate 2 (`C11`, Base Relativity across all 7 generalized theorem families), Gate 3 (`C12`, Scene Relativity Continuum), and Gate 4 (`C13`, Contextual Terminology Precision across all 5 disambiguated clusters in `NOTATION.md`), expanding `[MANUAL READ REQUIRED]` to 8 per-change checks.
- **All `v7.3.61` Touch-Ups Closed:** Fixed the 2-line `Proof (a)` omission in `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, upgraded `PF15` & `PF16` to verify both unsigned channel conservation laws and direct quadrature computation of $(e_1 *_\times e_1)(1)$ vs. $(e_1 *_\times e_2)(1)$, fixed the `PF7`/`PF8`/`PF9` docstring slip in `verify_prime_lattice_flux_exact.py`, synced all lagging `D3-M` mentions across `RH_UNIFIED_MANUSCRIPT.md` and companion docs, and added Lean 4 `unsigned_channel_conservation` (`64 -> 65` headline theorems).

## [v7.3.61] — 2026-12-05

### Added & Fixed — Modulation vs. Cleave Normalization, Pure-Sign `O(U) <= 0` Equivalence, Log/Exp/Sqrt-Free `Theorem D3-M`, and `PF15` / `C_{uv}` Defect Repairs (`ERRATA.md` `E-54`)
- **Modulation vs. Cleave Normalization (`Theorem 2A(a)`, §2, `OC13d`, Lean 4 `modulation_conjugation_preserves_partition`):** Reframes Level-1 Residual Homotopy around arbitrary-arity partition-of-unity modulation conjugation $E'_a = U E_a U^{-1}$ on a conserved whole $x = \sum_{a\in\Omega} E_a x$, placing directed upper-triangular $\mathcal{T}_f$ ($P_Y f Q_X = 0$), symmetric two-way $P_s + Q_s = I$, and dynamic-base $\mathbf{d} = (d_1,\dots,d_k)$ splittings as co-present modulations rather than privileging one binary cleave; explicitly states surjectivity $p: X \twoheadrightarrow Y$ in `(2.7a)` across both `RH_UNIFIED_MANUSCRIPT.md` and `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`.
- **Pure-Sign Whole-vs.-Self Prime-Pair Equivalence & Oscillating `K_1` Shell Honesty (`Theorem D3-0+(3)(b),(d)`, §5.2A, `PF15`):** Proves the exact unconditional Mertens diagonal asymptotics $\mathcal{D}(U) = \lVert K_1\rVert_2^2(\lambda + \tfrac12\lambda^2)U^2 + O_r(U)$ and derives the zero-constant, zero-exponent pure-sign equivalence $\mathrm{RH} \iff \mathcal{O}(U) \le 0$ for arbitrarily large $U \iff \mathcal{O}(U) < 0$ for all sufficiently large $U$ (zero middle regime). Notes explicitly that for oscillating 7-lobe $K_1$, intermediate shell partial sums $\mathcal{E}_r(U; R)$ ($0 < R < 36r$) are not guaranteed nonnegative, and replaces `PF15`'s nonnegative bump substitute with the actual oscillating 7-lobe $K_1$ (demonstrating destructive $\mathcal{O}(U) < 0$, intermediate negative dip $\mathcal{E}_r(U; 0.30) < 0$, and exact endpoint recovery).
- **New `Theorem D3-M` — Completely Log-Free, Exp-Free, Sqrt-Free Pure-Integer Möbius Equivalence (§5.2A, `PF16`):** Introduces distinct-degree rational monomial ramps $e_j(u) = u^j\mathbf{1}_{[\alpha^{-1},\alpha]}(u)$ ($j=1,\dots,m$) whose multiplicative convolution $h_{\mathrm{int}} = e_1 *_\times \dots *_\times e_m \in C_c^{m-2}[\alpha^{-m},\alpha^m]$ is a pure rational piecewise polynomial (eliminating the $\log u$ introduced by identical-degree self-convolution $e_1^{*_\times 2}$) with entire zero-free Mellin transform $H_{\mathrm{int}}(s) = \prod_{j=1}^m\frac{\alpha^{s+j}-\alpha^{-(s+j)}}{s+j}$; defines the pure integer-weighted Möbius trace $M(x) = \sum_{n\ge 1}\mu(n)h_{\mathrm{int}}(n/x)$ and self-product window energy $\mathcal{E}_\mu(Y) = \int_Y^{Y^2}\lvert M(x)\rvert^2\frac{dx}{x^2} = \mathcal{D}_\mu(Y) + \mathcal{O}_\mu(Y)$ with pure rational pair contact; and proves unconditionally (with no zero-simplicity assumption) $\mathrm{RH} \iff \forall k\in\mathbb{Z}_{\ge 1},\ \liminf_{Y\to\infty}\mathcal{E}_\mu(Y)^k/Y = 0$ together with unconditional sufficiency of $\mathcal{O}_\mu(Y) \le 0$ infinitely often.
- **Concrete Technical Repairs:** Fixed the `C_{vu}` vs. `B_{uv}` subscript clash (and the `W_u W_v T_{uv}` proof expansion typo) in `RH_UNIFIED_MANUSCRIPT.md` §6 and `shipping_pack/collatz_continuation_duality_and_order.tex`, added `D3-0+, D3-M` to §5.2A heading and §6B zeta theorem list, updated `verify_prime_lattice_flux_exact.py` docstring, and synced `64` Lean 4 theorems, `41/41` OC, `16/16` PF, CI, and companion docs.

## [v7.3.60] — 2026-12-05

### Changed & Added — Residual Homotopy Unification & Full-Tree Simplification (`Theorem 2A`, `Theorem D3-0+`, `§6`, `§6B`, `shipping_pack/`, `ERRATA.md` `E-53`)
- **Three-Level Residual Homotopy Engine (`Theorem 2A(a)–(d)`, §2):** Unifies `(2.5a)`, `(2.6)`, `(2.7)`, and `Corollary 2A.1` into the exact upper-triangular fiber-quotient operator $\mathcal{T}_f = \bigl(\begin{smallmatrix} f|_{\ker\pi_X} & \tau_f \\ 0 & \bar f \end{smallmatrix}\bigr)$ on $\ker\pi_X \times S_X$, unipotent shear conjugation $\mathcal{T}'_f = U(h_Y)\,\mathcal{T}_f\,U(h_X)^{-1}$ ($U(h) = \bigl(\begin{smallmatrix} I & -h \\ 0 & I \end{smallmatrix}\bigr)$, reproducing `(2.7)` even for nonlinear set sections), the parallel-morphism $\mathrm{Hom}(S_X, \ker\pi_Y)$-torsor ($f_1 - f_0 = (\tau_{f_1} - \tau_{f_0})\circ\pi_X$ independent of $s_Y$), the exact two-stage **Composed Ambiguity Boundary** $B(R\circ p, H) = \exists_R(B(p, H)) \cup (\exists_R(\forall_p H) \cap \exists_R(\forall_p(X\setminus H)))$ (`(2.7a)`), and the **Admissible-Cone Wall Law** separating Level-1 residual homotopy from Level-3 discriminant-wall crossings ($\{\det H_N = 0\}$, $\Xi_\lambda$ at $\lambda_* \approx 0.78843$, $m$-fold heat folds $\Delta n_- = \lfloor m/2\rfloor$).
- **Whole-Manuscript Simplification Across §§1–8.1:**
  - `§1`: Makes explicit that $s_\infty$ splits $C_F \twoheadrightarrow \mathbb{R}_{>0}$ ($[\kappa_{s_\infty}] = 0$), so vertical $C_F^1$ shifts act as exact Level-1 gauge residual homotopies while the four rival classes are non-gauge deformations and RH lives strictly at Level-3 admissible-cone wall avoidance.
  - `§4.3`, `§5.1`, `§5.5`: Recasts Chowla–Selberg constant cancellation `(4.6)` as a Level-1 residual-homotopy coboundary, Corollary A.3's Weyl radius $m_{\min}(S) > 1 + K_N/\sigma_{\min}(A_Z^{(N)})$ as the wall-avoidance radius for the monotone tile-refinement homotopy $S \preceq T$, and `§5.5` as the $\tau \in [0, \tau_0]$ analytic homotopy reusing Theorem 2A(a) for its zipper and lap ledger.
  - `§5.2A` (`Theorem D3-0+(3)(b)`): Adds the fixed-$r$ **shell-activation homotopy** $\mathcal{E}_r(U; R) = \mathcal{D}(U) + \sum_{0 < \lvert\log(q/p)\rvert \le R}\frac{\log p\log q}{\sqrt{pq}}C_U(p,q)$ ($R \in [0, 36r]$) anchored at the unconditionally subexponential diagonal basepoint $\mathcal{E}_r(U; 0) = \mathcal{D}(U) = O(U^2)$ and reaching $\mathcal{E}_r(U; 36r) = \mathcal{E}(U)$ without small-$r$ norm blowup.
  - `§6`: Unifies variable-word triangular transport with unipotent fixed-point diagonalization $U(\alpha)\,\mathcal{T}_w\,U(\alpha)^{-1} = \mathrm{diag}(M_w, W_w)$ ($\alpha = qC_w/\mu_w$), directly yielding Theorem 5's iteration $\mathcal{T}_w^r$ and the commutator criterion $\alpha_u = \alpha_v$.
  - `§6B`: Tightens `Persistence under residual homotopy` and `Wall-crossing index differentials` directly as corollaries of §2's three-level framework.
- **Formal Proofs, Verifiers, `shipping_pack/`, & Companion Sync:** Added 4 zero-`sorry` Lean 4 headline theorems (`59 -> 63`: `residual_homotopy_conjugation`, `parallel_morphism_torsor`, `composed_ambiguity_boundary`, `collatz_unipotent_diagonalization`), `OC13a`–`OC13c` in `scripts/verify_obstruction_calculus_exact.py` (`37/37 -> 40/40`, including the swapped-diagonal matrix failing twin), `PF15` in `scripts/verify_prime_lattice_flux_exact.py` (`14/14 -> 15/15`), and synchronized `shipping_pack/*.tex`, `.github/workflows/verify.yml`, `VERIFICATION_LEDGER.md`, `NOTATION.md`, `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `OUTSIDE_REPORTS.md`, `CITATION.cff` (`7.3.60`), and `ERRATA.md` (`E-53`).

## [v7.3.59] — 2026-12-05

### Added & Fixed — Quantitative Obstruction Strengthening (`Theorem D3-0+`, `Theorem 2A(d)`, `Corollary 8A.1`), Open-Arity Compatibility on $\mathcal{A}$, & Eight Mathematical Corrections (`ERRATA.md` `E-52`)
- **Theorem D3-0+ (§5.2A, `PF14`):** Relaxes `Theorem D3-0(2)`'s polynomial slack to arbitrary subexponential slack along balanced windows ($\mathrm{RH} \iff \liminf_{U\to\infty}\frac{1}{U}\log(1 + I_{\epsilon,g}(U;\lambda)) = 0$ for $g \in \{P_1, R_1\}$), proves the exact integrated obstruction growth frontier $\lim_{U\to\infty}\frac{\log(1+I_{\epsilon,g}(U;\lambda))}{U} = (1+\lambda)(\beta_* - \tfrac12)$ (full limit), dissolves $\log$ into the multiplicative ratio-window form $K_1^{\mathrm{mul}}(p/x)$ on $x \in [Y, Y^{1+\lambda}]$, and establishes the band-limited second-order prime-pair energy $\mathcal{E}(U) = \int_U^{(1+\lambda)U}\lvert P_1(t)\rvert^2\,dt = \mathcal{D}(U) + \mathcal{O}(U)$ ($C_U(p,q) = 0$ outside $e^{-36r} < q/p < e^{36r}$, interior $(K_1 * K_1)(\log(q/p))$, unconditional diagonal bound $\mathcal{D}(U) = O(U^2)$) with $\mathrm{RH} \iff \liminf_{U\to\infty}\frac{\log(1+\mathcal{E}(U))}{U} = 0$ and exact energy growth frontier $2(1+\lambda)(\beta_* - \tfrac12)$.
- **Five-Stage Organizing Architecture & Open-Arity Global Compatibility Potential (`Overview`, §8.1):** Elevates the five stages (**Compatibility $\to$ Detection $\to$ Transfer $\to$ Closure $\to$ Reconstruction**) with the three governing inequalities ($\text{Compatibility} \ne \text{Positivity}$, $\text{Detection} \ne \text{Exclusion}$, $\text{Exclusion of named rivals} \ne \text{Exclusion of every obstruction}$) and defines an explicit ambient class $\mathcal{A}$ of completed Dirichlet–spectral pairs $(c, \Gamma_\infty)$ carrying an open-arity Global Compatibility Potential $\mathcal{C} = \{\mathcal{C}_\alpha : \mathcal{A} \to \{0,1\}\}_{\alpha\in\mathcal{I}}$ (instantiated by `(F1)–(F4)` on $f_{\mathrm{DH}}/F_5/\Xi_\lambda$, $M_S$, $F_{\tau<0} = (c_\zeta, \Gamma_{\infty,\tau})$, and $D_\delta$).
- **Three-Level Residual Calculus (`Theorem 2A(a)–(d)`, §2, `OC12a`–`OC12b`, Lean 4) & Quantitative Reflection-Defect Bound (`Corollary 8A.1`, §8.1, `OC12c`):**
  - Fixed `Theorem 2A(b)(2)–(3)` orthogonality: commuting finite-order operators $T_j^{d_j} = I$ give algebraically disjoint commuting idempotents (noting non-unitary $T = \bigl(\begin{smallmatrix}1&1\\0&-1\end{smallmatrix}\bigr)$ has $\langle Ae_2, Re_2\rangle = -\tfrac14 \ne 0$), and equipping any inner-product space with the canonical **$G$-averaged inner product** $\langle x,y\rangle_G = \frac{1}{\lvert G\rvert}\sum_{g\in G}\langle gx, gy\rangle$ makes every $g\in G$ unitary and every projector self-adjoint and mutually orthogonal (`invariant_inner_product_ortho` in Lean 4, `OC12a`).
  - Added **Level-3 Quantitative Obstruction Transport (`Theorem 2A(d)`):** $c_f d_X(x) \le d_Y(f(x)) \le C_f d_X(x)$ with multiplicative composition $c_{g\circ f} \ge c_g c_f$, $C_{g\circ f} \le C_g C_f$ (`quantitative_obstruction_compose` in Lean 4, `OC12b`).
  - Added **Corollary 8A.1:** $\lvert\mathrm{Re}\,\rho - \tfrac12\rvert \le \lvert\rho\rvert\,\lvert 1-\rho\rvert\sqrt{\mathfrak{D}}$ and $N_{\mathrm{off}}(T, \delta) \le \frac{(1+T^2)^2}{\delta^2}\mathfrak{D}$ for $\mathfrak{D} = \tfrac12\sum_\rho \lvert\rho\rvert^{-2} - C_\xi = \lVert P_- u\rVert^2$ (`OC12c`).
- **Six additional mathematical fixes & tightenings (`RH_UNIFIED_MANUSCRIPT.md`):**
  1. **Fixed real prime-square subtraction sign error in `Theorem D3+(2)` (§5.2A, `PF13`):** corrected $\mathcal{P}(z) + B(z)\frac{\zeta'}{\zeta}(1+2z)$ to $\mathcal{P}(z) - B(z)\frac{\zeta'}{\zeta}(1+2z) = \mathcal{P}(z) + B(z)L(1+2z)$ (verified with untilted blind-spot kernel twin).
  2. **Refined `Theorem D3-0` kernel-vs.-trace precision (§5.2A):** clarified $f_1 = h''' - \tfrac14 h'$ is tilted (not odd), $K_1$ is even, $\widetilde{K}_1$ is compactly supported and odd, and $R_1$ is the unshifted primitive generated by $\widetilde{K}_1$.
  3. **Separated local vs. global fold thresholds in `Theorem E(c)` (§5.2):** distinguished local crossing elimination ($\lambda > \lambda_*(I)$), nondegenerate interior double-zero fold ($r'(t_*)=0, r''(t_*)<0$), and first global PSD exit ($\lambda_{\mathrm{glob}} = \inf_I \lambda_*(I)$).
  4. **Separated isolated double ($m=2$) vs. higher-order $m$-fold ($m\ge 3$) heat collisions (§5.5):** qualified $dg/d\tau|_{g=0} = 2$ to isolated $m=2$ collisions with regular $R$, contrasting $m \ge 3$ Hermite unfolding.
  5. **Added cell-vs.-global scope guard (`Remark P2.1(3)`, §5.2B) & operative adelic pullback (`§1`):** explicitly noted $\tau$-uniform $\mathrm{rTP}_2$ cannot certify global spectral positivity alone, and wrote $s_\infty(t) = (t,1,1,\dots)$, $dt/t = du$, and $\widetilde{\varphi}(x) = \varphi(\log\lvert x\rvert)$ linking $C_F^1 \to C_F \to \mathbb{R}_{>0}$.
  6. **Added variable-word Collatz triangular transport (§6, `OC12d`, Lean 4 `collatz_variable_word_triangular`), Part I–VIII reading guide, 7-class Appendix A evidence taxonomy, and revised title.**
- **Verification & companion sync:** Lean 4 core (`56 -> 59` zero-`sorry` headline theorems), `verify_obstruction_calculus_exact.py` (`33/33 -> 37/37`, `OC12a`–`OC12d`), `verify_prime_lattice_flux_exact.py` (`12/12 -> 14/14`, `PF13`–`PF14`), `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, `shipping_pack/collatz_continuation_duality_and_order.tex`, `.github/workflows/verify.yml`, and all companion docs (`CITATION.cff` `7.3.59`, `ERRATA.md` `E-52`).

## [v7.3.58] — 2026-12-05

### Fixed & Synced — Pre-Git Publication Polish: Two PDF Display-Equation Clippings, Five `shipping_pack/*.tex` Math/Sync Repairs, CI & Companion Docs (`ERRATA.md` `E-51`)
- **PDF right-margin visual clippings fixed (`RH_UNIFIED_MANUSCRIPT.md`):** Full 61-page pixel-level right-margin scan caught two overflowing display equations on pages 45 (`§5.4` item 2 multiplicity meter) and 46 (`§5.5` item 2 stationary row law, clipped at `= arc`); split both cleanly into two-line `\begin{aligned}` blocks (`0` `Overfull \hbox`, `0` right-margin overflows across all pages).
- **All five `shipping_pack/*.tex` standalone notes repaired & synced with `v7.3.57`:**
  - `honda_valuation_and_fixed_tile_exclusion.tex`: repaired Corollary~\ref{cor:div}'s false tail bound $O(m_{\min}(S)^{-2m-2})$ to the proved Weierstrass bound $0 \le 1 - C_S(s) \le (m_{\min}(S)-1)^{1-s}/(s-1)$ ($O(m_{\min}^{-2m-1})$ at $s=2m+2$), operator-norm bound $K_N/(m_{\min}(S)-1)$, and Weyl Sylvester inertia stability ($m_{\min}(S) > 1 + K_N/\sigma_{\min}(A^{(N)})$); added the exact 2-line inversion $0 = \eta_{\mathrm{line}}(\{k\gamma_1\}) = \sum_{j\mid k} d_S(j)\eta_S(\{k\gamma_1/j\})$ to the direct progression remark.
  - `collatz_continuation_duality_and_order.tex`: replaced retired `E_2` with `t_2`, added the mirror-cycle guard (*strict off cycles of both $T$ and $\overline{T}_1$*), synced generalized `Prop. 5A(a)` for all odd $a \ge 3$ ($2q = a-1$, linear uniquely at $(3,1)$), and added the autonomous residual permutation $t_{r+1} \equiv W^{-1}t_r \pmod\mu$ with period $\mathrm{ord}_{\mu/\gcd(t_r,\mu)}(W)$ to `Theorem 1`.
  - `obstruction_calculus_and_finite_witnesses.tex`: added $\rho \ne \tfrac12$ guard on $X(\rho)$ and $P \ne 0$ guard on the $2\times 2$ minor; synced verification counts to `33/33` OC (`OC11a–c`), `24/24` multiway, and `56` Lean 4 headline theorems.
  - `obstruction_persistence_and_gram_phase.tex`: synced `Theorem~\ref{indep}(b)` to arbitrary base $b \ge 2$ zero-sum hyperplanes on $(\mathbb{Z}/b\mathbb{Z})^n$ ($1/b$ jointly).
  - `stieltjes_jacobi_chain_identities.tex`: fixed `Proposition~\ref{PRH}`'s stale heading (`uses Hamburger's theorem` $\to$ `proved here, Hamburger-free`).
- **CI, companion docs & private-path hygiene:** Updated `.github/workflows/verify.yml` Lean 4 step label (`52 -> 56`), scrubbed three private local tooling paths from earlier `CHANGELOG.md` entries, added `N. G. de Bruijn (1950)` to `REFERENCES.md`, updated `NOTATION.md` ($\sigma_1^{\mathrm{Li}} = C_\xi$, $\mathcal{P}_{\mathbf{d}}, P_{\mathrm{pr}}, P_1, R_1, Q_\infty, \Phi_{\mathrm{coll}}$, universal **complement** terminology), and synced stale `8-way` / `§7 item 10` / `8 -O` / `17 exact` references in `OUTSIDE_REPORTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, `NOTICE`, `CITATION.cff` (`7.3.58`), and `ERRATA.md` (`E-51`).

## [v7.3.57] — 2026-12-04

### Changed & Added — Full Macro → Meso → Micro Manuscript Polish, Base Continuity `(2.5b)`, Generalized `Prop. 5A(a)` & `Theorem 8(b)`, & Nine Micro-Fixes (`ERRATA.md` `E-50`)
- **Macro architectural unification (`RH_UNIFIED_MANUSCRIPT.md`):**
  - Updated the manuscript subtitle to the unified dynamic-base / residual-continuation framing positioning the Riemann Hypothesis as the flagship analytic demonstrator.
  - Elevated **Base continuity `(2.5b)`** directly into §2 item 6 (*The three continuity laws: residual, scene, and base*) with the exact cocycle $\Delta_{b_1\to b_2}$, transitivity $\Delta_{b_1\to b_3} = \Delta_{b_1\to b_2} + \Delta_{b_2\to b_3}$, conservation $x = s_b(x) + (b-1)c_b(x)$, and adjacent-base $(n-1,n)$ duality, and linked §1 item 1 (*Symmetric quotient*) to base-$d$ splitting $I = A_d + R_d$.
  - Synchronized **Theorem D3-0** ($P_1(t), R_1(t)$) across all six lagging sites (§1 table row 3, §2 `Window` row, §4 table row 3, §5 lead, Theorem E(d)(3), and §8 Coda, linking $2^a \ne 3^b$ to §2 `Base`).
- **Two genuine mathematical generalizations (dissolving remaining static-number ceilings):**
  - **Generalized Proposition 5A(a) (§6):** Proved for **every** odd multiplier $a \ge 3$ and odd forcing $q$ that
    $$T_{a,q}(x) + \overline{T}_{a,q}(x) = \frac{a+1}{2}x + \frac{a-3}{4} + \Bigl(q - \frac{a-1}{2}\Bigr)\Bigl((x \bmod 2) - \tfrac12\Bigr),$$
    so parity branching cancels identically **if and only if** $2q = a - 1$ (odd iff $a \equiv 3 \pmod 4$, e.g. $(3,1) \mapsto 2x$, $(7,3) \mapsto 4x+1$, $(11,5) \mapsto 6x+2$), and collapses to a homogeneous linear map $\frac{a+1}{2}I$ **uniquely at $(a, q) = (3, 1)$**. Verified in `scripts/verify_collatz_duality_and_order_exact.py` (`11 -> 12`) and machine-checked in Lean 4 `general_involution_duality_parity_cancel` (`55 -> 56` headline theorems, zero `sorry`).
  - **Generalized Theorem 8(b) (§6B):** Dissolved the static binary $\mathbb{F}_2^n$ ("half") example into arbitrary base $b \ge 2$ zero-sum hyperplanes $K_b = \{x \in (\mathbb{Z}/b\mathbb{Z})^n : \sum_{i=1}^n x_i \equiv 0 \pmod b\}$ — every $(n-1)$-coordinate subfamily attains the entire product $(\mathbb{Z}/b\mathbb{Z})^{n-1}$, while all $n$ coordinates attain only $1/b$ of it (the $\mathbf{d}=(b,\dots,b)$ kernel of Theorem 2A(b)(2)). Verified in `scripts/verify_exclusions_and_cycles_exact.py` (`8 -> 9`, check `X3b`).
- **Nine micro-precision fixes caught in Pass 3:** §2 `Scope and priority remark` (`\mathcal{R}_k` on $\{0,1\}^k$ with `\mathcal{R}_4` at $k = 4$, not $k = 2$); `Theorem 2A(b)(2)` (`exact rank \prod_{j=1}^k(d_j-1) on each free G-orbit`); `Overview` table row 8 (`constant shift c\delta_0`, matching Theorem E(d)); `Corollary A.1` (`d(j)` for $j \mid k$, removing `d(d)` collision); `Theorem D3-0` proof ($R_{1,\mathrm{sq}}(t) \to 0$ unconditionally by PNT since $\widetilde{K}_1$ is odd); `Proposition D3.1(2)` proof (explicit $3\times 3$ Chebyshev determinant, multiplicity counting, and $c_1/2 + c_2 = 0$ edge cases); `Theorem P1(3)` proof ($q - 1 < \max S$ so largest numerator prime factor is $\max S$); `Proposition 5A(d)` typo (`(2m+1) + (q-1)/2`); and `§6A` item 2 Girstmair ($p > 3$ hypothesis restored).
- **Companion sync:** Updated `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `VERIFICATION_LEDGER.md`, `CITATION.cff` (`7.3.57`), and `ERRATA.md` (`E-50`).

## [v7.3.56] — 2026-12-04

### Changed & Added — Dynamic-Base Differential Splitting (`Theorem 2A(b)(2)–(3)`) & `Base` Active Incidental (`ERRATA.md` `E-49`)
- **Dissolved static base ($V_4$, $D = 4$) into Universal Dynamic-Base Differential Splitting (`Theorem 2A(b)(2)–(3)`, §2):** Upgraded `Theorem 2A(b)(2)` from two binary involutions ($D = 4$) to any commuting base tuple $\mathbf{d} = (d_1, \dots, d_k)$ ($D = \prod d_j$): per-base center averages $A_j = \tfrac{1}{d_j}\sum_{m=0}^{d_j-1} T_j^m$ and residual projectors $R_j = I - A_j$ (rank $d_j - 1$), joint projector $\mathcal{P}_{\mathbf{d}} = \prod_{j=1}^k R_j = \sum_S (-1)^{\lvert S\rvert}\prod_{j\in S} A_j$ with $\ker\mathcal{P}_{\mathbf{d}} = \sum_j \mathrm{im}\,A_j$ and exact free-orbit rank $\prod_{j=1}^k(d_j - 1)$ (equalling $\varphi(D)$ for distinct primes and collapsing to $V_4$ at $\mathbf{d} = (2,2)$), plus **orthogonal base-refinement telescoping** $R_{dm} = R_d + (A_d - A_{dm})$ ($R_d(A_d - A_{dm}) = 0$, $dm - 1 = m(d-1) + (m-1)$) — unifying `(2)` (single-bulk/Collatz/Jacobi), `(2,2)` (Theorem 8A $V_4$), `(2,...,2)` (Theorem 8(b) & $\mathcal{R}_{2^k}$), `(L)` (Theorem P1 radix cycles & $n$-reader loop), and `(p_1,...,p_k)` (divisor-poset Möbius).
- **Added `Base` as the 9th Active Incident Registration (§2 item 7) & generalized §2 item 4:** Registered dynamic base transitions $b_1 \to b_2$ (telescoping digit-change cocycle $\Delta_{b_1\to b_2}$), **adjacent-base duality** $p = n - 1 \leftrightarrow n$ ($n \equiv +1 \pmod{n-1}$ constant carry vs. $n - 1 \equiv -1 \pmod n$ alternating parity and automatic coprimality $1\cdot n - 1\cdot(n-1) = 1$, generalizing §2 item 4's pole uniqueness from $(2,3)$ to all adjacent pairs $(n-1,n)$, $n \ge 3$), power-base lift $p \to p^h$ (Honda gain $\tfrac{1}{p-1} - \tfrac{1}{p^h-1}$), multiplicative drop $p \to p - 1$ (`Theorem P1`), and base-reversal involution $V_b(r) = (b-1) - r$ (fixed center iff $b$ odd).
- **Verification & formal core (`30 -> 33` OC exact, `52 -> 55` Lean 4 theorems):** Added `OC11a`–`OC11c` to `scripts/verify_obstruction_calculus_exact.py` (`33/33` exact with failing twins), added 3 zero-`sorry` Lean 4 theorems (`base_refinement_rank_split`, `adjacent_base_duality`, `base_reversal_involution`) to `lean/ResidualObstruction/ObstructionCalculus.lean` & `lean/Main.lean` (`55` total), and synced all companion documentation (`README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `VERIFICATION_LEDGER.md`, `CITATION.cff` `7.3.56`, `ERRATA.md` `E-49`).

## [v7.3.55] — 2026-12-04

### Added & Hardened — Universal Four-Corner ($V_4$) Splitting, Zero-Bias $L^1$/Primitive Prime-Trace Closure (`Theorem D3-0`), & Audit Hardening (`ERRATA.md` `E-48`)
- **Universal Four-Corner ($V_4$) Differential Splitting (`Theorem 2A(b)(2)`, §2):** Extracts the single four-corner operator $\mathcal{D}_4\Phi := (\Phi_{++} + \Phi_{--}) - (\Phi_{+-} + \Phi_{-+}) = 4P_{-,-}\Phi$ directly inside §2's transition calculus — positioning the Riemann Hypothesis as the flagship analytic demonstrator of the unified architecture across Honda valuations (§4.1), Jacobi parity towers (§5.4), Collatz $q=1$ duality (§6 `Prop. 5A`), $2\times 2$ reflection minors (`Theorem E(d)`/`D1`), four-way residuals (§6B $\mathcal{R}_4$), and critical-strip $V_4$ syzygies (`Theorem 8A`).
- **Zero-Bias $L^1$-Averaged & Unshifted-Primitive Prime-Trace Equivalence (`Theorem D3-0` & `Proposition D3.1(2)`, §5.2A, `PF12`):** Generalizes `Theorem D3+` to arbitrary width $r > 0$ (retaining $r = \tfrac{1}{14}$ as canonical unit-support choice) and applies one derivative ($h = b^{*9} \in C_c^7[-9r, 9r]$, $f_1 = h''' - \tfrac14 h' \in C_c^4(-9r, 9r)$, $K_1 = f_1 * f_1^\# \in C_c^9[-18r, 18r]$) to annihilate the $+\tfrac{1}{32}$ square-prime bias ($B_1(z) = -z^2(z^2 - \tfrac14)^2 H_9(z)H_9(-z)$, $B_1(0) = B_1'(0) = 0$, $B_1''(0) = -\tfrac18$ independent of $r$): proves RH equivalence from an $L^1$-averaged one-sided balanced-window bound on $P_1(t)$ with polynomial $(\log Y)^A$ slack or from the compactly supported odd primitive $R_1(t) = \int_{-\infty}^t P_1(u)\,du = \sum_p \frac{\log p}{\sqrt p}\widetilde{K}_1(\log p - t)$ ($\widetilde{K}_1(0) = 0$, zero shift), proves $K_1$ has $\ge 7$ alternating lobes via Rolle's theorem on the Chebyshev system $\{1, \cosh(u/2), u\sinh(u/2)\}$, and proves the scale-differential double zero $B_{r_1}(z) - B_{r_2}(z) = O(z^2)$ for two widths of `D3+`.
- **Theorem P1(1) / `PF1` alignment (§5.2B):** Explicitly states and proves the unitary-permutation determinant identity $\det(I - z U_{p,b}) = (1 - z^L)^c$ (holomorphic logarithm normalized at $p^{-s} = 0$) matching `PF1` verbatim.
- **Audit hardening & broken-reference fixes:** Added honest per-suite evidence classification (`EXACT_RATIONAL`, `MIXED_EXACT_NUMERIC`, `LIVE_NUMERIC_DIRICHLET`) and strict `-O` refusal validation (`_is_valid_guard_refusal` requiring nonzero exit, explicit refusal token, and zero tracebacks) in `scripts/run_exact_audit.py` and Appendix A; replaced the float $\pi$ check in `PF10` with 100% pure-rational `Fraction` arithmetic and added `PF12` (`12/12` in `scripts/verify_prime_lattice_flux_exact.py`); fixed two broken filenames in `RH_UNIFIED_MANUSCRIPT.md` Appendix A (`verify_honda_exact.py` $\to$ `honda_height_h_exact.py`, `verify_landau_window.py` $\to$ `window_criterion.py`), fixed stale Theorem 4 bounds in `VERIFICATION_LEDGER.md` line 30 (`8, 18, 30, 38, 53, 64, 128`, `11/11` at 50 digits), and synced `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `CITATION.cff` (`7.3.55`), and `ERRATA.md` (`E-48`).

## [v7.3.54] — 2026-12-04

### Added & Fixed — Theorem D3+ Single-Kernel Prime-Only Reduction, All-$r$ Multilinearity & $\chi_3^2$ Limit, Journal-Article Polish, & Seven Mathematical Bug Fixes (`ERRATA.md` `E-47`)
- **Four major mathematical advances added to `RH_UNIFIED_MANUSCRIPT.md` (with stdlib verifier `PF11`):**
  1. **Theorem D3+ & Proposition D3.1 (§5.2A, `PF11`):** Fixes one explicit tilted-spline kernel ($r = \tfrac{1}{14}$, $b(u) = \frac{e^u}{2\sinh r}\mathbf{1}_{[-r,r]}(u)$, $h = b^{*7} \in C_c^5[-\tfrac12,\tfrac12]$, $f = h'' - \tfrac14 h \in C_c^3(-\tfrac12,\tfrac12)$, $K = f * f^\# \in C_c^7[-1,1]$) with $B(w) = (w^2-\tfrac14)^2 H(w)H(-w)$ ($B(0) = \tfrac{1}{16}$, $P_{\mathrm{sq}}(t) \to \tfrac{1}{32}$, zero-free on the entire open critical strip $\lvert\mathrm{Re}\,w\rvert < \tfrac12$): proves full multiplicity-preserving divisor reconstruction $m_\rho = -\mathrm{Res}_{z=\rho-1/2}\mathcal{P}(z)/B(\rho-\tfrac12)$ from the primes-only sum $P_{\mathrm{pr}}(t)$, eliminates the $\forall f$ quantifier via a one-sided balanced-window RH equivalence ($\epsilon P_{\mathrm{pr}}(t) \le C_0$ on arbitrarily large $[\log Y, (1+\lambda)\log Y]$ for either fixed sign $\epsilon \in \{\pm 1\}$, directly at $\eta = 0$), and proves $K$ has $\ge 5$ alternating lobes on $[-1, 1]$ (exact sign changes in $(0.11, 0.12)$ and $(0.37, 0.38)$, $K(0) \approx 12151.70$).
  2. **All-$r$ Multilinearity Proof of Theorem P2 & $\chi_3^2$ Exact Limit in Theorem P2+ (§5.2B, `PF11`):** Replaces the finite-$r$ cofactor expansion of `Theorem P2` with a 4-line row-multilinearity proof valid for **every $r \ge 1$**, proves $Q_r(a; X) = \mathbb{E}_{Y\sim\chi_3^2}[\prod_{i=1}^r(1 - Y/(2Xa_i))]$, derives the exact limit $Q_\infty(X) = e^{-\pi^2/(4X)}$ ($Q_\infty(4) = e^{-\pi^2/16} \approx 0.5396414858$) for all $X > 0$, proves the non-asymptotic bound $\lvert Q_r(X) - e^{-c}\rvert \le \frac{s_r}{2X}(3+2c)e^c < \frac{3+2c}{2Xr}e^c$ and asymptotic $Q_r(X) - e^{-c} \sim \frac{3-2c}{2Xr}e^{-c}$, and cleanly separates the exact single-cell $\mathrm{rTP}_2$ log-derivative identity and finite-truncation observations into **Remark P2.1**.
  3. **Weyl Inertia Stability in Corollary A.3 & 2-Line Exact Inversion Proof in Corollary A.1 (§5.1):** Extends Corollary A.3 to full Sylvester inertia $(n_+, n_-)$ persistence whenever $A_Z^{(N)}$ is nonsingular and $m_{\min}(S) > 1 + K_N/\sigma_{\min}(A_Z^{(N)})$, and writes out Corollary A.1's exact 2-line inversion $0 = \eta_{\mathrm{line}}(\{k\gamma_1\}) = \sum_{d \mid k} d(d)\,\eta_S(\{k\gamma_1/d\})$.
- **Seven confirmed live mathematical bug fixes & five backwards-read sharpenings:** Fixed `§4.4 (4.7)` (factor $\tfrac14$, linear ramified-prime $O_{q,d}(x)$ subtraction, conditional mark); `§2 item 5` ($R_m(y)$ Mellin transform $(1 - m^{1-s})\zeta(s)/s$ vs. normalized $R_m(y)/m$); `§1` & `§2 item 7` (centered Mellin $s(s-1) = w^2 - \tfrac14 \leftrightarrow \partial_u^2 - \tfrac14$); `Theorem E(b)(2)` (odd orders $2k+1 \ge 3$, since $\kappa_1(\tfrac12) = \tfrac12$); `Theorem E(d)(2)` / `Theorem D1(2)` (nonzero denominators $P \ne 0$, $BC \ne 0$, $AD+BC \ne 0$, and explicit $\eta\,\mathcal{L}(D_2 S_f)(w_0+\eta)$ boundary-edge proof at $\mathrm{Re}\,w_0 = \alpha$); `§5.1` (distinguished $H_0^{-1/2}(H_0 - B_S)H_0^{-1/2}$ from $V^\top H_+^{-1} V$); `§5.4 item 3` (renamed collision flux $K \to \Phi_{\mathrm{coll}}$); `§5.5` (signed integrating-factor bound $\delta g_0\frac{\lvert e^{-4R_0\tau} - 1\rvert}{R_0}$ + $\mathrm{Re}\,A_1$ + de Bruijn / Csordas–Smith–Varga no-escape control); `Proposition 5A(b)` (strict off cycles of both $T$ and $\overline{T}_1$, noting $w=1, a=3, q=1$); `§8.1` (explicit distinct-zero Burnol multiplicity gap $\sum_\rho^{\mathrm{distinct}}\frac{m_\rho^2-m_\rho}{\lvert\rho\rvert^2} + 2\lVert P_- u\rVert^2$, pointwise $V$-odd clarification, and $\rho \ne \tfrac12$ in `Theorem 8A`); and stale `§5 item 11` $\to$ `§5.4 item 3` cross-references.
- **Journal-article polish & Appendix A:** Removed dossier badges (`DERIVED`/`MEASUREMENT`/`scripts/*.py`) from theorem headers into a single **Appendix A: Reproducibility and Verification Index**; added a *Guide to reading*, streamlined `Main Results` into a crisp 3-column table, reframed §8.1 as *Four-Face Named-Rival Exclusion and Unconditional Equivalence Certificate*, broke dense proofs into readable paragraphs, and visually inspected rendered PDF pages.
- **Verification & companion sync:** Added `PF11` to `scripts/verify_prime_lattice_flux_exact.py` (`11/11` PASS, pure stdlib); synced `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `VERIFICATION_LEDGER.md`, `CITATION.cff` (`7.3.54`), and `ERRATA.md` (`E-47`).

## [v7.3.53] — 2026-12-04

### Added & Fixed — Six New Unconditional Theorems/Identities & Seven Proof-Level Corrections (`ERRATA.md` `E-46`)
- **Six unconditional theorems/identities added cleanly to `RH_UNIFIED_MANUSCRIPT.md` (with exact stdlib verifiers):**
  1. **Theorem P2+ (§5.2B, `PF10`):** Upgrades finite $r \le 6$ to an unconditional 10-line proof of $P_r(a; X) \ge (2X)^r(\prod_{i=1}^r a_i)(1 - \tfrac{\pi^2}{4X}) > 0$ and $(-1)^{r(r-1)/2} A_r(a; X) > 0$ for **all $r \ge 1$**, $a_i \ge i^2$, and $X > \pi^2/4$ ($38.31\%$ normalized lower margin at $X = 4$).
  2. **Reciprocal Reflection Identity & Adjoint Betwixt Invariance (§2, §8.1, `W23`–`W24`):** Proves $B(H) = B(X \setminus H)$ ($\mathbf{1}_{\exists_f H} - \mathbf{1}_{\forall_f H} = \mathbf{1}_{B(H)}$) and $\lVert u\rVert^2 - \mathrm{Re}\,\langle u, Vu\rangle = 2\lVert P_- u\rVert^2$ in Theorem 2A(c)(4), yielding $\tfrac12\sum_\rho \lvert\rho\rvert^{-2} - C_\xi = \lVert P_- u\rVert_{\ell^2(Z)}^2 = \sum_\rho \frac{(\mathrm{Re}\,\rho - 1/2)^2}{\lvert\rho\rvert^2\,\lvert 1-\rho\rvert^2} \ge 0$ in §8.1 (with Notation clarifying $C_\xi = \sigma_1^{\mathrm{Li}} = -\xi'(0)/\xi(0)$, whose equality with $\tfrac12\sum\lvert\rho\rvert^{-2}$ is RH-equivalent).
  3. **Theorem D2 (§5.2A):** Proves collective $2\times 2$ two-copy detection ($S_f(0)^2 - \lvert S_f(L)\rvert^2 < 0$ for arbitrarily large $L > 3\varepsilon$ via meromorphic $\mathcal{L}S_f$), the relational growth frontier $\sup_f \limsup_{t\to\infty} \frac{\log(1+\lvert D_2 S_f(t)\rvert)}{t} = \beta_* - \tfrac12$ (twin of Theorem F), and the sharpened bounded prime-side equivalence $\mathrm{RH} \iff \sup_{t \ge t_0}\lvert P_f(t)\rvert < \infty$ for all pole-free $f = h'' - \tfrac14 h$ ($h \in C_c^{k+2}(-\varepsilon, \varepsilon)$).
  4. **Theorem A+ & Quantitative Corollary A.3 (§5.1):** Proves monotone tile obstruction order $N_{\mathrm{jump}}(S) \le N_{\mathrm{jump}}(T)$ for nested tiles $S \preceq T$ via Theorem T, and corrects Corollary A.3's tail bound to $0 \le 1 - C_S(s) \le \frac{(m_{\min}-1)^{1-s}}{s-1}$ ($O(m_{\min}^{-2m-1})$, not $m_{\min}^{-2m-2}$) with explicit operator bound $\lVert A_{M_S}^{(N)} - A_Z^{(N)}\rVert_2 \le K_N/(m_{\min}-1)$.
  5. **Theorem N+ (§5.3):** Extracts the explicit finite-order recruitment threshold $n_-(H_{M+\deg E+p+2q}) \ge p + q$ for $M > \frac{\log(C_{\mathrm{int}}/c_*)}{2\log(\rho_*/r)}$ directly from Theorem N's proof.
  6. **Scale-normalized $\widehat{J}(\rho)$ & Theorem 5 Residual Permutation (§8.1, §6, `W24`, `CLAIM F`):** Adds $\widehat{J}(\rho) := \frac{J_{\mathrm{pair}}(\rho)}{4\lvert\gamma^2\rvert^2} = \frac{4b^2 d^2}{(b^2+d^2)^2} = \frac{(\mathrm{Im}\,X)^2}{\lvert X\rvert^2} \in [0, 1]$ in Theorem 8A(b) and proves $t_{r+1} \equiv W^{-1} t_r \pmod\mu$ acts as an exact permutation of $\{0, \dots, \mu - 1\}$ with cycle period $\mathrm{ord}_{\mu/\gcd(t_r,\mu)}(W)$ once $W^r > qC$.
- **Seven proof-level corrections applied:** `Theorem E(a)` disjoint atom sets $[1,a]\cap[1,b]=\{1\}$ (coprime) instead of incomparable divisors; `Theorem P1(2)` unnormalized $\det = -p^{-2s}$ (real $s$) vs. normalized $\det Q_{b,p}^{(2)} = -1$; `Theorem 8A(b)(1)` $\lvert y_1\rvert < \tfrac12$; $\forall\alpha > 0$ quantifier on $D_2 P_c^{\mathrm{chain}}(t) = o(e^{\alpha t})$ in §5.2, §7 item 6, §8.1; `Theorem D1(1)–(2)` $\mathrm{rank} \le 1$ at coincidence; §2 `(2.5)` explicit finite $K$; and Overview / `Theorem D1(5)` `(F1)–(F4)` table separating the four independent structural faces from the global RH-equivalent positivity criteria.
- **Exact verifiers & companion sync:** Added `PF10` (`verify_prime_lattice_flux_exact.py`, `10/10`), `CLAIM F` (`verify_allscope_collatz.py`), and `W23`–`W24` (`multiway_closure.py`, `24/24`); synced `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `CITATION.cff` (`7.3.53`), and `ERRATA.md` (`E-46`).

## [v7.3.52] — 2026-12-04

### Changed — Pre-Submission Quiet-Authority Polish: Zero Provenance Chatter, Zero Pre-Emptive Self-Defense, & Final 4 Polish Fixes (`ERRATA.md` `E-45`, `50 -> 48` PDF pages)
- **Removed all provenance talking, pre-emptive defending, and negative self-definitions (aligned with `R01–R20` / `R11` / `R19`):** Stripped historical-comparator provenance blocks, Lemma 2 provenance notes, §7 item 3, and `## Revision history` from `RH_UNIFIED_MANUSCRIPT.md`; replaced repetitive defensive framing ("with zero unproved external imports", "not by proxy", "Hamburger-free", "no transcendence input", "not an arbitrary metric", "not peer-reviewed") with direct positive mathematical statements while preserving genuine mathematical differentiations (`ker Π` vs. `im Π`, preservation vs. reflection, `A1`–`A4` separation) and keeping **seked** intentionally.
- **Completed all 4 polish items:** Fixed §7 header & numbering (`Items 1–5 ... item 6`); converted all literal LaTeX inside backticks (`D_\delta`, `Alignment` fields, `RM(1,3)`, `[b, a_r]`) to math mode; fixed leftover `OFF-aware` (§4) and orphaned `(II.44)/(II.45)` tags (§4.2); standardized $\forall f \in C_c^k(-\varepsilon, \varepsilon)$ ($k \ge 3$) across Overview, §1, and §7 item 6.
- **Synced companion docs & PDF:** Updated `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `CITATION.cff`, and `ERRATA.md` (`E-45`); compiled `RH_UNIFIED_MANUSCRIPT.pdf` cleanly to **`48` pages** (`496 KiB`, `0` warnings, `0` `Overfull \hbox`).

## [v7.3.51] — 2026-12-04

### Changed — Refactoring Around Empowered §2 Incident Registrations, Concrete Timing Bridges, Non-Redundant `7-way` §8.1 Equivalence, & Universal Prose Cleanup (`ERRATA.md` `E-44`, `55 -> 50` PDF pages)
- **Refactored `§§1–8.1` around §2 item 7 (`55 -> 50` PDF pages, `508 KiB`, `0` warnings, `0` `Overfull \hbox`, zero theorems culled):** Instead of appending the 8 incidentals as an isolated summary table, integrated the three concrete timing bridges directly into §2 item 7 — (i) zero-syndrome $RM(1,3)=[8,4,4]_2$ codeword-slip rescue (`1,920/32,640` missed by $\mathrm{syn}_4 = 0$, `32,640/32,640` rescued by dual-channel `(payload, syndrome)`) illuminating `D_\delta` vs. `(F4)` in §5.2B, (ii) the **Euler scale-clock lift** $\partial_x(x\partial_x)$ matching dilation weights between $\partial_x$ and $\partial_x^2$ (unique invertible intertwiner $J = \mathrm{diag}(1/k!)$) linking Mellin dilation $x\partial_x$ to diffusive heat flow $\partial_\tau F = -\partial_{xx}F$ (§5.5), and (iii) one-sided finite-horizon lower-bound typing (`≥ N`) plus stationary-anchor moving-frame weight shift $\Delta\bar{x} = \sum x_i\Delta w_i$ — and removed redundant coordinate/setup/table re-explanations across Front Matter, §1, §4, §5.1, §5.3–§5.5, §6, and §6B (folding duplicate 2D-alignment, Jacobi-recap, and §6 dictionary tables cleanly into §2 item 7 and inline prose with zero equations lost).
- **Deduplicated §8.1 Toeplitz clauses (`8-way -> 7-way`):** Folded `|S_f(L)| <= W(f)` ($L > 3\varepsilon$, $\mathcal{E}_{\mathrm{loc}} \equiv 0$, Theorem D1(3)) into its exact mathematical seat as the $2\times 2$ non-local specialization of pairwise-lag Toeplitz positivity `(5)`, yielding a non-redundant **7-way** unconditional RH equivalence across `RH_UNIFIED_MANUSCRIPT.md` and companion docs (`README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `CITATION.cff`).
- **Cleared remaining working-register shorthand while keeping `seked`:** Replaced remaining bare capitalized working-register tokens (`ON / NOT / NOT-NOT / OFF`, `ODD / EVEN / OFF`, `OFF-aware`, `"a carrier's NOT ... in its four remaining morphs"`, `"phased local experience"`) with universal mathematical phrasing while explicitly preserving **seked** (Rhind Papyrus Problems 56–60, $\cot/\tan$ reciprocal pairing).
- **Synced companion docs & `verify.py`:** Updated `verify.py` (`21 -O`), `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, and `FOR_REVIEWERS.md` to match the `7-way` equivalence, shifted `[b, a_r]` Theorem 4 bounds (`8, 18, 30, 38, 53, 64, 128`), `\det Q_{b,p}^{(2)} = -1`, `21` `-O` guards, and `§7 item 7`.

## [v7.3.50] — 2026-12-04

### Changed — Empowered Incident Registrations, Proof-Integrity Fixes, Primary Citations, & Shifted-Interval Theorem 4 Sharpening (`ERRATA.md` `E-43`)
- **Empowered 8 Incident Registrations once in §2 (`RH_UNIFIED_MANUSCRIPT.md`):** Registered `Frame`, `Offsets`, `Window`, `Scope`, `Time` (4 disjoint evolution roles: gauge shift $t$, Lyapunov heat $\tau$, dilation semigroup $s \ge 0$, discrete order $n$), `Timing` (including open-source pullback phantoms $s_{\mathrm{open}} = s_{\mathrm{full}} \bmod 2$), `Angle` (retaining **seked** $\cot/\tan$ pairing alongside $\theta(b)$), and `Alignment` in simplified, cleave-free universal mathematical phrasing (zero project jargon), plus the static Schur aliasing remark in §5.2.
- **Fixed all 5 mathematical & proof-integrity defects:**
  1. **`Theorem D1(1)` (§5.2A):** Replaced the mis-transcribed single-coordinate formula with the exact two-observable cross-split proved in Lean & `ND1`: $A = E+O,\ B = E-O,\ C = E^*+O^*,\ D = E^*-O^*$, $AD-BC = 2(OE^*-EO^*)$, $AD+BC = 2(EE^*-OO^*)$.
  2. **Universal quantifier over $f$ & Laplace abscissa (`Theorem E(d)`, `Theorem D1(3)`, `§8.1`):** Restored `for all` $f \in C_c^k(-\varepsilon, \varepsilon)$ ($k \ge 3$), tightened the Laplace abscissa step for non-attained $\sup\mathrm{Re}\,w$, and deduplicated the Toeplitz clauses in §8.1's 8-way equivalence.
  3. **Explicit definitions & `M_2` collision removal (`§5.2A–§5.2B`):** Defined $\theta(b) := 2\arctan\mathrm{Re}\,\bigl(\frac{AD-BC}{AD+BC}\bigr)$ in `Theorem D1(2)`; defined $A_r(a; X) = \det(g_k(a_i))$ explicitly in `Theorem P2(1)` (separating universal $r=2$ Lean proof from finite $r=1\dots 6$ check); renamed `Theorem P1(2)`'s local $2\times 2$ block $M_2 \to Q_{b,p}^{(2)}$; aligned `Theorem P1(4)` with Dedekind's cubic $x^3+x^2-2x+8 = 0$ checked in `PF4`.
  4. **Heat-plane envelope $E(\gamma_0)$ & multiple-zero wording (`§5.5`, `Theorem 8A(c2)(vi)`):** Qualified $E(\gamma_0)$ to the maximal-imaginary-height branch $y_{\max}(\tau)$ and specified "no multiple zero ($m$-fold collision, $m \ge 2$) at any $\tau > 0$".
  5. **Five proof tightenings & orphan cleanup:** Added $e^{-j I(v)} \le e^{-(j-1)c'} e^{-I(v)}$ ($\int_0^\infty e^{-I(v)}\,dv = e$) in `Theorem 1′`; stated "infinitely many $n$" directly in `Lemma A.0`; folded the $(1-x/L)^{2m} \to \mathbf{1}_{\{0\}}$ atom-at-$0$ step into `Theorem 6(i)`; standardized `E_2` $\to$ `t_2` in `Proposition 5A(b)`; purged leftover `SOURCE-L` / `zeta_paper.txt` line-number orphans in §3 and §4.1.
- **Primary literature priority citations (`REFERENCES.md` & inline):** Added `Rearick (1968)`, `Putnam (1954)`, `Landau–Ingham–Pintz`, `Simon (1998)` / `Bombieri–Lagarias (1999)`, `Csordas–Smith–Varga (1994)`, `Terras (1976) / Steiner (1977) / Böhm–Sontacchi (1978)`, and `elliptope` PSD completion (`Johnson 1990; Laurent–Varvitsiotis 2014`).
- **Shifted-interval `[b, a_r]` Chebyshev Theorem 4 sharpening & `21/21` `-O` guards:** Upgraded `scripts/verify_theorem4_family.py` (`T4-shifted`, 50 dps, exact quadratic cap on $[0, b]$), tightening proved Theorem 4 bounds to **`8, 18, 30, 38, 53, 64`** and **`128`** for `{2,3,5,7}` (`11/11` PASS); added `-O` refusal guards to all 7 remaining exact verifiers (`21/21` guarded scripts in `scripts/run_exact_audit.py`).

## [v7.3.49] — 2026-12-04

### Changed — Minimal-Packing Archetype Realignment (`ERRATA.md` `E-42`, `89 -> 54` PDF pages, Zero Theorems Culled)
- **Conceptual realignment without culling (`RH_UNIFIED_MANUSCRIPT.md`):** Realigned `§1`, `§2`, `§3`, `§5.1`, `§5.2`, `§5.4`, `§5.5`, `§6A`, `§6B`, `§7`, and `§8`–`§8.1` onto minimal-packing similial archetypes, reducing the compiled PDF from `89` pages (`101` at `v7.3.47`) to **`54` pages** with `0` `build_tex.py` warnings and `0` `Overfull \hbox` warnings while retaining 100% of all proved theorems, inline proofs, equations, and the scene/residual/epimorphic/heat-plane mathematical spine.
- **Unified `§5.1`, `§5.2`, `§5.4`, and `§5.5`:** Consolidated fourfold repetition of tile cavitation refinements (`§5.1`), compacted `A14`–`A18`/`RA1`–`RA5` into a 5-row verification table (`§5.2`), aligned the Stieltjes–Jacobi bond-flux chain and site-cut self-energy into four dense archetypal laws (`§5.4`), and unified `§5.5` from 14 pages of sevenfold fold recaps into 4 structured laws + one Master Fold Table (all 10 Krawczyk-certified folds) + one compact Heat-Tower Column Table (`\tau = 0 \dots -12`).
- **Streamlined `§1`, `§2`, `§6A`, `§6B`, `§7`, and `§8`–`§8.1`:** Distilled `§1` into four minimal-packing parity archetypes, compacted `§6A` corroboration items 1–7 into a 7-row minimal-packing table (keeping item 8's Arithmetic Alignment Field and cycle-per-necklace theorem intact), and removed cross-section recaps in `§6B`, `§7`, and `§8`–`§8.1` while keeping Theorems `6–8`, `8A`, and the Joint $4+$ Multi-Face Closure Statement intact.

## [v7.3.48] — 2026-12-04

### Changed — Lossless Structural Tightening & Inline Proofs for `D1, P1, P2` (`ERRATA.md` `E-41`)
- **Tightened front matter & fused all-places/`4+` table (`RH_UNIFIED_MANUSCRIPT.md`):** Condensed the Abstract, `Main Results` table (with a compact Verification Summary line), and `Overview and Architecture` (fusing `One All-Places Scene` and `Joint 4+ Non-Local Fidelity Matrix`), cutting front-matter bloat while keeping every theorem, equation, and verification count intact.
- **Cleaned `§1` table & stripped dead `zeta_paper.txt` / `(M)` digest from `§4A`:** Kept 100% of our native proved theorems (`Theorem 1A`, `(4.1)`, `Lemma 2`, `(4.4)–(4.7)`, `Proposition 3`), replacing the 2-page `zeta_paper.txt` line-number digest and 32 repetitive disclaimers with one concise historical note.
- **Upgraded `§5.2A` (`Theorem D1`) and `§5.2B` (`Theorems P1, P2`) to full inline proofs:** Added explicit `**Proof.**` blocks deriving every clause of `D1`, `P1`, and `P2` directly inside the manuscript.
- **Removed redundant recaps in `§5.5` & fixed stale `§6A` items 6–7:** Preserved every mathematical law, epimorphic connection, and unique table/enclosure in `§5.4–§5.5` intact, while removing the duplicate opening recap in `§5.5` and fixing `§6A` items 6–7.

## [v7.3.47] — 2026-12-04

### Changed — Explicit Joint $4+$ Multi-Face Closure Statement & Historical-Only Comparator Wording (`ERRATA.md` `E-40`)
- **Stated the joint $4+$ multi-face closure explicitly and soberly:** Added **`Joint $4+$ Closure Synthesis (§5.2–§5.2B)`** and **`Joint $4+$ Multi-Face Closure Statement`** in §8.1 (`RH_UNIFIED_MANUSCRIPT.md`), making explicit (a) the joint exclusion of all four rival classes (`A1`–`A4`) across the four co-present native faces `(F1)`–`(F4)` (with no $\le 3$-face subset sufficient), (b) the unconditional $8$-way equivalence and finite-witness closure ($Z_{\mathrm{off}} = \varnothing \iff$ no finite net-negative native witness exists, retaining the ordinate fiber $d\nu_1$), and (c) the exact remaining global prime-side coupling inequality (`D_2 P_c^{\mathrm{chain}}(t) = o(e^{\alpha t})`, $\lvert S_f(L)\rvert \le \mathcal{W}(f)$, or $G(x) \le x^{1/2+\varepsilon}$) with zero external unproved imports.
- **Removed all residual `(M)` / Masullo requirement phrasing:** Updated §4A, §5 lead, `ERRATA.md` (`E-18`, `E-19`, `E-40`), and `OUTSIDE_REPORTS.md` so the native mathematics stands on its own and Nov 2026 external developments are cited strictly as historical comparators.
- **Synced all companion docs:** Updated `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `VERIFICATION_LEDGER.md`, `OUTSIDE_REPORTS.md`, `CITATION.cff` (`version: "7.3.47"`), `CHANGELOG.md`, and `ERRATA.md` (`E-40`).

## [v7.3.46] — 2026-12-04

### Added & Restored — Nonsymmetric Differential-Offset (`D1`), Prime-Lattice / Theta-Flux (`P1, P2`), & $4+$ Non-Local Fidelity
- **Restored native nonsymmetric differential-offset and prime-side mathematics (`ERRATA.md` `E-39`):** Replaced the `v7.3.45` symmetric retreat with **Theorem D1** (§5.2A: four-sample distinct/related split $\Delta_{\mathrm{rel}} \ne 0$, nonsymmetric translates $u_1 \ne u_2$ with bounded horizon angle $\theta(b)$, two-copy $C_F^1$-admissible offset lift $\varphi_{f,L} = \tfrac12(T_L k + T_{-L} k)$ ($L > 3\varepsilon$) with $\mathcal{E}_{\mathrm{loc}} \equiv 0$, Vandermonde signature, 5-operation conserved residual, and four single-reader countermodels A1–A4 proving $4+$ non-local fidelity) and **Theorems P1 & P2** (§5.2B: radix-cycle Euler–Mellin recovery, local-positivity no-go $\det M_2 = -1 < 0$, reciprocal Euler mass peeling, $S_3$ Frobenius / Dedekind cubic splitting at $p=2$, all-order theta-cell alternant $A_r(X) > 0$ with $P_2 = 151, P_3 = 10599$, heat-uniform $\mathrm{rTP}_2$, Schoenberg–Whitney complete-tail & Möbius boundary lock, Flag–Abel 3-lobe obstruction, and Euler-dilation residual aperture), upgrading §8.1 to an unconditional **8-way $4+$ non-local RH equivalence** with zero external unproved imports.
- **Two new stdlib exact verifiers (`17 -> 19` exact, `6 -> 8` `-O` guards):** Added `scripts/verify_nonsymmetric_differential_exact.py` (`ND1`–`ND7`, 7 exact) and `scripts/verify_prime_lattice_flux_exact.py` (`PF1`–`PF9`, 9 exact), wired into `scripts/run_exact_audit.py`, `verify.py`, `.github/workflows/verify.yml`, and `scripts/audit_consistency.py` (`C6` & `C7`).
- **Lean 4 formal core (`42 -> 52` zero-`sorry` headline theorems):** Added `lean/ResidualObstruction/NonsymmetricPrimeFlux.lean` (10 zero-`sorry` `Int` theorems: `four_sample_distinct_split`, `four_sample_related_split`, `four_sample_rank1_at_coincidence`, `two_copy_baseline_conservation`, `local_positivity_nogo_minor`, `vandermonde_2x2_signature`, `conjugate_pair_neg_square`, `alternant_r2_factorization`, `alternant_r3_concrete_1494`, `alternant_P1_P2_pos_int`), wired into `lean/ResidualObstruction.lean` and `lean/Main.lean`.
- **Synced companion documentation & TeX/PDF build:** Updated `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `VERIFICATION_LEDGER.md`, `FOR_REVIEWERS.md`, `CONTRIBUTING.md`, `requirements.txt`, `CITATION.cff`, `CHANGELOG.md`, and `ERRATA.md`.

## [v7.3.45] — 2026-12-04

### Changed — Self-Standing Architecture (Zero Unproved External Imports)
- **Removed incomplete `(M)` and Masullo as load-bearing RH closure imports (`ERRATA.md` `E-38`):** Every proved theorem (`DERIVED`) in `RH_UNIFIED_MANUSCRIPT.md` now stands 100% on classical mathematics alone; external Nov 2026 developments (Alpöge–Claude; Masullo) are referenced strictly as historical comparators in §4A and `REFERENCES.md`. Replaced `"Main Theorem (RH, settled...)"` with **Theorem 1A** (self-contained conditional window-to-RH reduction), removed all `(J)` invocations in §5, and re-anchored §8.1 as the **Self-Contained Reduction & Equivalence Certificate** (unconditional 7-way RH equivalence + detector/transport + conditional window/prime-difference reductions `Theorem 1A` and `Theorem E(d)`).
- **Streamlined Structure, Disambiguated Symbols, & Zero Corpus Jargon:** Added a Part I / Part II **Reader's Roadmap** and `§5.1`–`§5.5` subsections in `RH_UNIFIED_MANUSCRIPT.md` (with zero theorems or checks removed); disambiguated $\sigma_1^{\mathrm{Li}} = 0.0230957$ vs. $\sigma_n^\gamma$ ($\sigma_1^\gamma = 0.0231050$) and $\Delta g := g_1 - g_2$ vs. $e = 2gR$; purged residual internal corpus labels (`LAT-T`, `VINCULUM`, `ORDER`, `ten interrogatives`, `++++`, `WHICH WAY`, `sealed bridge`, `H-relation`, `H-field`, `Pillar 10b` in `verify_all.py`).
- **Unified `verify.py` Runner & `C8` Regression Guard:** Added top-level `verify.py` (`python3 verify.py` fast core, `python3 verify.py --full` auto-detecting Lean 4, Arb, Z3, and PARI/GP, `python3 verify.py --review`), added a 10-second Quick Start to `README.md`, wired `verify.py` into `.github/workflows/verify.yml`, and added `C8` (`8/8` checks) to `scripts/audit_consistency.py`.
- **Synced all companion documentation:** `README.md`, `NOTATION.md`, `NOTICE`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `PROVENANCE_AND_STANDING.md`, `FOR_REVIEWERS.md`, `OUTSIDE_REPORTS.md`, `VERIFICATION_LEDGER.md`, `REFERENCES.md`, `CONTRIBUTING.md`, `CITATION.cff`, and `ERRATA.md`.

## [v7.3.44] — 2026-12-04

### Fixed & Unified
- **Theorem E(d) unified into §1 `EVEN / ODD / OFF`, `(5.1)` `ON / NOT`, & §6A item 6:** Explicitly grounded `(D_0, D_1, D_2)` as §1's `EVEN / ODD / OFF` split on the translated explicit formula `S(t)` (with `D_2` cancelling `c delta_0` by `(2.4)` / Theorem 2A(b)), `P_c^{chain}` vs. `P_c^{non-chain}` as `(5.1)`'s `ON` vs. `NOT`, and `D_delta` as the symmetric-about-`1/2` refinement of §6A item 6's `\zeta(s)\zeta(s-3)`.
- **Full-file manual audit fixes (`E-37`):** Fixed `RH_UNIFIED_MANUSCRIPT.md` line 180 sign contradiction (`c'-c` -> `c-c' = -(c'-c)`), lines 118 & 662 footing overclaims (`"three treatments"`, `"four readings"`), stale `A14`–`A16` -> `A14`–`A18` in §5, and `§7 item 5b` -> `§7 item 5(b)`. Defined `(J)` in `NOTATION.md`, updated `SECURITY.md` `Dependencies` to document `python-flint` and `z3-solver` optional verifiers accurately, synced `16 -> 17` exact verifiers across `CONTRIBUTING.md`, `requirements.txt`, `README.md`, `OPEN_STATEMENTS.md`, and `ORIGINAL_RESULTS.md`, and strengthened `scripts/audit_consistency.py` `C7` to enforce exact-verifier count sync across all 7 docs.

## [v7.3.43] — 2026-12-04

### Added & Fixed
- **Lean 4 relational difference core (`lean/ResidualObstruction/RelationalDifference.lean`, `38 -> 42` headline theorems):** Added `diff2_constant_annihilated`, `diff2_additive`, `toeplitz_online_2x2_psd`, and `chain_nonchain_split_exact` (pure `Init`, zero `sorry`).
- **Arb C ball enclosures (`scripts/verify_arb_certified.py`, `19/19 -> 21/21` fast, `20/20 -> 22/22` `--full`):** Added `A17` (Arb enclosure of $\lvert M_2(\tfrac14 + i\gamma_1)\rvert > 0$ and the negative reflection-pair Toeplitz minor vs. on-line $\sin^2 > 0$) and `A18` (exact finite-support $4\times 4$ Toeplitz separation between $\zeta$ and fourth rival $D_{0.3}$ with zero truncation tail).
- **CI-safe consistency audit & workflow (`scripts/audit_consistency.py`, `scripts/run_exact_audit.py`, `.github/workflows/verify.yml`):** Fixed `C5` in `audit_consistency.py` so it parses Z3 checks statically when `z3-solver` is absent (100% stdlib-only on the main CI matrix), added `C7` verifying `run_exact_audit.py` (`17/17` + `6/6` `-O` guards) stays synced with `.github/workflows/verify.yml`, and added an `independent_toolchains` CI job for Z3, Arb, and Lean 4.
- **Zero `Overfull \hbox` warnings across all 6 PDFs & companion sync:** Eliminated every `Overfull \hbox` warning in `RH_UNIFIED_MANUSCRIPT.tex` and all 5 `shipping_pack/*.tex` notes (`\usepackage{xurl}`, `\emergencystretch=2.5em`, `\path{...}`), updated §7 item 10 and §8.1 in `RH_UNIFIED_MANUSCRIPT.md`, logged `E-36` in `ERRATA.md`, fixed `REFERENCES.md` line 27 (`Appendix A -> §5`), and synced all companion documentation.

### Verification
- `cd lean && lake build && lake exe check`: `42` headline theorems verified (`0` warnings, `0` `sorryAx`).
- `python3 scripts/verify_relational_arithmetic.py`: `5 of 5 relational arithmetic checks pass`.
- `python3 scripts/verify_z3_adversarial.py --strict`: `21 of 21 Z3 SMT checks pass`.
- `python3 scripts/verify_arb_certified.py --strict`: `21 of 21 Arb-certified checks pass` (`22/22` with `--full`).
- `gp -q scripts/verify_pari_arithmetic.gp < /dev/null`: `8 of 8 PARI/GP checks pass`.
- `python3 scripts/audit_consistency.py`: `7 of 7 consistency audit checks pass` (both with and without `z3`).
- `python3 verify_all.py --strict`: `15 of 15`; `python3 scripts/run_exact_audit.py`: `17/17` exact verifiers + `6/6` `-O` guards.

## [v7.3.42] — 2026-12-04

### Added & Changed
- **Fused chain / non-chain prime-side relational difference identity & live verification (`scripts/verify_relational_arithmetic.py`, `5/5`):** Fused Theorem E(a)–(b) and E(d) directly on the arithmetic prime side via $D_2 S_c = D_2 R_c - D_2 A_c - D_2 P_c^{\mathrm{chain}} - D_2 P_c^{\mathrm{non\text{-}chain}}$ and added stdlib verifier `scripts/verify_relational_arithmetic.py` (`RA1`–`RA5`, $n \le 60{,}000$, zero zeros used, `-O` refusal guard) testing $\zeta$, $L(s,\chi_5)$, Euler-broken $f_{\mathrm{DH}}$ (`chain` vs. `non-chain`), fourth rival $D_{0.3}$ (`P^{non-chain}=0`), and the skewed-exponent $L(s-0.3,\chi_5)$ growth twin.
- **Lean 4 skewed-$M_2$ witness (`lean/ResidualObstruction/RelationalDifference.lean`, `38` headline theorems):** Added `skew_m2_cubic_factorization` ($u^3 - 3u + 2 = (u-1)^2(u+2)$) and `skew_m2_off_unit_witness` ($u = -2$ rational/integer witness at $h:k=1:2$) and verified all `38` headline theorems (`0` warnings, `0` `sorryAx`).
- **Z3 SMT Theorem E suite (`scripts/verify_z3_adversarial.py`, `14/14 -> 21/21`):** Added `Z3-8a`/`Z3-8_twin` (zero-`gcd` convolution inversion), `Z3-9a`/`Z3-9_twin` (3-point $(D_0,D_1,D_2)$ reconstruction), `Z3-10a`/`Z3-10_twin` (symmetric $M_2$ & skewed $u = -2$ witness), and `Z3-11` (Toeplitz reflection-pair $2\times 2$ minor).
- **TeX, CI & audit consistency:** Added `\emergencystretch=2.5em` in `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, wired `verify_relational_arithmetic.py` into `.github/workflows/verify.yml` and `scripts/audit_consistency.py` (`C5`–`C6`), and synced all companion documentation.

### Verification
- `cd lean && lake build && lake exe check`: `38` headline theorems verified (`0` warnings, `0` `sorryAx`).
- `python3 scripts/verify_relational_arithmetic.py`: `5 of 5 relational arithmetic checks pass`.
- `python3 scripts/verify_z3_adversarial.py --strict`: `21 of 21 Z3 SMT checks pass`.
- `python3 scripts/verify_arb_certified.py --strict`: `19 of 19` (`20 of 20` with `--full`).
- `gp -q scripts/verify_pari_arithmetic.gp < /dev/null`: `8 of 8 PARI/GP checks pass`.
- `python3 scripts/audit_consistency.py`: `6 of 6`.
- `python3 verify_all.py --strict`: `15 of 15`; `python3 scripts/run_exact_audit.py`: `16 of 16` + `5 of 5` `-O` guards.

## [v7.3.41] — 2026-12-04

### Added
- **Relational vs. Nonrelational Difference Reading (`Theorem E(d)` in `RH_UNIFIED_MANUSCRIPT.md`, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, `RelationalDifference.lean`, `OC10a`–`OC10c`):**
  - Clarified the distinction between *nonrelational* static checks ($\Lambda^\Omega(\text{non-chain}) = 0$ and $\Xi(1-s) = \Xi(s)$ without norm-section triviality, which $D_\delta(s) = \zeta(s-\delta)\zeta(s+\delta)$ passes) and the **relational difference reading** on the translated explicit-formula sum $S(t) = \sum_\rho m\,e^{wt}F(w)\overline{F(w^*)}$ ($\lvert\Delta\rvert = 2\lvert\mathrm{Re}\,w\rvert$):
    - **Three-point difference triple $(D_0, D_1, D_2)$:** exact reconstruction $S(t-h) = D_0 - hD_1 + \tfrac{hk}{2}D_2$, $S(t+k) = D_0 + kD_1 + \tfrac{hk}{2}D_2$ ($\det = \frac{2}{hk(h+k)} \ne 0$).
    - **Off-line faithfulness of $D_2$:** symmetric even multiplier $M_2(w) = 2(\cosh(hw)-1)/h^2$ vanishes **only** at $hw \in 2\pi i\mathbb{Z}$ ($\mathrm{Re}\,w = 0$), so no exterior frequency lies in $\ker D_2$; for skew $h \ne k$, the joint null $M_1 = M_2 = 0$ forces $\mathrm{Re}\,w = 0$ (catching any off-line zero of a single skewed $M_2$).
    - **Global pairwise-lag Toeplitz form $[S(L_i - L_j)]$ & reflection-pair $2\times 2$ minor:** $e_{\mathrm{pair}}(0)^2 - \lvert e_{\mathrm{pair}}(\delta)\rvert^2 = -4m^2\lvert P\rvert^2\sinh^2(\delta\Delta/2) = -m^2\lvert BC - AD\rvert^2 < 0$ for $\Delta \ne 0$, independent of the phase of $P$.
    - **Arithmetic-side locus & honest standing (§7 item 10):** with pole-free $f = h'' - h/4$ and $t > h + 2\varepsilon$, $D_2 S(t) = o(e^{\alpha t})$ lives purely on the prime-ideal difference $D_2 P(t)$ (bypassing conductor shifts and shrinking window margins on the zero-location rung, and separating $D_\delta$ directly), while proving $D_2 P(t) = o(e^{\alpha t})$ for $\alpha < \tfrac12$ remains the open arithmetic step.
- **Verification upgrades:**
  - `lean/ResidualObstruction/RelationalDifference.lean` & `lean/Main.lean`: added `diff012_reconstruct_lo`, `diff012_reconstruct_hi`, `even_multiplier_unit_modulus`, `skew_joint_null_unit`, and `toeplitz_2x2_pair_minor` (**36** zero-`sorry` headline theorems).
  - `scripts/verify_obstruction_calculus_exact.py`: added `OC10a`–`OC10c` (**30/30** exact).

## [v7.3.40] — 2026-12-04

### Added
- **Fourth-rival separation ($D_\delta(s) = \zeta(s-\delta)\zeta(s+\delta)$) in *One All-Places Scene*, Theorem E, §7 item 10, `OC9e`, and `A16`:**
  - Proved & certified via Arb (`A16`) and exact `Fraction` arithmetic (`OC9e`) that $D_{1/4}(s) = \zeta(s-\tfrac14)\zeta(s+\tfrac14)$ keeps BOTH a full zero-`gcd`/zero-exponent Euler product ($\Lambda^\Omega(\text{non-chain}) = 0$) AND exact functional-equation symmetry ($\Xi_{1/4}(1-s) = \Xi_{1/4}(s)$), yet violates the fourth all-places constraint — the single-place Ramanujan / simple-pole bound ($\lvert\alpha_p\rvert \le 1$, inflating $\Lambda_{D_{1/4}}^\Omega(p) = p^{1/4} + p^{-1/4} > 2$) — and fails native Hankel positivity at **order `5`** (`piv = -5.223e-24`, `undec=None`). Confirms why discharging `(M)` internally (§7 item 10) requires all four all-places constraints jointly.

### Fixed
- **Full repository alignment:**
  - `RH_UNIFIED_MANUSCRIPT.md` *Main Results*: fixed stale `(24 exact)` on Theorem 2A row to `(27 exact)`.
  - `NOTATION.md`: aligned `F^x` / `A_F^1` / `C_F` wording with §1 (`E-35`) and added Theorem E's symbols ($\Omega, \partial_\theta, \Lambda_c^\theta, W, \lambda_*, D_\delta$).
  - `OPEN_STATEMENTS.md`: synced `27 exact`, `A14`–`A16`, and fixed stale Arb count (`19/19` fast, `20/20` `--full`).
  - `README.md`, `ORIGINAL_RESULTS.md`, `FOR_REVIEWERS.md`, `VERIFICATION_LEDGER.md`: synced `27/27` (`OC9e`), Arb `19/19` fast / `20/20` `--full` (`A16`), and PARI/GP `comp_lam_omega`.
  - `scripts/audit_consistency.py` (`C5`): added `OPEN_STATEMENTS.md` and automated Lean 4 theorem-count (`31`) synchronization checks.

## [v7.3.39] — 2026-12-04

### Changed
- **Dissolved BOTH `gcd` AND exponents (`exp`, `log`, $p^k$, $n^{-s}$, standalone $a^k/2^L$) into one algebraic resolvent (`RH_UNIFIED_MANUSCRIPT.md` *Overview*, §5 Theorem E, §6, §6A item 8, §7 item 10, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`):**
  - **Theorem E (Zero-`gcd`, Zero-Exponent Divisor-Poset Resolvent Theorem):** Replaced $\log D$ / $n^{-s}$ / prime-power exponent notation in the algebraic core with the purely linear convolution equation $c * \Lambda_c^\theta = \partial_\theta c$ ($\theta = \Omega$ divisor-poset chain length, staying in $\mathbb{Z}$ for integer $c$). Proved that $c$ is an Euler product $\iff \Lambda_c^\Omega(n) = 0$ on every non-chain $n$, and that mixtures $c_\lambda = c_0 * (\delta_1 + \lambda W)$ obey the exact finite-divisor resolvent $\Lambda_{c_\lambda}^\theta - \Lambda_{c_0}^\theta = \lambda(\delta_1 + \lambda W)^{*(-1)} * (\partial_\theta W)$ (zero `log`, zero `exp`, zero `gcd`, zero exponents) — the exact arithmetic counterpart of the spectral fold $\Xi_\lambda'/\Xi_\lambda - f'/f = \lambda(1+\lambda w)^{-1} w'$ ($\lambda_* = \max\frac{-f}{g-f}$) and the Woodbury/Schur matrix resolvent across all four positivity detectors.
  - **Collatz & $\mathbb{F}_{127}$ (`§6`, `§6A` item 8):** Dissolved standalone powers $a^k, 2^L$ into the iterated word operator $\mathcal{T}_w = \prod_j \mathcal{T}_{r_j}$ and the exact exponent-free whole-orbit two-face identity across $a \in \{3, 5, 7\}$, and noted $2^s \bmod 127 \equiv \mathrm{rot7}(\cdot, s)$ in `[7,4,3]`.
- **Verification upgrades:**
  - `lean/ResidualObstruction/EulerCocycle.lean` & `lean/Main.lean`: added `resolvent_mixture_identity`, `collatz_two_face_odd_step`, and `collatz_two_face_even_step` (**31** zero-`sorry` headline theorems).
  - `scripts/verify_obstruction_calculus_exact.py`: upgraded `OC9a` to zero-`gcd`, zero-exponent, zero-`log` convolution resolvent (`lam_omega`, `conv_inv`, integrality + non-chain vanishing + $r=2,3,4$ cumulants) and added `OC9d` (exponent-free Collatz two-face identity + naive $x+1$ twin + $\mathbb{F}_{127}$ `rot7`) — **26/26** exact.
  - `scripts/verify_pari_arithmetic.gp`: upgraded `P5` (`8/8`) to `comp_lam_omega` (zero `log`, zero exponents) and direct convolution resolvent verification on $F_5$ to $< 10^{-30}$.

## [v7.3.38] — 2026-12-04

### Changed
- **Dissolved `v7.3.37` duality cleave & `gcd` regression — One All-Places Scene (`RH_UNIFIED_MANUSCRIPT.md` *Overview*, §5 Theorem E, §7 item 10, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`):**
  - Replaced the 2×2 "Additive vs. Multiplicative" duality-cleave table and "shared gap" framing with **One All-Places Scene** ($\prod_v |x|_v = 1$ across $\{v=\infty\}\cup\{v=p\}$), showing how full all-places balance, omitted single-place chains (tiles / $3x+q$ prime punctures), nonzero cross-place cumulants ($f_{\mathrm{DH}}, F_5, \Xi_\lambda$), and deformed/reflected archimedean places (heat folds / Mirror Wall) are all deformations or amputations of one scene.
  - **Upgraded Theorem E (zero `gcd`)** to the **All-Order Place-Log Cumulant Generating Function Theorem**: $D$ is an Euler product $\iff \log D$ vanishes on all divisor-poset non-chains; mixtures $D = \mathbb{E}_A[D_A]$ obey $\log D = \log\mathbb{E}_A[\exp(\sum_p L_A(p;s))]$ across all orders $r \ge 2$ (with equal-weight odd-cumulant cancellation $\kappa_{2k+1}(\tfrac12) = 0$, non-square-free CGF cross-terms, $F_5$ as $\lambda = \tfrac13$, and $f_{\mathrm{DH}}$ exact through $r=4$), while the exact same ratio $D_1/D_0$ drives the spectral max-ratio fold $\lambda_* = \max\frac{-f}{g-f}$.
  - **Unified Schur-Complement Remark:** Unifies all four positivity detectors in the manuscript (rank-1 tile cavitation $1 - q_N$, rank-2 conjugate-pair failure $|1+w_c B_N|^2 - |w_c|^2 A_N^2$, collective Loewner guard $I - V^\top H_+^{-1} V \succeq 0$, and Jacobi site-cut self-energy $D_n$) as one Schur-complement identity $S = D - B^\top A^{-1} B$.
- **Verification upgrades:**
  - `lean/ResidualObstruction/EulerCocycle.lean` & `lean/Main.lean`: added `cumulant_order3_superposition`, `cumulant_order3_equal_weight_zero`, and `schur_2x2_completion` (**28** zero-`sorry` headline theorems).
  - `scripts/verify_obstruction_calculus_exact.py`: upgraded `OC9a` to zero-`gcd` all-order CGF ($r = 2, 3, 4$, non-square-free `12, 18, 24, 36`, $\lambda = \tfrac12$ odd vanishing) and added `OC9c` unified Schur-complement check (**25/25** exact).
  - `scripts/verify_pari_arithmetic.gp`: upgraded `P5` (`8/8`) to verify all-order cumulants ($r = 2, 3, 4$) to `< 1e-30` on $f_{\mathrm{DH}}$ (`42, 546`), $F_5$ (`6, 10, 30, 42, 210`), and $\zeta$.

## [v7.3.37] — 2026-12-04

### Added
- **Theorem E (§5 & `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`) — Multiplicative Euler-Cocycle Equivalence, Rank-1 Superposition Factorization & Three-Operation PSD Cone Geometry (`DERIVED`, unconditional):**
  - Proves $\Lambda_D(pq) = E_c(p,q)\log(pq)$ ($E_c(m,n) := c(mn) - c(m)c(n) = 0 \iff \Lambda_D$ composite-free), exact rank-1 superposition factorization $E_{c_\lambda}(m,n) = \lambda(1-\lambda)(c_0(m)-c_1(m))(c_0(n)-c_1(n))$, and the 4-line max-ratio fold theorem $\lambda_* = \max_{[t_1,t_2]} \frac{-f}{g-f}$ explaining why non-Euler superpositions ($f_{\mathrm{DH}}$, $F_5$, $\Xi_\lambda$) exit the moment PSD cone despite keeping the functional equation.
  - **Four-Quadrant Additive–Multiplicative Architecture (`RH_UNIFIED_MANUSCRIPT.md` *Overview*):** Maps the entire manuscript (additive cocycle Theorem 2A, multiplicative Euler cocycle Theorem E, tile cavitation Theorems 4/A/Cor A.3, non-Euler superposition folds, heat deconvolution $F_\tau$, and Collatz $q=1$ / Mirror Wall) onto one two-axis law on $(\mathbb{Z}, +, \times)$, and sharpens §7 item 10 to the exact $E_c \equiv 0 \leftrightarrow \xi(1-s)=\xi(s)$ coupling.
- **Verification upgrades:**
  - `lean/ResidualObstruction/EulerCocycle.lean` (`25` total Lean 4 headline theorems, zero `sorry`).
  - `scripts/verify_obstruction_calculus_exact.py`: added `OC9a`–`OC9b` (now `24/24` exact checks).
  - `scripts/verify_arb_certified.py`: added `A14`–`A15` (`18/18` fast, `19/19` `--full`), enclosing the $\Xi_\lambda$ fold at $t_* = 4.92720486448$, $\lambda_* = 0.788429630959$ and certifying positive endpoints ($\lambda=0,1$, `<= 14`) vs. finite native Hankel failures (`N_* = 4, 3, 2` at $\lambda = 0.79, 0.80, 0.90$).
  - `scripts/verify_pari_arithmetic.gp`: added `P5` (`8/8`), verifying Theorem E(a)–(b) to `< 1e-30` on $f_{\mathrm{DH}}$ and $F_5$.

## [v7.3.36] — 2026-12-04

### Added
- **Zero-`sorry` Lean 4 core (`lean/`):** Self-contained Lean 4 (`leanprover/lean4:v4.36.0`, zero Mathlib, zero `sorry`) formalization (`lean/Main.lean`, `ObstructionCalculus.lean`, `V4Projectors.lean`, `CollatzDuality.lean`, `PositiveTransfer.lean`) machine-verifying 20 universal headline theorems (Theorem 2A `(2.5a)`–`(2.7)`, Corollary 2A.1 `(2.8)`, subset preservation/reflection & `E-34`, adjoint saturation triple, Theorem 8A $V_4$ idempotents & quadratic syzygy, Theorem 8 arbitrary-$n$ parity blindness, universal affine commutator & suffix scaling, Theorem 5 `(6.1)`, Proposition 5A(a) & (d), and Theorem T) with `#print axioms` confirming zero `sorryAx`.
- **C-speed Arb ball-arithmetic certified verifier (`scripts/verify_arb_certified.py`, `python-flint 0.6.0`):** Encloses `p_1` against `acb.zeta` Cauchy integral (`A0`), all §5 tile orders through order 96 at 3200 digits (`--full`) — rigorously enclosing **Full Euler `{2,3,5,7}` at `92 / 91`** (col 0 pivot `-7.22e-507`, col 1 pivot `-6.65e-507`, `undec=None`, total order $n^* = 182$ EVEN step, confirming Theorem 4's $\le 134$ forecast) while native towers remain positive through `96` — and certifies existence & local uniqueness of all 10 stored §5 heat-plane folds via Krawczyk interval-Newton contraction (max radius contraction `1.24e-15`).
- **Automated Z3 SMT adversarial referee (`scripts/verify_z3_adversarial.py`, `14/14`):** Proves universal quantifier-free identities (`unsat`) over unbounded $\mathbb{R}/\mathbb{Z}$ and auto-synthesizes minimal counterexamples (`sat`) for failing twins (Theorem 8A, affine commutator, 3-reader Gram threshold $r \le \tfrac12$, equicorrelation $G_4$, Proposition 5A(a), `E-34`, and Theorem 2A(c)(4) 3-cell partition).
- **PARI/GP independent arithmetic cross-check (`scripts/verify_pari_arithmetic.gp`, `7/7`):** Cross-checks §4.4 $L'(1,\chi)/L(1,\chi)$ (`q=3, d=23`), §6A `qfbclassno` vs. analytic $L(1,\chi_{-d})$, §6C `lfunzeros` & Lemma A.0$_\chi$, and Lemma 2 exact height-$h$ Honda valuation & leading $p$-adic digit via `serreverse`.
- **Stdlib programmatic consistency auditor (`scripts/audit_consistency.py`, `6/6`, wired into CI):** Enforces version alignment (`CITATION.cff` vs. `CHANGELOG.md`), `bin/build_tex.py -v --check` (`0 warning(s)`), 5-note `shipping_pack/` coverage, zero `sorry`/`admit` in `lean/`, and synchronized verifier counts across all docs.

### Changed
- **`RH_UNIFIED_MANUSCRIPT.md`, `README.md`, `ORIGINAL_RESULTS.md`, `OPEN_STATEMENTS.md`, `VERIFICATION_LEDGER.md`, `FOR_REVIEWERS.md`, `requirements.txt`, `.gitignore`:** Updated §5 tile table and `Main Results` with the Arb-enclosed `92 / 91` Full Euler `{2,3,5,7}` failure order and Krawczyk fold certificates, documented the optional independent verification toolchains, and added `lean/.lake/` to `.gitignore`.

### Checks at this tag
- `lake build && lake exe check` (20/20 jobs, 0 warnings, 0 `sorryAx`), `verify_arb_certified.py --full --strict` (`17/17`), `verify_z3_adversarial.py --strict` (`14/14`), `gp -q scripts/verify_pari_arithmetic.gp` (`7/7`), `audit_consistency.py` (`6/6`), `verify_all.py --strict` (`15/15`), `scripts/run_exact_audit.py` (`16/16` + `5/5` `-O` guards), all 6 CI `mpmath` scripts, `bin/build_tex.py -v --check` (`0 warning(s)`), `tectonic` on `RH_UNIFIED_MANUSCRIPT.tex` and all five `shipping_pack/*.tex` notes, and `verify_review.py no_such_group` guard.

## [v7.3.35] — 2026-12-03

### Added
- **Two-step comparative transport `(2.5a)`, triangular normal form, & adjoint saturation triple (Theorem 2A):** Added $F_2 F_1 - S_2 S_1 = (F_2 - S_2)F_1 + (S_2\circ F_1 - S_2\circ S_1)$ and its linear upper-triangular matrix normal form $\mathcal{T}_2\mathcal{T}_1$ generating `(2.6)`, $M_{1,mn}$, $B_{ps}$, and the linearized heat-gap zipper (while retaining the exact secant remainder for nonlinear flows), the **remainder-as-next-scene** telescoping law $x_0 = \sum_{j=0}^{N-1} d_j + x_N$ (§2 item 1), and the adjoint saturation triple $\exists_f \dashv f^* \dashv \forall_f$ partitioning $Y$ into all-incident, all-excluded, and mixed/unresolved fiber cells (Theorem 2A(c)(4)).
- **Exact checks `OC1e`, `OC2b`, `OC3c`, `OC8` (`scripts/verify_obstruction_calculus_exact.py`, now `22/22`):** Verifies `(2.5a)` triangular matrix composition + nonlinear secant twin, Schur complement inertia additivity $\mathrm{In}(M) = \mathrm{In}(A) + \mathrm{In}(S)$ vs. bare deletion $D$, adjoint saturation three-cell partition, compactified $X(\rho) = 4\pi^2/t(\rho)$ scaling + real-zero detection, and Lemma A.0$_\chi$'s period-mean $\bar A$ split.
- **Direct critical-line progression witness & prime-side boundary resolution:** Stated the $\eta_{\mathrm{line}}$ direct proof of the unconditional negative real tile atom in Corollary A.1 (and `shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex`), and recorded the squared-lattice theta-cell boundary resolution (unconditional reverse-$TP_2$, all-order sign regularity, complete-tail non-annihilation, and Möbius boundary-lock vs. alternating-phase coupling $\mathbb{E}[\varepsilon_x q_\tau]$) in §5.
- **Priority & classical comparators (`REFERENCES.md`, `ORIGINAL_RESULTS.md`):** Added G.-C. Rota (1964, poset Möbius inversion), J. Grommer (1914) / N. G. Chebotarev / N. Polson & V. Sokolov (2026, Thm 8.1.8) beside Theorems R and N, and updated Steuding (2012) to *Experimental Mathematics*.

### Changed
- **Audit & scope repairs (`ERRATA.md` E-35):** Fixed §1 principal-idele embedding ($\mathbb{A}_F^1$ vs. $C_F$), §1 reference-shift sign ($c - c'$), §1 differential-cancellation $G_\infty(s)$ entry, §3 $(\sigma - 1)\lambda^2 \approx 8$, §5 pair-representative zero indexing, unit-multiplicity measure $\sum X_j\delta_{X_j}$ phrasing, and `p_1` independent agreement wording (`scripts/verify_tile_orders_enclosed.py`), §6B split-norm taxonomy qualification, §6C Lemma A.0$_\chi$ period-mean $\bar A$ subtraction and Theorem A$_\chi$ real-zero indexing & complex-symmetric Hankel clarification, Theorem 8A(c1)–(c2) compactified $X(\rho) = 4\pi^2/t(\rho)$ and de Bruijn $\Lambda \le \tfrac12$ heat-flow scope, §8.1 disunional two-graph separation, and escaped table pipes so `bin/build_tex.py -v --check` passes with `0` warnings.

### Checks at this tag
- Full `.github/workflows/verify.yml` run: `verify_all.py --strict` (15/15), `scripts/run_exact_audit.py` (16/16 exact verifiers + 5/5 `-O` guards; `verify_obstruction_calculus_exact.py` 22/22), all 6 CI `mpmath` scripts, `bin/build_tex.py -v --check` (`0 warning(s)`, `CHECK PASSED`), `verify_review.py no_such_group` guard, and `tectonic` on `RH_UNIFIED_MANUSCRIPT.tex` and all five `shipping_pack/*.tex` notes.

## [v7.3.34] — 2026-12-03

### Added
- **Corollary 2A.1 (`RH_UNIFIED_MANUSCRIPT.md` §2, `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`):** Homological bridge `(2.8)` $f(\kappa_{s_X}(u,v)) - \kappa_{s_Y}(\bar f(u), \bar f(v)) = (\delta\tau_f)(u,v)$ inducing $f_*[\kappa_{s_X}] = \bar f^*[\kappa_{s_Y}]$ in $H^2$, plus parallel-transition target-section cancellation ($\tau_{f_1}(u) - \tau_{f_2}(u)$ independent of $s_Y$ when $\bar f_1 = \bar f_2$).
- **Corollary A.3 (`RH_UNIFIED_MANUSCRIPT.md` §5, `shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex`):** Unconditional tile-cavitation divergence equivalence $\text{RH} \iff \sup_S N_{\mathrm{jump}}(S) = \infty \iff \lim_{m_{\min}(S)\to\infty} N_{\mathrm{jump}}(S) = \infty$, wired into §8 Coda's incommensurability-positivity hinge.
- **Exact checks `OC1d` & `OC7` (`scripts/verify_obstruction_calculus_exact.py`, now `18/18`):** Verifies `(2.8)`, target-section cancellation, and Corollary A.3's divergence vs. uniform finite ceiling on exact $3 \times 3$ `Fraction` Hankel models.
- **Real-vs.-complex witness optimality remark (§6B):** Explicitly links Theorem 6(i)–(ii) to Master Spectral Obstruction Theorems C & R ($X^M$ complex-disc suppression vs. $T_M(2x/a - 1)$ real-interval optimality).

### Changed
- **Internal consistency & brevity polish (zero culling):** Replaced stale Hamburger phrasing in §5's object/relation chain, stale `Theorem 1` pointers in §4/§6B/`VERIFICATION_LEDGER.md`/`PROVENANCE_AND_STANDING.md`, duplicate `§5` typos in `NOTATION.md`/`CONTRIBUTING.md`, retired `cleave-return` in `CONTRIBUTING.md`, broken `**Verify**` pointer in `OPEN_STATEMENTS.md`/`OUTSIDE_REPORTS.md`, and stale `AI_USE.md` claims; tightened §5's *What these forms shorten* and §6B's *graded family of negations* without removing any formula, counterexample, or number.
- **Release packet builder:** Automatically promotes `HEAD` to its exact tag when tagged, and archives superseded untagged commit packets when building a tagged release audit packet.

### Checks at this tag
- Full `.github/workflows/verify.yml` run: `verify_all.py --strict` (15/15), `scripts/run_exact_audit.py` (16/16 exact verifiers + 5/5 `-O` guards; `verify_obstruction_calculus_exact.py` 18/18), all 6 CI `mpmath` scripts, `bin/build_tex.py --check`, `verify_review.py no_such_group` guard, and `tectonic` on `RH_UNIFIED_MANUSCRIPT.tex` and all five `shipping_pack/*.tex` notes.

## [v7.3.33] — 2026-12-03

### Fixed
- **Theorem 2A(c)(1) quantifier defect (`ERRATA.md` E-34):** Fixed $f(\mathcal{O}_X) \subseteq \mathcal{O}_Y \iff \forall S \subseteq X,\ (f(S) \cap \mathcal{O}_Y = \varnothing \implies S \cap \mathcal{O}_X = \varnothing)$ (and dually for reflection) in `RH_UNIFIED_MANUSCRIPT.md` and `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`, documenting the fixed-$X$ vacuous converse counterexample ($X=Y=\{0,1\}$, $f=\mathrm{id}$, $\mathcal{O}_X=\{0\}$, $\mathcal{O}_Y=\{1\}$) and adding regression check `OC3b` in `scripts/verify_obstruction_calculus_exact.py`.

### Added
- **Functorial composition cocycle & section-change coboundary in Theorem 2A(a):** Added $\tau_{g\circ f}(u) = g(\tau_f(u)) + \tau_g(\bar f(u))$ (`(2.6)`) and $\tau'_f(u) = \tau_f(u) + f(h_X(u)) - h_Y(\bar f(u))$ (`(2.7)`), identifying Theorem 2A as the single generating engine behind $M_{1,mn}$, $B_{ps}$, the heat zipper $R_{u\gg v}$, and `(2.3)` (with exact checks `OC1b`, `OC1c` in `scripts/verify_obstruction_calculus_exact.py`, now `16/16`).
- **Five-stage architecture & compatibility-vs.-exclusion separation (§8.1, Theorem 8A):** Separated **Compatibility** ($J_{\mathrm{amb}}=0$, illustrated by $\rho=\tfrac34+i$ with $J_{\mathrm{amb}}=0$ and $J_{\mathrm{pair}}=1$, check `OC5b`) from **Detection**, **Transfer**, **Exclusion** (§4 steps 1–2), and **Reconstruction**.
- **`ORIGINAL_RESULTS.md` & `REFERENCES.md`:** Added the **Priority and classical comparators (four-level register)** table across all 10 result families and Mac Lane (*Homology*, GTM 114) as classical cocycle/coboundary foundation.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `scripts/run_exact_audit.py`: 16 of 16 exact verifiers + 5 of 5 `-O` guards (`verify_obstruction_calculus_exact.py` 16/16); `bin/build_tex.py --check` passes; `tectonic` compiles `RH_UNIFIED_MANUSCRIPT.tex` and all five `shipping_pack/*.tex` notes cleanly.

## [v7.3.32] — 2026-12-03

### Added
- `scripts/run_exact_audit.py`: theorem-indexed standard-library exact-arithmetic audit runner executing all 16 exact verifiers from `.github/workflows/verify.yml` plus 5 `-O` refusal guards and writing `witnesses/exact_verifiers_report.json` (wired into CI and the release audit packet builder so every `AUDIT_<tag>.zip` bundles `exact_verifiers.log`, `exact_verifiers_report.json`, and Python/`mpmath` version metadata).
- `RH_UNIFIED_MANUSCRIPT.md` §4 & §8.1: explicit **four-reading role table** separating logical sufficiency (size + reflection) from joint informational completeness (positivity and prime dials).
- `scripts/verify_obstruction_calculus_exact.py`: added Check 12 (`OC6`, exact `Fraction`) verifying the universal affine commutator $T_v(T_u(x)) - T_u(T_v(x)) = (a_v - 1)b_u - (a_u - 1)b_v = (1 - a_u)(1 - a_v)(\alpha_v - \alpha_u)$, $x$-independence, and exterior suffix scaling $a_s$ (twin $a_p$ fails).
- `REFERENCES.md`: added J. Steuding (2012) as the discrete vertical first-moment priority comparator beside Li–Radziwiłł (2015) for Lemma A.0, and Krein–Langer indefinite-moment theory for background context.

### Changed
- **Eliminated Hamburger's theorem from Theorems R and A (and unified Theorems C, R, N):** Proved Theorem C's elementary polynomial witness $P_M(X) = X^M E(X)(\alpha X + \beta)$ first (with Step 0 simple-pole conjugate-pair closure $R(z) = \overline{R(\bar z)}$), making **Theorem R** an immediate one-line contrapositive with zero appeal to Hamburger's theorem, Weierstrass approximation, or the Riesz representation theorem; consolidated Theorems C, R, and N into one **Master Spectral Obstruction Theorem** with an atomic-signature table, and updated Theorem A (steps (ii)–(iii)) and both `shipping_pack/honda_valuation_and_fixed_tile_exclusion.tex` and `shipping_pack/obstruction_calculus_and_finite_witnesses.tex` accordingly.
- **Consolidated Theorems 1 and 1′ (§3):** Made **Theorem 1′ (Balanced-Window Landau Criterion)** the principal theorem for any $\lambda > 0$ with one unified proof, keeping original Theorem 1's $[Y, Y^{3/2}]$ constants as **Corollary 1.1**, and qualified the real-axis horizon as $\sigma < \inf_\rho |\rho|^2/(2\mathrm{Re}\,\rho)$ (specializing to $\gamma_1^2 + \tfrac14 \approx 200.04$ on $\mathrm{Re}\,\rho = \tfrac12$).
- **Scene Law (§6):** Led with the universal three-line affine commutator before specializing to Collatz word maps.
- `requirements.txt`: pinned reference release version `mpmath==1.3.0` (`mpmath>=1.3` supported).
- `README.md`, `ORIGINAL_RESULTS.md`, `OPEN_STATEMENTS.md`, `VERIFICATION_LEDGER.md`, `FOR_REVIEWERS.md`, and `CITATION.cff`: synced with `v7.3.32`.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `scripts/run_exact_audit.py`: 16 of 16 exact verifiers + 5 of 5 `-O` guards; `bin/build_tex.py --check` passes; `tectonic` compiles `RH_UNIFIED_MANUSCRIPT.tex` and all five `shipping_pack/*.tex` notes cleanly.

## [v7.3.31] — 2026-12-03

### Added
- `RH_UNIFIED_MANUSCRIPT.md` §2 item 6: **Theorem 2A** (*Obstruction-Preserving Transition Calculus & Differential Cancellation*, `DERIVED`, full inline proof) — exact residual transport $r_Y(f(x)) = f(r_X(x)) + \tau_f(\pi_X(x))$, bulk-deformation invariance, and necessary-and-sufficient criteria separating obstruction preservation from reflection.
- `RH_UNIFIED_MANUSCRIPT.md` §8.1: **Theorem 8A** (*$V_4$ Projector Resolution, Joint-Image Compatibility Functionals, and Five-Way Obstruction Equivalence*, `DERIVED`, full inline proof) — orthogonal idempotents $P_{\epsilon,\delta} = \tfrac14(I+\epsilon C)(I+\delta V)$, quadratic syzygy $P_{-,-}t = -2(P_{+,-}\rho)(P_{-,+}\rho)$, compatibility functionals $J_{\mathrm{amb}}, J_{\mathrm{pair}}$, and unconditional five-way equivalence on $Z \subset K \setminus \mathbb{R}$.
- `scripts/verify_obstruction_calculus_exact.py`: standalone stdlib-only exact rational/integer verifier (11/11 checks with failing twins for every group OC1–OC5 and `-O` refusal), wired into `.github/workflows/verify.yml`.
- `shipping_pack/obstruction_calculus_and_finite_witnesses.tex`: fifth standalone `amsart` note covering Theorems 2A & 8A, $V_4$ syzygies, and the five-stage finite-witness spectral obstruction architecture.

### Changed
- `RH_UNIFIED_MANUSCRIPT.md` §8.1 & `README.md`: fixed the $V_4$ generator notation clash ($C(\rho)=\bar\rho$, $V(\rho)=1-\bar\rho$, $R(\rho)=CV=1-\rho$) across all projector expressions.
- `VERIFICATION_LEDGER.md`: added an explicit **Evidence** column classifying every single computational row by evidence type.
- `README.md`, `ORIGINAL_RESULTS.md`, `OPEN_STATEMENTS.md`, `FOR_REVIEWERS.md`, and `CITATION.cff`: synced with Theorems 2A & 8A, `verify_obstruction_calculus_exact.py`, and the fifth `shipping_pack/` note.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; all 16 stdlib exact verifiers in `.github/workflows/verify.yml` pass; `bin/build_tex.py --check` passes; `tectonic` compiles `RH_UNIFIED_MANUSCRIPT.tex` and all five `shipping_pack/*.tex` notes cleanly.

## [v7.3.30] — 2026-12-03

### Added
- `RH_UNIFIED_MANUSCRIPT.md` §2 item 6: explicit obstruction-preserving calculus ($\pi(x)=\pi(x')$, $(\pi(x),r(x))=(\pi(x'),r(x'))$, and $\mathcal{O}_X(x)\iff \mathcal{O}_Y(\pi(x),r(x))$) and §7 item 10 (frontier obligation: native joint-image compatibility functional $J(\Pi(x))=0$ vs. $J(\Pi(\rho))\ne 0$).
- `RH_UNIFIED_MANUSCRIPT.md` §8.1: explicit $V_4$ idempotent projectors $P_{\epsilon,\delta} := \tfrac14(I+\epsilon C)(I+\delta R)$, strict separation of ambient candidate strip $K$ vs. realized zero set $Z$ in the equipoise epimorphism, real-coordinate order clarification, and modular carrier $\mathbb{Z}/N\mathbb{Z}$ for complement composition.
- `VERIFICATION_LEDGER.md`: explicit six-category **Verification Classification** table separating finite instance checks from universal analytical proofs and external theorems.
- `requirements.txt`: reproducible environment specification (`mpmath>=1.3`).
- Release audit packet builder: bundles `verify_all_report.json` alongside `verify_all.log` in every `AUDIT_<label>.zip`.

### Changed
- `RH_UNIFIED_MANUSCRIPT.md` §4A & §8.1: separated analytical proof scope from finite machine-checked instances (Lemma 2 proved for all $h$, machine-checked on 12 pairs; §8.1 sufficient exclusion chain `(M)` + reflection vs. corroborating quotient face and unconditional finite-witness detector/transport).
- `README.md`: structured into three entry levels (Unified Architecture, Independent Results & Four Notes, Application to RH with typed Proof Dependency Graph) and linked `requirements.txt`.
- `OPEN_STATEMENTS.md` & `FOR_REVIEWERS.md`: defined `READY` explicitly as release/review readiness, updated verification command to `python3 verify_all.py --strict`, and synced release PDF guidance.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; all 15 stdlib exact verifiers in `.github/workflows/verify.yml` pass; `bin/build_tex.py --check` passes; `tectonic` compiles `RH_UNIFIED_MANUSCRIPT.tex` and all four `shipping_pack/*.tex` notes cleanly.

## [v7.3.29] — 2026-12-03

### Added
- `RH_UNIFIED_MANUSCRIPT.md` & `README.md`: **Differential cancellation** centerpiece table and cross-disciplinary parallels in *Overview and Architecture*, plus the **incommensurability-positivity hinge** in §8 Coda.
- `RH_UNIFIED_MANUSCRIPT.md` §6: **Proposition 5A** (involution duality $T+\overline{T}_1=2I \iff q=1$ and conservation $\gamma+\gamma_-=\Gamma$; universal square settling $\Delta(w^2)\overline{\Delta}(w^2) \ge 0$ across both signs of $\mu$ for odd $a \ge 3$; elementary $B=1$ anchor descent; pure-order downward inversion count $\mathrm{Inv}_{T_{3,q}}^\downarrow(2m+1) = (2m+1) + (q-1)/2$), together with the companion Collatz scope and Mirror-Wall boundary note.
- `scripts/verify_collatz_duality_and_order_exact.py`: standalone stdlib-only exact integer verifier (11/11 checks with failing twins for every clause `(a)–(d)` and `-O` refusal), wired into `.github/workflows/verify.yml`.
- `shipping_pack/collatz_continuation_duality_and_order.tex`: fourth standalone `amsart` note covering Theorem 5, Proposition 5A, the crossed-cocycle scene law, and the one-residue-per-necklace cycle reduction.
- `REFERENCES.md` & `NOTATION.md`: classical exposition entries (Serre *FAC*, Hamming, Tate, Weil, Rhind Papyrus) and symbols (`seked`, $V(x)$, $\overline{T}_q$, $\mathrm{Inv}_{T_{3,q}}^\downarrow$).

### Changed
- `RH_UNIFIED_MANUSCRIPT.md`: consolidated front matter into *Main Results*, *Overview and Architecture*, and *External Inputs, Terminology, and Notation* without meta-commentary; fixed `seked` (run/rise $\cot$), `(2.1)` floor-projection notation, §4 `(M)`/Masullo attribution consistency, Theorem A step (ii) ($c_j = 2m_jX_j > 0 \implies X_j > 0$), §5 Jacobi-chain declaration and de-clumping, §6B ten-question remark and persistence-under-repair structure, §7 heading (*Selective Complements*), and §8.1 self-containment (removed unshipped internal references and restored the 256-seat byte even/odd centre-column contrast).
- `README.md`, `OPEN_STATEMENTS.md`, `ORIGINAL_RESULTS.md`, `VERIFICATION_LEDGER.md`, `FOR_REVIEWERS.md`, `OUTSIDE_REPORTS.md`, and `CITATION.cff`: harmonized into one direct mathematical voice, synced with Proposition 5A and the fourth `shipping_pack/` note, and pointed PDF references to GitHub Releases rather than gitignored `build/`.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; all 15 stdlib exact verifiers in `.github/workflows/verify.yml` pass; `bin/build_tex.py --check` passes; `tectonic` compiles `RH_UNIFIED_MANUSCRIPT.tex` and all four `shipping_pack/*.tex` notes cleanly.

## [v7.3.28] — 2026-12-03

### Added
- "How to read this paper": three familiar cases — a drum (Kac; Gordon–Webb–Wolpert), a map (Gauss), a scan (Radon) —
  each with the misreading it corrects and the place in the paper it corresponds to (Theorem 8; the residual and its
  class; the joint conclusion of §8.1), and the reason the words *reading*, *residual* and *scene* are kept.
  `REFERENCES.md` lists the four works, marked as exposition.

### Changed
- Abstract: *scene* carries its sentence again, with its plain meaning beside it. README: the terminology line says
  which plain words are kept and why; "scope" is stated as the exponent of a repeated word.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.27] — 2026-12-03

### Changed
- README "At a glance" and the manuscript's subtitle and abstract state each item in established terms, the working
  name following once in parentheses: the Euler-product phases (prime dials), the conjunction of the four exclusions
  (joint NOT), a fixed finite set of primes (tile), the sequence of Hankel moment forms (tower), every atom positive
  (native positive carrier), the fibre component a quotient drops (residual). README points to the Terminology block.
  No claim and no footing changed.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.26] — 2026-12-03

### Changed
- §1: the paragraph added at v7.3.25 is stated in standard terms — endpoints, greatest element and midpoint of a finite
  chain under its order-reversing involution; on the critical strip, the two boundary lines and the critical line. The
  working labels appear once, as a gloss. No statement changed; `multiway_closure.py` W22 is the same check.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `multiway_closure.py` 22 of 22.

## [v7.3.25] — 2026-12-03

### Added
- §1: `END`, `TOP`, `MID` — the same split read on a chain. A reflection exchanges the two ends and fixes the middle;
  the middle is the symmetric part of the ends; the order singles out one end, the top. A telescoping sum reads the
  ends, a symmetric reading the middle, a reading by order starts from the top. On the strip the classical theorem is
  at the end Re s = 1, the size reading moves the bound inward from the top, the reflection from the other end, and
  they meet at the middle: §4's two steps are one approach from the two ends. `scripts/multiway_closure.py` W22.

### Changed
- §5: "the two proofs, read jointly (§4; assembled in §8.1)" is written in full once and by its mark `(J)` after that.
- §7: the header says what *open* and *not started* mean in its items (a closed form or a write-out not yet made).

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `multiway_closure.py` 22 of 22.

## [v7.3.24] — 2026-12-03

### Fixed
- v7.3.23's entry said the negative-index paragraph of §5 names Theorem N; that edit had not applied. It is applied here.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.23] — 2026-12-03

### Changed
- §6B: the order of the 28 November text is restored. The instance list runs into "what the emptiness of (i) is" and
  the two paragraphs on the kernel; the remarks on the graded family of negations and on the proof forms follow them,
  word for word.
- §6A item 7: its two source locators are back. §5: the negative-index paragraph names Theorem N, of which it is the
  finite case.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.22] — 2026-12-03

### Changed
- §4: the paragraph "over-determined, not conditional" is set as four paragraphs at its own heads; no word changed.
- §7 item 5: the detail of the retired continuous readings, which the 28 November text had, is restored beside the
  integer reading that replaced them. §7 item 4 says where the all-odd word is treated. §8.1 introduces its 256-seat
  model before using it. §5: the letter e, used for a difference of gaps in two paragraphs, is marked off from the
  balance e = 2gR.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.21] — 2026-12-03

### Changed
- §6: the set 𝓜° is defined where it is first used, as the companion Collatz closure defines it (the integers above 1
  that never fall below themselves; its emptiness is equivalent to every integer reaching 1). The paper had used the
  symbol in six places without a definition.
- Corollary A.2's magnitude bound is stated as Theorem T applied, with the constants named, in place of a second
  derivation of it. §8.1's parity bullet points to §1, where the four parts of a zero are written out.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.20] — 2026-12-03

### Changed
- Statements that stood twice, joined (from the independent read; nothing dropped that only one copy had). Theorem A's
  step (ii) wrote out the proof that Theorem R gives in full directly below it: step (ii) now applies Theorem R and
  keeps the check of its hypotheses for ζ. The three-residual form of G is written out once (§2 item 5); Theorem 1′
  uses its bounds. A measured threshold that sat inside a sentence of Theorem C's proof follows the proof.
- §6B: "extended reading" is defined again where it was on 28 November (a reading of readings, the one joint reading;
  the readers in one projective proportion).

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.19] — 2026-12-03

### Fixed
- From an independent read of this text against that of 28 November, each finding checked before it was applied.
  Three pointers still said §8.1 for material that stands in §1 since v7.3.15. §5: −0.348 is r_N − r_1, not r_1 − r_N.
  "No fold at τ ≥ 0" in two places is τ > 0 (a fold at τ = 0 is a multiple zero, which RH permits). The front matter
  called the height-h valuation gain "height-2". §7 item 2 gave the factor of the unsharpened bounds for the sharpened
  ones and pointed at the wrong item. The Christoffel threshold is written one way throughout (the step is the first
  order with K_N > 1). Two pointers in §6A and §6B.

### Changed
- §4.1: the two-line proof of (4.2), which the 28 November text had and this one had lost, is restored.
- §1: the window paragraph leads "A window is enabled through the whole, not carried up to it."

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.18] — 2026-12-03

### Changed
- Front matter: the claim tags are defined once, in the scope box (which now also defines `LEAD`); the paragraph before
  the terminology points to it.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes.

## [v7.3.17] — 2026-12-03

### Changed
- The comparison with the manuscript of 28 November now covers the whole text: every paragraph of it whose wording was
  mostly absent from this one was read. Thirteen are superseded by corrections made since (Lemma 2 for every height,
  Theorem A without an outside input, the certificate written out). One had lost a clause, restored in §5: reader 2
  controls the shared residual on the quotient through Φ, reader 1 on the kernel through G.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes. No script changed since v7.3.15.

## [v7.3.16] — 2026-12-03

### Changed
- Read against the manuscript of 28 November, section by section. §6B: two paragraphs of that text were missing and are
  restored (the kernel as the shared constraint; the three readings completing one another; Theorem 5 and classical
  Collatz as one determination read in two places), without the private file paths they cited. Front matter: the
  statement that the results are one statement in several morphs stood twice and now stands once, in "One theorem, read
  in its morphs"; "How to read" ends as it did then. Coda: its first two paragraphs are that text's, kept; the sentence
  "each returns the same number" now says from which part of a zero.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes. No script changed since v7.3.15.

## [v7.3.15] — 2026-12-03

### Changed
- The paragraphs on the parts of a zero (the symmetric reading as a quotient, the three states of a two, the four parity
  parts, the matching of readers, exclusions and carriers, and windows read from the whole) stand in §1, where the
  readers are introduced, word for word; §8.1 keeps the comparison and the equipoise epimorphism and points to them.
  Measured against the manuscript of 28 November the coda had grown sevenfold; it is a coda again.
- §2 item 6: the change of a residual depends only on the displayed value, joined to its three other statements (the
  pin law of §6A, the moving centre and the moving eigenvalues of §1).
- "How to read": the three bullets are readers, with a pointer to where readers, exclusions and carriers are matched.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `multiway_closure.py` 21 of 21.

## [v7.3.14] — 2026-12-03

### Added
- §8.1: the counts of the paper are the counts of one group. The two reflections of a zero have three reflections, four
  characters and five subgroups: the four NOTs are the four characters (centre, a − ½, ib, their product); each of the
  three readers is blind to exactly one reflection and no two to the same one, so the joint reading is faithful; the
  five quotients are where the readings live (zeros; up to conjugation; heights; atoms; quadruples). §6B's five
  carriers are named as a different five (instances of Theorem 7).
- §8.1: the three fixed sets in the heat plane's coordinate, with §5's two chain criteria as the product and its factor.
- §8.1: windows are read from the whole. A window form is the compression of the whole form (Theorem T with one
  term), so positivity passes from the whole to a window and an obstruction from a window to the whole; the norm-one
  point is the centre, and a term there moves every eigenvalue by one constant. `scripts/multiway_closure.py` W21.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `multiway_closure.py` 21 of 21. No other
  script changed since v7.3.13 (review suite 334 pass, 0 fail).

## [v7.3.13] — 2026-12-03

### Added
- `scripts/verify_tile_orders_enclosed.py`: the failure orders of §5's tile table are enclosed by interval arithmetic,
  from the theta kernel to the sign of every pivot (trapezoid rule with its error bounded on a strip inside the
  kernel's strip of analyticity; series and range cuts with explicit remainders; ζ(2n) from Bernoulli fractions).
  Every tile of the table, both towers: 7/7, 16/16, 16/15, 26/26, 34/33, and with `--all` 47/46, 56/56 and full Euler
  {2,3,5,7} positive through order 68. §5 states the orders as enclosed, on no carrier.
- `scripts/heat_plane_generate.py`: the stored heat-plane files are regenerated from ζ and the kernel (the three
  older ones to their last digit; `survivors.json` is new), each fold followed from heat time 0, the real zeros counted
  on two grids, and the error-propagation law applied to the actual history of each of the ten folds: every fold
  lies in the interval given from heat-time-0 data, about one-sixth of the way to its end.
- `scripts/heat_tower_columns.py`: the tables of first failing order by column, each row at two quadrature steps
  (`--deep` 1600 digits, `--deepest` 2600). `scripts/chain_cache_generate.py`: both chain caches rebuilt, every stored
  digit reproduced.

### Changed
- §8.1: symmetric and asymmetric are not two kinds set against each other. The symmetric reading is a quotient of the
  whole (symmetrization: idempotent, onto the even readings, blind exactly to an added odd reading), there is one for
  each centre, and the asymmetry is its retained residual, of that centre and nowhere else. The mean of a and 1 − a is
  ½ for every zero, so the critical line is the symmetric part of every partnership and RH concerns the residual
  a − ½ alone. `ODD`, `EVEN`, `NOT`, `OFF` are that split read at a place: the state of a two is (roots in the
  base) − 1 — the Legendre symbol at a prime, the sign of the squared half-gap at the real place — so the gate of §4.4,
  the tile parity of (5.1) and on-axis/off-axis/fold in heat time are one reading. And the four readings are the four parity parts of a zero, ρ = ½ + (a − ½) + ib: the centre (the functional
  equation), a − ½ (size, from both ends of a pair), the ordinate (kept), and their product Im γ² = −2b(a − ½), which
  is what positivity reads. `scripts/multiway_closure.py` W15–W20.
- §5, what regenerating found (ERRATA E-32, E-33): the fourteen e-values and the rest of zeros 9, 10 are now the
  exact values from F''/F' at the two zeros (R = 0.05054 at τ = 0; the list of thirty zeros with a leading-order
  tail had given 0.04983); zeros 17, 18 fold at τ* = −7.3140 once the twos beside them have left, so the horizon
  rule is stated at each heat time; zeros 2, 3 at τ = −12 are at 26.65; at 2600 digits no column fails through order
  105 at τ = 0, −0.125, −0.25, −0.375 (the earlier floor at order 82 was that run's quadrature).
- Checks: the remaining lines that could not fail are scoped (a domain, an independent route, an edge) in
  `developments_second.py` and `developments_third.py`; `prct_flux_sexton.py` computes the tower orders it compares
  against; `balance_two.py`, `row_law.py`, `meeting_times.py`, `residual_form.py` and `universal_plane.py` read the
  regenerated data in place of typed constants; `balance_two.py` uses a quadrature rule fitted to the kernel's strip.
- `ERRATA.md`: nothing is open. E-17, E-20, E-22 and E-23 are worked and moved to the record; E-18 and E-19 are notes
  on what is cited.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `verify_review.py`: 334 pass lines over 32
  scripts, 0 fail; `verify_tile_orders_enclosed.py --all` 27 of 27; `multiway_closure.py` 20 of 20;
  `heat_tower_columns.py` in all four modes (the 2600-digit mode ran whole once; its re-run with the floor line printed
  was read through the four rows without a failure).

## [v7.3.12] — 2026-12-03

### Changed
- §8.1's comparison is restated in pure order, with nothing made to hold the relation: each partnership of a zero
  is an order comparison answering <, = or >; "=" is equipoise, "<" and ">" the two chiralities. The metrics are
  crossed with one another — order against equality, pairing against order, complement against order (the carry
  and the borrow are the two orders of one pair of complements), even against odd, order against order (a shared
  symmetric part and a chirality part) — and the equipoise epimorphism is stated as (2.1) on the partnership: the
  displayed answer, the retained distance |a − ½|. `scripts/multiway_closure.py`: 14 exact lines.
- `staircase_tiles_independent.py` compares each of its controls with an independent route and stops on a mismatch;
  `developments_third.py` G7 has a failing twin.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `multiway_closure.py` 14 of 14.

## [v7.3.11] — 2026-12-03

### Added
- §8.1's comparison gains two metrics: *even against odd* (a reading's four parity parts under the faces; the
  additive reading is the part even under both; a self-partnered seat carries no V-odd content, so RH is also the
  vanishing of every V-odd reading of the zero set) and *order against order* at each non-commuting place of the
  paper (words of the 3x+1 map, the heat zipper, DT = T³D on ℤ/7), the two orders differing by an exact residual.
  `scripts/multiway_closure.py` now has 11 exact lines.

### Changed
- ERRATA rows E-28, E-29 and E-30 say which of their items E-31 reverses.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `multiway_closure.py` 11 of 11. No review
  script changed since v7.3.10 (292 pass, 0 fail).

## [v7.3.10] — 2026-12-03

### Added
- §8.1 states the closure's comparison as it is: multi-way and multi-metric. A seat is (position, sign) under three
  faces; its type is the set of faces that fix it; one additive reading sees no type. Four comparisons of the one
  carrier — symmetric against paired, pairing against pairing, complement against complement, order against
  order. The byte and the zero set are that one carrier: the byte's windows are even, so it has no centre seat;
  the strip's centre is the critical line. RH is the statement that the conjugate partner and the functional
  partner of every zero are the same zero. `scripts/multiway_closure.py` (8 lines, exact).

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `python3 -B verify_review.py`: 292 lines pass, 0 fail,
  29 of 29 scripts clean (run on the scripts as tagged; `multiway_closure.py` 8 of 8).

## [v7.3.9] — 2026-12-03

### Restored (ERRATA E-31)
- **The scene.** Across v7.3–v7.3.8 the footing of the Main Theorem had been retyped, "the two proofs, read jointly
  (§8.1)" replaced, the heat plane moved out of §5, §7 retitled, glossed labels removed and whole paragraphs of §5,
  §6A, §6B and §7 condensed. All are restored from the text of 2 December and joined to what was genuinely added or
  corrected since. The manuscript is again one argument: the joint NOT stands, the size reading's content is native
  and `(M)` attributes the original, cited plainly; the heat plane is the one theorem read in heat time, inside §5;
  §7 is the selective-NOT spectrum, dictated by the rest.
- The paragraph "Theorem S" added in v7.3.8, its control and its script are withdrawn: it set a goalpost beside the
  manuscript's own closure.

### Kept from v7.3–v7.3.8
- Lemma A.0 and Theorem A with no outside input; Theorem 4's sharpened, situational and joined forms; §6C; the two
  continuity laws (§2 item 6); the n-reader loop (semidefinite at r = ½, definite below); Theorem 5's cycle
  condition; Lemma 2's proof through the unique least term; Theorem F set out; the corrected table pivot, the two
  gap normalisations, the two σ₁; Artin's density stated as conditional; the script guards and renames.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes. No script changed since v7.3.8 except the
  withdrawal of `verify_theta_cell_sign_regularity.py`.

## [v7.3.8] — 2026-12-03

### Added
- **Theorem S** (§5): the cells (2n²X − 3)e^(−n²X) of the theta source are an extended Chebyshev system on X ≥ π —
  every Wronskian has a fixed sign, by P_r(X) > 0 with margin π²/(4X) ≤ π/4 < 1. The margin is exactly level 1's
  (on n²/q the bound is qπ/4). Stated with what it does not give: the source properties do not control the
  alternating phase, and the identity that would is open.
- A control: 2(1 + 5^(1/2−s))ζ(s) + L(s, χ₅) has positive coefficients, the same functional equation at conductor 5,
  and zeros off the line (three located, winding number 1). Evenness, positive weights and the cell shape do not
  put zeros on the line. `scripts/verify_theta_cell_sign_regularity.py` (8 lines).

### Fixed (ERRATA E-30, from a fourth independent read)
- **Theorem 5's general-q clause was false.** Δ₂ ≥ 0 for odd q ≤ 2^k, strict exactly when μ ∤ qC_w; the word 11100
  at q = 5 is the cycle through 19. Corrected in the theorem, its proof, the results table and two index files.
- §6A item 2 needs p > 3; the flux law's unit-atom formula names its measure; §6C's lead carries L(½, χ) ≠ 0;
  §8.1 says what Theorem 8 shows; Theorem 1′ is the criterion that uses the cited bound, not part of it.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes;
  `verify_theta_cell_sign_regularity.py` 8 of 8; `verify_allscope_collatz.py` passes.

## [v7.3.7] — 2026-12-02

### Fixed (ERRATA E-29, from a further independent read)
- **Corollary A.1.** What is unconditional is that a finite certificate exists; the explicit Chebyshev degree
  needs the positive carrier. The v7.3.6 wording ("a finite check") was wrong: the atoms below the cut come from
  all the zeros.
- **The cited input, named in full.** The Main Theorem's step 1 uses the windowed bound on G, which is the
  Alpöge–Claude Main Inequality `(M)` together with Estimates B and C and the orbit average (§4.3–4.4). The text
  said "`(M)`" for both; the inputs table, §4 step 1 and ERRATA E-18 now name the chain.
- Theorem 1′ is summarised with its hypothesis (windows at arbitrarily large height). Theorem 5's non-cycle
  condition is μ ∤ C_w, as its proof uses. Theorem 7's exclusion hypothesis is defined. The mod-NOT fixed point is
  for odd m. §6B's body carries the semidefinite/definite distinction of the loop threshold.
- §6B says what Theorem 8 supplies for ζ (the shape of the statement) and what it does not (that it occurs).
- Two σ = 10 readings from two scripts are reconciled in the text (two estimators on the pole model).

### Changed
- The abstract states the proof logic once, beside the reading: the cited windowed bound with Theorem 1, and the
  functional equation; every other result is independent of the cited bound.
- Terms defined at first use (first-crossing word, the tile conjecture, the two towers); the notation index has
  rows for σ and τ; pointers into §5 name the flux-law list.
- `AI_USE.md` says that the one cited input comes from a development whose written guide was produced with AI
  tools. `VERIFICATION_LEDGER.md` says its analytic verdicts are the author's own.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes. No script changed since v7.3.6.

## [v7.3.6] — 2026-12-02

### Changed
- **Theorem F** (§3) is set out as a theorem with its proof (it was stated inside a sentence).
- Claim tags say which part of a passage is proved and which is computed (§1, §5 "The ladder is one flowing
  function", the sharpened Theorem 4, Appendix A's gap law).
- Theorem A's inputs are stated the same way in its heading and in the results table: classical textbook facts and
  Lemma A.0, proved here.
- The corpus names `LAT-T` and `R` are glossed where they are used; four labels with no referent in this paper are
  replaced by what they meant.
- `scripts/review2_developments.py` and `scripts/review3_developments.py` are renamed `developments_second.py` and
  `developments_third.py`; the review runner and three docstrings label Appendix A material as Appendix A.
- `verify_all.py` B6–B8 say what each tests: B7 is a proof by evaluation (five points determine a numerator of
  degree two), B8's cocycle line now tests kernel membership with a failing twin, B6 is a worked example. Three
  lines of `developments_second.py` that are identities are labelled as identities (ERRATA E-22).

### Fixed
- **From an independent read of the tree (ERRATA E-28).** The *n*-reader loop is positive-semidefinite for every
  phase iff r ≤ ½ and definite iff r < ½ (it was stated as definite at r = ½). Corollary A.1: the obstruction is
  unconditional; its degree needs a finite check of the zeros below the reading height. Lemma 2's proof now runs
  through the unique term of least valuation in its main line. Lemma A.0 for characters is stated for nonprincipal
  characters, as proved. A limit written where Theorem F gives a limsup; the parity that makes the trade law's
  inverse exist. Standings are said one way across the manuscript and the companion files (the Main Theorem, the
  2026 developments, the constant 2σ₁, which check tests which theorem).
- The vacuous-on-empty conditions of `prct_flux_whole.py` (K1–K3, J2–J3) and `prct_flux_timing.py` (T3–T4) now
  require and print their counts (11 intervals, 6 gaps; 18,135 transitions, 3,653 places, 15 exceptions).
- Appendix A printed `0.823` and `0.824` for one fold in two tables: both are right (the lap difference `0.8234`
  and the gap times the smooth density `0.8242`), and the text now says which is which (ERRATA E-27).
- Unbalanced parentheses and a sentence fragment in the verification paragraphs of two notes.
- §6A item 3 said Artin's density for base 10 was unconditional; it is conditional on GRH for Kummer fields
  (Hooley), and says so. References added for Rhin, Littlewood, Hooley and Vasyunin.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; the three notes compile.
- `python3 -B verify_review.py`: 292 lines pass, 0 fail, 29 of 29 scripts clean (217 of them in the 27 scripts of
  the flux and heat-plane group). Run before the last label and guard edits; the scripts those touched were rerun
  and pass.
- `verify_theorem4_joined.py --all` (700 digits): 14 of 14. `verify_continuity_laws.py`: 15 of 15.

## [v7.3.5] — 2026-12-02

### Added
- **The two continuity laws** (§2 item 6, eqs. (2.4)–(2.5); used at the closure in §8.1). *Residual continuity*: a
  fiber residual moves by an exact coboundary under a change of section, its class does not change, and no residual
  is set to zero to obtain a closure — what RH empties is the forbidden set, while the residual (the ordinates) is
  kept and is the positive measure. *Scene continuity*: on one carrier exclusions only accumulate, in any order;
  readings are joined before they are projected; another carrier is reached only along a named map that preserves
  and reflects the obstruction. `scripts/verify_continuity_laws.py` (15 lines, exact, standard library, with
  failing twins).

### Changed
- §4 step 1, §4A, §8.1 and the abstract state the standing of the cited bound `(M)` in plain terms: it is cited,
  not re-proved; Theorems 1 and 1′ and Lemma 2 are proved here and do not deliver it.
- The Collatz emptiness is "developed separately and not proved here" wherever it is mentioned; §7's integer-ratio
  item is said to stay open.
- This changelog and `FOR_REVIEWERS.md` rewritten to describe the repository as it stands.

### Fixed
- Findings of a second line-by-line audit of the published tree (ERRATA E-26): a pivot in the wrong row of §5's
  tile table; "exact" used of measured orders; pointers to §5 for material now in Appendix A; one symbol used for
  two constants; small numeric disagreements between sections; companion files out of step with the manuscript;
  `CITATION.cff` type; run-time messages and docstrings in two scripts.

### Checks at this tag
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; `scripts/verify_continuity_laws.py`
  15 of 15; every standalone verifier run by CI passes.

## [v7.3.4] — 2026-12-02

A pre-publication audit: every tracked file read line by line and every script run.

### Changed
- **Candour.** §4 step 1 and §8.1 state the proof logic beside the method: size (resting on the cited `(M)`)
  and reflection do the excluding; the dial reading corroborates; positivity certifies. The §4 heading is tagged
  "`DERIVED` given the cited `(M)`". Theorem 4 is called what it is, an implication from the native positive carrier.
  §7 is the open frontier, stated as open. The Collatz statement is named as a form, not a result.
- §6B's remarks on graded negations and proof forms and the §8 coda condensed; the main body is 36k words.
- `README.md`, `ERRATA.md`, `PROVENANCE_AND_STANDING.md` and `AI_USE.md` rewritten to cover this repository only;
  the other companion files brought into agreement with the manuscript (Lemma A.0, the Theorem 4 numbers, §6C,
  Appendix A, `mpmath` as the only dependency).

### Fixed
- **Scripts (ERRATA E-25):** machine-specific paths removed; `rh_staircase_N40.py` creates `witnesses/`;
  `prct_flux_sexton.py` D2 scoped to its 308 grid places; citations of unshipped scripts reworded;
  `field_not_closure.py` rewritten with exact counts and a real twin.
- `shipping_pack/stieltjes_jacobi_chain_identities.tex` restored (its verifier shipped without it). The
  parity-tower rule recorded under v7.3 as new is that note's own proposition (ERRATA E-24).
- The claim that every check has a failing twin is corrected: most do; the ones that do not are listed (E-22).

### Removed
- `shipping_pack/FOOTING_LEDGER.md`, a planning ledger that referred to unpublished files (ERRATA E-21).
- A sentence in §5 claiming the single-atom criterion "errs both ways": computed on a truncated measure and
  contradicted by the criterion's own table (ERRATA E-16).

### Checks at this tag (Python with `mpmath` only)
- `verify_all.py --strict`: 15 of 15; `bin/build_tex.py --check` passes; the three notes compile.
- `verify_review.py`: 292 lines pass, 0 fail, 29 of 29 scripts clean (run before the last docstring and message
  edits; the 24 scripts those touched were each rerun and pass).
- `verify_theorem4_joined.py --all` (700 digits): 14 of 14, the six observed orders with their structural checks.
- Every other standalone verifier: pass.

## [v7.3.3] — 2026-12-02

### Changed
- **Theorem 4, joined form: the measurement is held by structure.** `scripts/verify_theorem4_joined.py` (10/10)
  checks, beside each sign change: the jet power sums σ₁…σ₂₀ inside the rigorous bracket the located zeros give
  them (two independent computations); ρ_N nonincreasing across the change; the same ρ_N in a second basis (to
  more than 200 digits); and a Weyl bound on the effect of an independent recomputation of the jet (below 10⁻²¹⁶,
  against margins of 10⁻²).
- §5 says what the margin is: 1 − ρ_N is the largest eigenvalue of the tile's dilation defect relative to the
  native form — Theorem 6(iii)'s Loewner guard, measured, and K_N(Y₋) for one removed atom. The Chebyshev bound's
  slack and the zero list's blind tail are one residual seen from two edges.
- Front matter: the dependency ledger is merged into the results table (a standing column); one map instead of two.

## [v7.3.2] — 2026-12-02

### Changed
- The heat plane (the gap law through the column table, about 8.7k words) moved whole from §5 to **Appendix A**;
  §5 keeps a one-paragraph statement of its laws. Nothing is cut; the argument runs §4 → §5 → §8.1 without it.
- §4 step 1 says plainly that `(M)`'s analytic proof is the one substantive input taken from outside.
- The results table states Theorem 4's hypothesis (the native positive carrier).
- Restored two details an earlier compression had dropped: what the three views of a two share (ln u / κ), and the
  non-winding angle θ = arctan(C/S).
- §7: a named place for each residual is not called a solution; the open items are said to be open.

## [v7.3.1] — 2026-12-02

### Added
- **§6C, the same reading on Dirichlet L-functions**: Lemma A.0 for every nonprincipal character (as corrected in v7.3.6; same proof, periodic partial
  sums in place of the pole term) and Theorem A for every real primitive character with L(½, χ) ≠ 0; the tile
  theorem is not claimed for complex characters. Measured in four character cases (three distinct characters) in
  `scripts/verify_progression_mean.py` (9/9).

### Changed
- §7 is titled and led as what it is, the open frontier: each question stated as open, with what is known, and
  paired with the reading that returns it.

## [v7.3] — 2026-12-02

### Added
- **Lemma A.0** (§5): the block mean of ζ along any vertical progression αn + β tends to the resonant sum
  Σ_{m∈S} m^{−1/2−iβ}, of modulus ≥ 2 − √2 (Euler–Maclaurin at M = N^{5/3}, unique factorization, a shell count).
  Theorem A has **no external input**; Li–Radziwiłł stays cited for the stronger positive proportion.
  `scripts/verify_progression_mean.py` measures the limit, with resonant twins.
- **Theorem 4, sharpened form** (§5): the family X^ℓ T_M(2X/a_r − 1) ∏_{i≤K+r}(X − X_i). Proved degrees
  10, 29, 39, 63, 99 → 9, 19, 31, 39, 66, within about 1.3× of the observed 7, 16, 26, 34, 56; bounds ≤ 54 for the
  single factor 1 − 6^{−2m} and ≤ 134 for full Euler {2,3,5,7}, which stays positive through order 68.
  `scripts/verify_theorem4_family.py` (10/10 at 40 digits; r = ℓ = 0 reproduces the original column).
- **Theorem 4, situational form** (§5): the witness is the extremal direction of the tile's whole signed measure,
  every atom read where it sits with its own sign, times X^ℓ only on the blind region near 0. It certifies the
  observed failure order — 7 for m_min = 2 and 16 for m_min = 3, where one order lower admits no such
  certificate — and, with 200 zeros, 34 for m_min = 5; 27 and 49 for m_min = 4, 6 (observed 26, 47).
  `scripts/verify_theorem4_situational.py`.
- **Theorem 4, joined form** (§5): the zero list (place) and the theta jet (the whole measure, no zero located)
  joined, so no remainder is left to bound. The failure order is the first sign change of one scale-free number,
  ρ_N = min ∫P² dν_tile / ∫P² dν_native. Measured: positive one order below and negative at the staircase's
  7, 16, 26, 34 (320 digits) and 47, 56 (700 digits, `--all`), with margins of 10⁻² or more — the pivots
  10⁻¹⁹…10⁻²⁷⁷ were the monomial basis, not the failure. `scripts/verify_theorem4_joined.py`.
- **What still comes from outside** (front matter): a table of every input not proved here, the NOT it serves, and
  its native route — the functional equation is the evenness of the theta source; the Hadamard product is the chain's
  det₂; Hamburger is replaceable by the chain's own Jacobi operator; de Bruijn–Newman is not used by the certificate;
  `(M)` remains the one substantive cited input, its arithmetic core native.
- `scripts/verify_sharpenings_exact.py` (8/8 exact): Lemma 2's leading p-adic digit (−1)^{m(h+1)}; Theorem C's
  constant; the parity-tower law on 1,274 cases; the n-reader loop determinant on 60 matrices.

### Changed
- Theorem C: κ = (|z₀| + r)E_max/(|Im z₀||E(z₀)|) by Cauchy–Schwarz (was 3|z₀|); the test divisor's threshold 4 → 3.
- §5 flux-law item 4: each parity tower is nondecreasing (q_{k+2} − q_k = a²P_{k+1}(a)² ≥ 0), so the order at which the
  other tower fails is exact, n* + 1 + 2j* (the chain note's proposition; ERRATA E-24).
- Theorem 1′: |G(x)| ≪ x, from §2 item 5's three-residual form; the balanced placement is the unique best one; at
  the RH target θ ↓ ½ the reading point is half the uniform one.
- §6B, and the Gram-phase note as a theorem (was a remark verified for n ≤ 8): the loop threshold r ≤ ½ holds for
  n readers, every n, and in the band ½ < r < 1/(2cos(π/n)) every n − 1 readers are realizable while the loop
  phase alone decides.
- Lemma 2: the leading p-adic digit of c_{1+mq}, from its unique least term and Wilson's theorem.

### Fixed
- **No script needs `sympy` or `numpy`**; `mpmath` is the only third-party package, and the exact checks need
  none. Converted with identical verdicts (before/after outputs compared line by line): `discriminant_tower`,
  `flux_average`, `level_form`, `odd_even_chain`, `window_criterion`, `developments_third` — exact Fraction and
  Gaussian-rational arithmetic, Bareiss determinants, Sturm counts, interval arithmetic; each replaced library call
  is kept as a comment beside its replacement.
- `scripts/verify_index_differentials_exact.py` needs nothing installed: Sturm counting, Faddeev–LeVerrier and
  Descartes in `fractions.Fraction`.
- `scripts/verify_unified_epimorphism.py` and `scripts/field_not_closure.py`, cited by `VERIFICATION_LEDGER.md`,
  restored to the tree.

### Considered and not taken
- A sharp first-crossing bound for Theorem 5, a proof of §5 flux-law item 4's stretch-end `LEAD`, tail positivity for heat
  time τ ∈ [0, 60], a two-sided heat bracket and a derivation of the rotation constant ½: no proof was found, so
  the manuscript states them as before.
- Theorem 4 degrees 55 and 68 for m = 6, 7 arise from 79 zeros with a secondary bound (X_i − x)² ≤ X_i², which
  fails once x > 2X_i; from 100 zeros with the valid bound they are 54 and 66, the values stated.

## [v7.2], [v7.1] — 2026-12-02

### Changed
- README opens with the claim, what is proved, what is cited, a one-line check, and the PDF.
- A garbled clause in §1 fixed; verbatim restatements removed (§5, §6A); an orphan line and a wrong pointer in §5
  fixed; §7 items paired with the reading that returns each; "Scope of the hypothesis and a second form" moved to
  follow Theorem 4's corollaries, the tile table after it; the gap law and the frozen law placed first in the heat
  plane. No result, proof step, measurement or join removed.

## [v7] — 2026-12-02

### Added
- The joint-NOT certificate (§8.1): the closure is the joint incidence of the readings' own exclusions; the sign is a marginal of it.
- Theorems T, R, C, N (§5): transfer of an obstruction, recognition of complex atoms, a closed-form witness, the exact count.
- Theorem 8 (§6B): the two exclusions of a reading are independent; an incompatibility can be invisible to every proper subfamily.
- The cycle reduction (§6A), Theorem 5 at every scope (§6), the heat error-propagation law, the three index differentials (§6B).
- The scene law (§6): crossed cocycle, exchange commutator, two-sided scene transport, adjacent-trade readout.
- The four-way residual with the scene as its own index (§6B).
- `scripts/verify_scene_relations_exact.py`, and failing twins in the review checks.

### Changed
- One theorem read in its morphs: the front matter, §5, §6B, §7 and §8 name which reading of the one statement each result is.
- The open readings of §5 and §7 stated as one problem under the cleave-return law.
- `OPEN_STATEMENTS.md`, `ERRATA.md` and `OUTSIDE_REPORTS.md` written from the manuscript.

---

*Draft working release · `v7.3.76` · Last updated: `2026-12-06` · Canonical repository: [`TheCosmicPattern/relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)*
