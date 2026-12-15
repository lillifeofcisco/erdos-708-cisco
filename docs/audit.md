# Erdős Problem 708: audit of the manuscripts and certificates

Dec 14, 2026 · @cisco

## Bottom line

My own work did not prove the conjecture. But Flanagan's Lean proof of g(n) ≤ 2n for every n builds and checks on my computer as of 15 December, assuming only four published prime-number estimates and four computer checks. It has not been refereed yet (see the Update section). What my own audit settled is listed here in order of confidence.

- **Both programs verify.** The C++ certificate and the Python obstruction build, run and print exactly the numbers they assert.
- **The C++ program proves more than the manuscripts say.** Read together with a short argument (Section 4), it shows τ(A, I) ≤ 2n whenever at most 44 elements of A have three or more distinct prime factors. In particular g(n) ≤ 2n for every n ≤ 44. Neither manuscript states this theorem; it is only hinted at in the code's first comment.
- **I re-checked that certificate with code written from scratch.** It reproduces every count and clears all cases.
- **The same method goes further.** With one extra integer-programming step it also clears 60 elements, so g(n) ≤ 2n for n ≤ 60, as a computer-assisted result (Section 6).
- **The gap is a matching lemma.** Every route in the manuscripts reduces to giving certain composite divisors distinct multiples inside the interval. Section 5 states the exact targets.
- **A simpler target.** I propose Lemma G′ (one composite divisor per element), show it would finish the proof, and found no failure in thousands of tests. I could not prove it.
- **Errors found.** One wrong number, one false "any interval" claim, and an Executive Summary that describes a simulated build log (Section 7).

## Update, 15 December: a complete proof now checks in Lean

When I searched the literature before working on Lemma G′, I found that the bound g(n) ≤ 2n has been claimed in full by other people within the last week, by a different method. None of these claims has been refereed yet.

- **Flanagan (GitHub, revision 2 of 13 December 2026).** A complete proof of g(n) ≤ 2n for every n, with a Lean 4 formalisation that has no gaps marked as unfinished. The Lean theorem is stated for every M, every shift K ≥ 0 and every A ⊆ {1, …, M}, which matches the problem exactly. The only assumptions are four published prime-counting estimates of Rosser and Schoenfeld (1962), which I checked against the paper's standard statements, plus four computer checks inside Lean. The method is different from your manuscripts: a maximal matching of elements to primes, then a linear-programming cover rounded with a weighted counting inequality. The same repository also claims the exact value g(n) = 2n + 1 − w for all large n, where w is the least whole number with w(w + 1) ≥ 6n.
- **Tripodo and Rian-T (GitHub, 12 December 2026).** Earlier Lean developments of the 2n bound, credited in Flanagan's revision 2. MathWorld's page on the problem now lists Tripodo's papers. Your manuscripts also cite Tripodo.
- **begcdn (GitHub, 29 November 2026).** A Lean-checked proof of the asymptotic form g(n) ≤ (2 + ε)n for large n.
- **erdosproblems.com/708.** The copy I could read still lists the problem as open, with no claimed solutions in its comments.

**I built Flanagan's Lean proof myself on 15 December 2026**, with Lean 4.32.1 and the maths library Mathlib compiled from source. All 8,674 files built with no errors and only three cosmetic warnings. Lean's own list of what the main theorem rests on shows the three standard axioms that all of Mathlib uses, plus the four computer checks the repository declares, and nothing else. The theorem takes the Rosser–Schoenfeld estimates as a hypothesis, so it reads: if those published estimates hold, then g(n) ≤ 2n for every n.

So the conjecture is settled except for two things: refereeing of the written argument, and trust in the four computer checks, which Lean runs as compiled code rather than through its small trusted core. I did not run the repository's separate Python scripts. Lemma G′ now matters only as a possible second proof.

## The problem and notation

Take n distinct integers A ⊆ {2, 3, …}, let M = max A, and let I be any block of M consecutive positive integers. Write Q for the product of the elements of A. The cover number τ(A, I) is the smallest number of distinct elements of I whose product is divisible by Q, and g(n) is the largest τ over all choices of A and I with |A| = n. The question is whether g(n) ≤ 2n always.

The basic tool is interval supply: for every d ≥ 1, I contains at least ⌊M/d⌋ multiples of d, and A contains at most that many. Applied to prime powers, it shows the whole of I is always a cover, so the problem is only interesting when M > 2n.

Other notation used below:

- **v\_p(b)** is the exponent of the prime p in b.
- **Blocks of a** are its maximal prime powers; 60 has blocks 4, 3 and 5.
- **ω(a)** is the number of distinct primes dividing a.
- **Representative map** f sends each a to a multiple f(a) ∈ I; C = f(A), m = |C| and k = n − m counts the collisions.
- **ρ(C)** is the fewest extra elements of I \\ C needed to finish a cover that already contains C.
- **Hall's theorem**: a list of divisors can be given distinct multiples in I exactly when every sub-list of size s has at least s multiples in I between them.

## Status of each certificate program

Both supplied programs ran on 14 December 2026 exactly as their headers say, with no input and only standard libraries.

| Program | What it asserts | What it printed | Verdict |
| --- | --- | --- | --- |
| erdos708\_certificate.cpp (built with c++ -O2 -std=c++17) | Exactly 3 exceptional cases, at t = 47 and M = 429, 430, 431, each cleared by labels 15, 18, 22 | 3 lines "47 marked entries, triple union ≥ 60", then PASS: 15,334,881 (M, t) pairs, 201,536 needing the pair check; exit code 0 in about 11 s | Verifies |
| verify\_grouping\_obstruction.py | Counts 4105, 4616, 4564 at M = 9000 | Originals 4105, composite-group occurrences 4616, eligible elements 4564, shortfall 52; exit code 0 | Verifies |
| Appendix A script in the complete manuscript (retyped from the PDF) | Both forced-collision covers, of sizes 15 and 11 | "Both certificates verified." | Verifies |
| My from-scratch C++ re-check of the certificate | Same claim, written independently | Same 15,334,881 and 201,536 counts and the same 3 cases, all cleared | Agrees |

What the code really checks matters more than whether it runs. The manuscripts never say, so I worked it out from the code:

- **The C++ program** splits every integer with at least 3 distinct prime factors into two groups of blocks, choosing the split whose larger composite group is smallest. It then proves that these composite groups can always be given distinct multiples in I when at most 44 such integers are involved. Section 4 explains why that implies τ ≤ 2n.
- **The Python program** shows that this fixed splitting rule cannot work for every A. With A = all 4105 integers up to 9000 that have 3 or more prime factors and I = {1, …, 9000}, the rule creates 4616 composite groups, but only 4564 numbers in I are multiples of any of them. One caution: this instance is not hard. Since A ⊆ I, A itself is a cover of size n, so the script refutes the rule, not the conjecture.

The pass/fail logic checks out. The C++ code uses floor and ceiling counts that hold for every interval of length M, not only for one starting point. The Python script checks only the interval starting at 1, which is enough for a single counterexample to the rule.

## What the C++ certificate actually proves

Neither manuscript states the theorem that the C++ program is built to certify. Here it is, with a complete proof, so that the program's output means something.

**Theorem R (two groups per element).** Split the blocks of each a ∈ A into at most two groups. Call a group *composite* if it uses two or more primes and *single* if it is one prime power. If the composite groups, listed with repetition, can be given distinct multiples in I, then τ(A, I) is at most the total number of groups, and so at most 2n.

**Proof.** Let B₁ be the set of sites given to the composite groups. For a prime p, let s(p) be the number of single groups that are powers of p, and let S\_p be s(p) elements of I \\ B₁ with the largest p-exponents. Put B = B₁ ∪ (all S\_p). Then |B| is at most the number of groups, because the S\_p may overlap, which only helps.

To see that Q divides the product of B, fix p and a level e ≥ 1. The p-exponent of a product is the sum over levels e of how many factors are divisible by p^e. So it is enough to show |B ∩ p^eℕ| ≥ |A ∩ p^eℕ| for every e.

The elements of A divisible by p^e split into c\_e whose p-block sits in a composite group and s\_e whose p-block is a single group, with s\_e ≤ s(p). The c\_e composite groups own distinct sites in B₁, each divisible by p^e, so |B₁ ∩ p^eℕ| ≥ c\_e. Interval supply gives |I ∩ p^eℕ| ≥ c\_e + s\_e. So I \\ B₁ holds at least c\_e + s\_e − |B₁ ∩ p^eℕ| multiples of p^e, and that number is at most s\_e ≤ s(p). Because S\_p takes the s(p) sites of largest p-exponent, it contains at least that many of them. Adding up gives |B ∩ p^eℕ| ≥ c\_e + s\_e. ∎

**Why the number 44 matters.** An element with at most two prime factors can be split into single groups only, so it creates no composite group. Only the elements with three or more distinct prime factors need sites. The certificate fixes one split for them, the "min-max" rule: split into two groups so that the larger group is as small as possible. It then shows that Hall's condition holds whenever at most 44 elements have three or more prime factors. Since n ≤ 44 forces that, the result is:

> **Corollary (computer-assisted).** g(n) ≤ 2n for every n ≤ 44.

**How the program checks Hall's condition.** It never looks at a specific A. Instead it bounds every possible failing family of labels.

1. Every min-max label h satisfies h³ ≤ a² ≤ M². The program checks this for every integer up to 88³, and it never fails.
2. A failing family of t labels needs ⌊M/h⌋ < t for each of its labels, so M < t³. That leaves finitely many pairs (M, t), 15,334,881 of them.
3. For each pair, the label with the most multiples is the anchor. Every other label must have few multiples, both alone and together with the anchor, using the lower bound ⌊M/h⌋ + ⌊M/h′⌋ − ⌈M/lcm(h, h′)⌉ on the size of the union.
4. Each source element contributes at most two labels, and there are at most 44 sources. If the labels that survive step 3 cannot add up to t, the pair (M, t) is safe.
5. Only t = 47 with M = 429, 430, 431 survives. There, labels 15, 18 and 22 must all be in the family, and inclusion–exclusion on those three gives a union of at least 60 ≥ 47. So these cases are safe too.

Each bound uses floor and ceiling counts that hold for every interval of length M, so the check covers all starting points. I re-derived each step and found no logical gap.

## The exact gap

Both manuscripts reduce the conjecture to one missing step and say honestly that it is unproved. They phrase it in four ways, all of the same shape: start from a partial cover C built from representatives, and show the rest can be finished cheaply.

- **Track B:** ρ(C) ≤ 2n − |C| for some representative map. This alone gives τ ≤ 2n.
- **Track A:** ρ(C) ≤ 2k, where k = n − |C|. Stronger than Track B and not needed.
- **Target H:** some map, fiber order and grouping of collision blocks into labels have a matchable family J of labels with Σ\_{j∈J} (ω(h\_j) − 1) ≥ W − 2k − m. By the hybrid theorem this gives Track B.
- **MMR (audited manuscript):** if C is a maximal matching, some R ⊆ I \\ C with |R| ≤ 2k covers what C leaves over. This gives |C| + |R| ≤ 2n − |C|.

I checked the implications "Target H ⇒ Track B ⇒ g(n) ≤ 2n" and "MMR ⇒ g(n) ≤ 2n". They are correct.

In plain words, the missing lemma is a **simultaneous matching statement**. Interval supply guarantees enough multiples of each single divisor. What nobody has shown is that many different composite divisors can be given *distinct* multiples at the same time. Hall's condition asks about unions of multiples, and a union of overlapping sets can be much smaller than the separate counts suggest. The manuscripts call this "the global Hall step", and that is the right name.

Theorem R in Section 4 is the cleanest version of the same gap. It needs a matching only for composite groups, which come only from elements with three or more prime factors, at most two per element. The Python obstruction shows that one fixed rule for choosing the groups is not enough. So any proof has to let the choice of groups depend on A and I.

## My attempt at the missing lemma

I did not prove the missing lemma. I did get three things: a larger proved range, a simpler target that would be enough, and a lot of evidence that the simpler target is true.

### 1. Pushing the certificate past 44

The supplied branch-and-bound does not scale. At 50 sources it runs for hours. I rewrote the final step instead: my program lists every (M, t, anchor) case that survives the pair bounds, and an integer program decides each one exactly. It has one 0/1 variable per possible label and per source, pair conflicts, at most two labels per source and at most L sources. It adds a triple inclusion–exclusion cut whenever a chosen triple would already have enough multiples. A case is cleared when the best family is smaller than t.

| Source limit L | (M, t) pairs | Needing the pair check | Cases left for the integer program | Unresolved |
| --- | --- | --- | --- | --- |
| 44 | 15,334,881 | 201,536 | 3 | 0 |
| 50 | 25,502,301 | 405,146 | 359 | 0 |
| 60 | 52,707,361 | 967,096 | 15,644 | 0 |

> **Result (computer-assisted).** g(n) ≤ 2n for every n ≤ 60.

Treat this as a computer-assisted result that has not been reviewed. It relies on my code and on the integer-program solver in SciPy (HiGHS), with no independent second check.

### 2. A simpler target: one composite label per element

**Lemma G′ (conjectured).** For every A and I, each a ∈ A with three or more distinct prime factors can be given its own site b\_a ∈ I, all distinct, so that b\_a is divisible by a/P\_a for some prime-power block P\_a of a. The choice of P\_a may depend on A and I.

**Lemma G′ implies g(n) ≤ 2n.** Split each such a into the composite group a/P\_a and the single group P\_a, and split every other element into single groups. By Theorem R, τ is at most the number of groups, which is at most 2n.

Why G′ is much weaker than what the manuscripts ask for:

- **One label per element.** Each element needs only one site, so there are never more labels than elements.
- **A free choice.** Each element has ω(a) ≥ 3 labels to pick from, and each label is at most a/2.
- **Repeated labels are safe.** If several elements share the label h, each is h times a prime power at most M/h. Fewer than ⌊M/h⌋ prime powers lie below M/h, so h alone always has enough multiples. Any failure has to come from mixing different labels.

### 3. Experiments

None of these found a counterexample to anything.

- **Lemma G′, densest A.** I took A to be all integers up to M with three or more prime factors, and I placed I around a common multiple of 1, 2, …, M, in every possible position. That is where multiples collide the most. I did this for every M from 30 to 200 and every 17th M from 201 to 520. Maximum matching always covered every element.
- **Lemma G′, random shifts.** 5,240 further tests with intervals shifted by random amounts that line up many multiples at once (M from 30 to 160). No failure.
- **Exact τ for random small sets.** 3,000 random sets with M from 12 to 40, solved exactly. The largest ratio τ/n was 1.0, far below 2.
- **Building covers.** 400 random instances with M from 30 to 200, using both the min-max rule and the one-label rule. Every cover was checked for divisibility and had size at most 2n.
- **The manuscripts' examples.** The 15-element forced-collision example has exact τ = 11, so the manuscript's cover of 11 is optimal. For A = {77, 91, 143} in a window around 6006, exact τ = 4 and ρ({6006}) = 3. That confirms the manuscript's point that ρ ≤ k can fail while ρ ≤ 2k holds.

These tests cover small M only, and they do not search every interval. They are evidence, not proof.

## Errors, gaps and overclaims

The complete manuscript is careful: every theorem I checked is correct, and it labels its unproved targets as unproved. Most problems are in the two other documents.

**Checked and correct.** Lemma 1.1, Lemma 2.1, Theorem 3.1, Lemma 5.2, Lemma 10.1, Theorem 10.2, Theorem 12.4, Theorem 13.1, the GCD Hall-block lemma, the bound d\_q ≤ k for maximum matchings, and the numbers in Examples 4.2 and 12.3.

**Mathematical errors in the Executive Summary**

- **Interval claim.** The example with d = 5·7·11·13·17 and A = {2d, 3d} says "take I to be any interval of length 3d containing 6d" and claims 6d is then the only multiple of 2d in I. That is false for some such intervals. The interval from 3d + 1 to 6d contains 6d and also 4d, a second multiple of 2d. The example does work for a suitably placed interval, such as 4d + 1 to 7d, so the wording needs "some", not "any".
- **Cycle rank.** For the 15-element example it states β(G) = 9. The incidence graph has 45 edges and 22 vertices and is connected, so β(G) = 45 − 22 + 1 = 24. The example's point (τ is small even though bounds based on W are weak) still stands. The value β(G) = 16 in Example 14.2 is correct.

**Statements about evidence that need care**

- **Simulated log.** The Executive Summary says its authors "could not open the files" and gives a "simulated compilation log". That log is not evidence that anything compiled or ran. My own runs in Section 3 replace it.
- **Missing theorem.** Neither manuscript states the 44-element theorem that the C++ program certifies, so a reader cannot tell what PASS means. Section 4 fills this in.
- **Promised files.** The audited manuscript lists a PDF, LaTeX source, checksums and a verification script that were not among the files I received. Its text also contains chat-export markers ("fileciteturn…"), so it is a transcript, not a finished paper.
- **Python instance.** The obstruction set is coverable by A itself, so it refutes only the fixed splitting rule, not the conjecture. Nothing in the files says otherwise, but a reader could easily take it the wrong way.
- **Things I could not check.** Several references are dated later than my reading (for example November 2026), and the counts of earlier computer trials have no logs. The manuscripts admit the second point.

## What is still open

1. **The conjecture itself.** Flanagan's Lean proof of g(n) ≤ 2n for all n builds and checks, assuming four published estimates and four computer checks. It still needs refereeing.
2. **Lemma G′.** This is the most promising target I found. A proof needs Hall's condition for families that mix different labels a/P. Repeated labels are already safe. A natural route is to choose P\_a as the block that makes a/P\_a smallest and to bound how much the multiples of different labels can overlap.
3. **Target H, Track B and MMR.** These are the manuscripts' formulations and are all open. G′ implies the conclusion they are after, but it is not known to imply them.
4. **Larger n by computer.** The method of Section 6 cleared n ≤ 60, where 15,644 cases needed the integer program. At 80 the listing passes 47,000 cases before it finishes. Better cuts (for example, quadruple inclusion–exclusion) would be needed to go much further.
5. **An independent check.** Someone else should rerun both the n ≤ 44 certificate and my n ≤ 60 extension before either is cited.

## How to rerun everything

The files are in the project folder under erdos708/code.

- **Supplied certificate:** `c++ -O2 -std=c++17 erdos708_certificate.cpp -o cert && ./cert` should print the three t = 47 lines and PASS, in about 11 seconds.
- **Supplied obstruction:** `python3 verify_grouping_obstruction.py` should print 4105, 4616, 4564.
- **My independent certificate:** `c++ -O2 -std=c++17 cert5.cpp -o cert5 && ./cert5 50` writes the surviving cases to cases\_L50.txt.
- **My exact case solver:** `python3 solvecases.py cases_L50.txt 50` needs SciPy and ends with "cases 359 unresolved 0". The same with 60 takes about 20 minutes on four cores if the case file is split into parts; my four result files are in the same folder.
- **Lemma G′ tests:** `python3 gprime.py 30 200 1` (lowest M, highest M, step) and `python3 gprime2.py 30 160 1` (lowest M, highest M, random seed). They need networkx.
- **Exact τ and cover building:** `python3 search.py 1 3000` and `python3 construct.py 1 400` (random seed, number of instances). Both use exact.py.
- **Appendix A of the complete manuscript:** `python3 appA.py` prints "Both certificates verified."
- **Flanagan's Lean proof:** clone the repository, install Lean 4.32.1, run `lake build` in its lean folder, then `lake env lean AxiomCheck.lean` to list what each theorem rests on. Here Mathlib had to be built from source, which took about three hours.
