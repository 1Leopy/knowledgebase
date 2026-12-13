---
id: 4c873cbb-b810-433f-ab55-351f2d4d86f0
---

# Signal Flow Graphs 2: Mason's Gain Formula

Lesson 12 listed every path and loop of a graph, but gave no number for the system as a whole. How do those lists combine into one transfer function?

## Before you start
<!-- bite: fbe8e174-368d-432c-bf84-fddd42ef664d -->

You should have read [[control-theory/12-signal-flow-graphs-1|12 — Signal Flow Graphs 1: Nodes, Branches and Loops]], and be able to list a graph's forward paths and loops.

After this lesson you will be able to:

1. state Mason's gain formula and say what each term means;
2. compute the determinant $\Delta$ from loops and non-touching loop pairs;
3. compute each path's cofactor $\Delta_k$;
4. find the transfer function of graphs with one or several forward paths.

## What Mason's formula is
<!-- bite: f3820533-15d5-4a61-be20-a1950a50de8b -->

Lesson Signal Flow Graphs 1 drew the graph and listed its paths and loops. Mason's formula turns that list straight into the transfer function from input to output:

$$T = \frac{1}{\Delta}\sum_{k=1}^{N}P_k\Delta_k$$

1. $N$ is the number of forward paths, and $P_k$ is the gain of the $k$th one.
2. $\Delta$ is the graph's **determinant**, built from its loops.
3. $\Delta_k$ is the **cofactor** of path $k$: $\Delta$ with every loop that touches path $k$ removed.

## Seeing the formula's parts
<!-- bite: 9b8b64b7-c5ee-440e-a992-2b3e536132ec -->

![A graph with two routes from R to C. Path 1, green, through gains 1, 2, 1, has P1 = 2; path 2, blue, through 1, 3, 1, has P2 = 3. Loop L1 = -2 sits on path 1 and loop L2 = -3 on path 2; they share no node. Delta = 1 - (-2 - 3) + (-2)(-3) = 12; Delta1 = 1 - L2 = 4; Delta2 = 1 - L1 = 3. T = (2 × 4 + 3 × 3)/12 = 17/12.](images/sweep-mason-parts.svg)

Here is every piece of the formula on one small graph with numbers. Two forward paths (green and blue), each with one feedback loop (orange) on it. The next bites explain $\Delta$ and $\Delta_k$ properly; for now, see where they come from. $\Delta$ uses both loops. Path 1's cofactor $\Delta_1$ uses only the loop path 1 doesn't touch, which is $L_2$; path 2's uses only $L_1$.

Put together, $T = (2 \times 4 + 3 \times 3)/12 = 17/12$. Solving the graph's node equations directly gives the same $17/12$.

## Think of it like this
<!-- bite: c9c6e188-7bef-4d40-bb1b-3742e78dc979 -->

Imagine counting all the ways water can get from a tap to a bucket through a network of pipes, some of which feed water back round in circles. Each straight route counts once; the circles boost or weaken the flow. Mason's formula is a bookkeeping rule: add up the routes, then correct for all the circles, including circles that happen far from a route and so only affect it partly.

**Where the analogy stops working.** Water just flows; there's no sign. Loops in a control system usually have negative gain (negative feedback), and the formula's alternating plus and minus signs keep track of that exactly.

## Terms used in Mason's formula
<!-- bite: 0b015d90-086c-4658-b030-31fd12dd183c -->

1. **Forward path gain $P_k$**: This is the product of the branch gains along the $k$th forward path from input to output.
2. **Loop gain $L_i$**: This is the product of the branch gains round the $i$th loop. A negative-feedback loop already carries its minus sign.
3. **Determinant $\Delta$**: This is the graph's number built from its loops: 1, minus single loops, plus non-touching pairs, minus triples, and so on. It is not a matrix determinant here, whatever the name suggests.
4. **Cofactor $\Delta_k$**: This is $\Delta$ rebuilt using only the loops that do not touch path $k$. If path $k$ touches every loop, $\Delta_k = 1$.

## The determinant Δ
<!-- bite: 3180d80b-7e3b-451d-b451-5b7173c4d4c7 -->

In words: start with 1, **subtract** the sum of all loop gains, **add** the products of every pair of non-touching loops, **subtract** the products of every three mutually non-touching loops, and so on:

$$\Delta = 1 - \sum L_i + \sum L_iL_j - \sum L_iL_jL_k + \cdots$$

where the pairs, triples, and so on are only those whose loops don't touch each other.

Two examples with numbers. Loops of gain $-2$ and $-3$ that **touch**: $\Delta = 1 - (-2 - 3) = 6$. The same two loops **not touching**: $\Delta = 1 - (-2 - 3) + (-2)(-3) = 12$.

## Seeing touching loops
<!-- bite: c033cda0-7482-4611-b5a2-7e6d3d637957 -->

![The same two loops, gains -2 and -3, in two graphs. Left: they share a node, marked red, so they touch: Delta = 1 - (-2 - 3) = 6 and T = 1/6. Right: they share no node: Delta = 1 - (-2 - 3) + (-2)(-3) = 12 and T = 1/12.](images/sweep-delta-touching.svg)

The two examples above, drawn. On the left the loops share the red node, so they touch and only the single loops count: $\Delta = 6$. On the right there is a branch of gain 1 between them, they share nothing, and their product joins in: $\Delta = 12$. Each path here touches every loop, so $\Delta_1 = 1$ and $T = 1/\Delta$: $1/6$ and $1/12$, which is what solving each graph's equations by hand gives.

## Worked example 1: Delta for touching and non-touching loops
<!-- bite: aa01805f-b091-45c8-b600-03f08c0ca1b1 -->

**Formula.** $\Delta = 1 - \sum L_i + \sum L_iL_j - \cdots$, where each product is over loops that do not touch each other.

**Knowns:** two loops, $L_1 = -4$ and $L_2 = -2$.

**Want:** $\Delta$ when they touch, and when they do not $= ?$

## Worked example 1 continued: Delta for touching and non-touching loops
<!-- bite: b6c80482-38f2-4d7a-81ff-03f330de7fcc -->

**Put in the values.** Touching: no pair product survives, so $\Delta = 1 - (-4 - 2) = \mathbf{7}$. Non-touching: the pair joins in, $\Delta = 1 - (-4 - 2) + (-4)(-2) = 7 + 8 = \mathbf{15}$. The pair term is worth 8 here — it is the most commonly missed piece of the whole formula.

![Two graphs with loops of gain minus 4 and minus 2, on the left sharing the red node b so Delta equals 7, on the right sharing no node so Delta equals 15.](images/ct-w30-13-we1-delta.svg)

## The cofactor Δk
<!-- bite: 89006864-5593-4f2c-8775-0f0522ea8221 -->

$\Delta_k$ is built the same way as $\Delta$, but using only the loops that **don't touch** path $k$. If path $k$ touches every loop, $\Delta_k = 1$.

Why: a loop that touches the path modifies signals *on* the path, and that's already accounted for in $\Delta$. A loop off to the side of the path affects the path's contribution differently, and the cofactor corrects for it.

## Worked: the overlapping loops again
<!-- bite: d1a87eb3-c4c1-44b7-8e13-3421d12aea55 -->

Lesson Signal Flow Graphs 1 found, for Block Diagrams 2's overlapping-loop system, one forward path $P_1 = G_1G_2G_3$ and two touching loops $L_1 = -G_1G_2H_1$ and $L_2 = -G_2G_3H_2$.

1. **Δ**: no non-touching pairs, so $\Delta = 1 - (L_1 + L_2) = 1 + G_1G_2H_1 + G_2G_3H_2$.
2. **Δ₁**: the path touches both loops, so $\Delta_1 = 1$.

$$T = \frac{P_1\Delta_1}{\Delta} = \frac{G_1G_2G_3}{1 + G_1G_2H_1 + G_2G_3H_2}$$

The same answer as reducing the block diagram, without moving any take-off point.

## Worked: two paths, each missing a loop
<!-- bite: 3c050d0c-6559-40e3-bed9-2150dfae6fbc -->

Now a graph where cofactors matter. The input splits into two branches that rejoin at the output. The upper branch is $G_1$, $G_2$, $G_3$, with a loop $L_1 = -G_2H_1$ round $G_2$. The lower branch is $G_4$, $G_5$, $G_6$, with a loop $L_2 = -G_5H_2$ round $G_5$.

![A signal flow graph with two parallel routes from R to C: the upper route G1, G2, G3 with a feedback branch minus H1 around G2, and the lower route G4, G5, G6 with a feedback branch minus H2 around G5.](images/ct-sfg-parallel.svg)

## Two paths: applying the formula
<!-- bite: d212cc24-f0ad-4929-b912-5edc21563099 -->

Now apply Mason's formula step by step.

1. **Paths**: $P_1 = G_1G_2G_3$ and $P_2 = G_4G_5G_6$.
2. **Loops**: $L_1$ and $L_2$, which don't touch (they're on different routes).
3. **Δ**: $1 - (L_1 + L_2) + L_1L_2$.
4. **Cofactors**: $P_1$ touches $L_1$ but not $L_2$, so $\Delta_1 = 1 - L_2$. Likewise $\Delta_2 = 1 - L_1$.

$$T = \frac{P_1(1 - L_2) + P_2(1 - L_1)}{1 - L_1 - L_2 + L_1L_2}$$

Since $1 - L_1 - L_2 + L_1L_2 = (1 - L_1)(1 - L_2)$, this is just $\dfrac{P_1}{1 - L_1} + \dfrac{P_2}{1 - L_2}$: two separate loops in parallel. The cofactors were exactly what made that come out right.

## Worked example 2: one path, every loop touching it
<!-- bite: f50c1e38-9eb8-4bbe-a3ec-fa9237ac3042 -->

**Formula.** $T = P_1\Delta_1/\Delta$, with $\Delta_1 = 1$ when the only path touches every loop.

**Knowns:** $P_1 = 12$; loops $L_1 = -4$, $L_2 = -2$, all three touching each other and the path.

**Want:** $\Delta$, $\Delta_1$ and $T = ?$

## Worked example 2 continued: one path, every loop touching it
<!-- bite: 92a48fd9-403d-4969-9930-dfebbc7062b5 -->

**Put in the values.** No non-touching pair, so $\Delta = 1 - (-4 - 2) = \mathbf{7}$. The path touches both loops, so $\Delta_1 = \mathbf{1}$. Then $T = 12 \times 1 / 7 = \mathbf{1.71}$ (12/7). Forgetting that $\Delta_1$ is 1 only because the path touches everything is the slip this case is built to catch.

![One forward path of gain 12 from R to C touching two loops of gain minus 4 and minus 2, with Delta equals 7 and T equals 12 over 7.](images/ct-w30-13-we2-single.svg)

## Worked example 3: two paths, cofactors that matter
<!-- bite: 9b53562c-5f2d-49bf-b7a9-bff2405d5b0b -->

**Formula.** $T = (P_1\Delta_1 + P_2\Delta_2)/\Delta$.

**Knowns:** $P_1 = 6$ with loop $L_1 = -2$ touching only it; $P_2 = 4$ with loop $L_2 = -5$ touching only it; $L_1$ and $L_2$ do not touch each other.

**Want:** $\Delta$, both cofactors, and $T = ?$

## Worked example 3 continued: two paths, cofactors that matter
<!-- bite: 7b6a5c0b-9c90-4978-9e15-a8cc77a4ba86 -->

**Put in the values.** $\Delta = 1 - (-2 - 5) + (-2)(-5) = 1 + 7 + 10 = \mathbf{18}$. $\Delta_1$ keeps only the loop path 1 does not touch: $1 - L_2 = 1 - (-5) = \mathbf{6}$. Likewise $\Delta_2 = 1 - (-2) = \mathbf{3}$. So $T = (6 \times 6 + 4 \times 3)/18 = 48/18 = \mathbf{2.67}$.

![Two forward paths from R to C, the top of gain 6 with loop minus 2 and the bottom of gain 4 with loop minus 5, loops not touching, Delta equals 18 and T equals 2.67.](images/ct-w30-13-we3-twopath.svg)

## Worked example 4: three loops that touch nothing (the slip case)
<!-- bite: c8287a28-efd1-47ad-bfba-8ab202ef1580 -->

**Formula.** $\Delta = 1 - \sum L_i + \sum L_iL_j - L_1L_2L_3$ for three mutually non-touching loops.

**Knowns:** $L_1 = -1$, $L_2 = -2$, $L_3 = -3$, no two sharing a node.

**Want:** $\Delta = ?$

## Worked example 4 continued: three loops that touch nothing (the slip case)
<!-- bite: 81bbc40b-29ec-4549-bed6-8fb6fe13332e -->

**Put in the values.** Singles: $-(-1 - 2 - 3) = +6$. Pairs: $(-1)(-2) + (-1)(-3) + (-2)(-3) = 2 + 3 + 6 = +11$. Triple: $-((-1)(-2)(-3)) = -(-6) = +6$. Total $\Delta = 1 + 6 + 11 + 6 = \mathbf{24}$. Stopping after the singles gives 7 — a factor of more than three wrong, which is why step 3 of the procedure says check every pair node by node.

![Bar chart of the four pieces of Delta for three separate loops of gains minus 1, minus 2 and minus 3, namely 1, plus 6, plus 11 and plus 6 adding to 24.](images/ct-w30-13-we4-triple.svg)

## The procedure, step by step
<!-- bite: 985f209f-6d35-4256-9404-0b5ccae119e7 -->

1. List every forward path and its gain $P_k$.
2. List every loop and its gain $L_i$.
3. Find every pair (then triple, and so on) of non-touching loops.
4. Compute $\Delta$.
5. For each path, compute $\Delta_k$ from the loops it doesn't touch.
6. Apply the formula.

Remember this one: **most mistakes are in step 3.** Check each pair of loops node by node; one shared node means they touch.

## Common pitfalls
<!-- bite: a110fccb-0fb4-4b1e-a9f6-6ad1b7c61abc -->

1. **Adding all loop products to Δ.** Only products of non-touching loops appear.
2. **Getting the signs wrong.** Subtract single loops, add pairs, subtract triples.
3. **Setting every Δk to 1.** It's 1 only if the path touches every loop.
4. **Forgetting minus signs inside loop gains.** A negative-feedback loop already has a negative gain.

5. **Stopping Delta at the singles.** Worked example 4: three separate loops give 24, not 7; pair and triple products are real terms.
6. **Recomputing Delta for each cofactor from scratch.** A cofactor is Delta with touching loops removed — if none are removed it is 1, and if two remain its pair product still counts.

## Limits: the formula trusts your loop list
<!-- bite: 6296e9b0-735c-4182-971c-a4eaceb0f8bf -->

- **Mason's formula is exact for the graph drawn, not for the system.** A missed loop or a wrongly signed branch flows straight into $\Delta$.

- **Every loop must be a simple loop.** A chain that revisits a node is not a loop and earns no term, however tempting its gain looks.

- **Non-touching means no shared node, full stop.** Loops on nearby branches that share an endpoint touch, and their product stays out of $\Delta$.

## Check your understanding
<!-- bite: b5f4dada-c5ea-4a5d-b3c3-adabfc19b542 -->

Try each one before you open the answer.

1. <!-- q: exact id="6c0e4a81" answer="6" -->
   A graph has two loops, of gain $-2$ and $-3$, which touch. What is $\Delta$?

   <details><summary>Answer</summary>

   $\Delta = 1 - (-2 - 3) = 6$.

   </details>

2. <!-- q: exact id="d1f8b357" answer="12" -->
   A graph has two loops, of gain $-2$ and $-3$, which don't touch. What is $\Delta$?

   <details><summary>Answer</summary>

   $\Delta = 1 - (-2 - 3) + (-2)(-3) = 12$.

   </details>

3. <!-- q: exact id="9e2b6c04" answer="1.6667" accept="5/3" sigfigs="3" -->
   A graph has one forward path of gain 10, touching both of its two loops, which have gains $-2$ and $-3$ and touch each other. What is the transfer function?

   <details><summary>Answer</summary>

   $\Delta = 6$ and $\Delta_1 = 1$, so $T = 10/6 = 1.67$.

   </details>

4. <!-- q: exact id="3a7d9f12" answer="3.5" -->
   Two forward paths, $P_1 = 4$ and $P_2 = 6$. Loop $L_1 = -1$ touches only $P_1$; loop $L_2 = -3$ touches only $P_2$; the loops don't touch each other. What is $T$?

   <details><summary>Answer</summary>

   $\Delta = 1 + 1 + 3 + 3 = 8$, $\Delta_1 = 1 - L_2 = 4$, $\Delta_2 = 1 - L_1 = 2$. $T = (4 \times 4 + 6 \times 2)/8 = 28/8 = 3.5$.

   </details>

5. <!-- q: open id="b85e0c73" -->
   Why does a path's cofactor leave out the loops that touch it?

   <details><summary>Answer</summary>

   Loops that touch the path change the signals on the path itself, and that effect is already counted in the main determinant $\Delta$. Loops that don't touch the path affect its contribution separately, so the cofactor keeps only them, to correct the path's term.

   </details>

## Check your understanding: worked problems
<!-- bite: fa7ed695-c7e5-4d3a-a578-d8f450e5510c -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="32c3e1b7" answer="7" -->
   A graph has two loops of gain $-5$ and $-1$ which touch. What is $\Delta$?

   <details><summary>Answer</summary>

   $\Delta = 1 - (-5 - 1) = \mathbf{7}$. Touching loops contribute no pair product.

   </details>

2. <!-- q: exact id="708ef8a2" answer="12" -->
   The same two loops, $-5$ and $-1$, do not touch. What is $\Delta$ now?

   <details><summary>Answer</summary>

   $\Delta = 1 - (-5 - 1) + (-5)(-1) = 7 + 5 = \mathbf{12}$.

   </details>

3. <!-- q: exact id="8489b4ac" answer="2.857143" sigfigs="3" -->
   One forward path has gain $P_1 = 20$ and touches both its loops, of gains $-5$ and $-1$, which touch each other. What is the transfer function $T$?

   <details><summary>Answer</summary>

   No non-touching pair: $\Delta = 1 - (-5 - 1) = 7$, and $\Delta_1 = 1$. So $T = 20/7 = \mathbf{2.857}$.

   </details>

4. <!-- q: exact id="da392fc9" answer="4" -->
   Two forward paths: $P_1 = 10$ touched only by $L_1 = -4$, and $P_2 = 6$ touched only by $L_2 = -2$. The loops do not touch each other. What is $T$?

   <details><summary>Answer</summary>

   $\Delta = 1 + 4 + 2 + 8 = 15$. $\Delta_1 = 1 - (-2) = 3$ and $\Delta_2 = 1 - (-4) = 5$. $T = (10 \times 3 + 6 \times 5)/15 = 60/15 = \mathbf{4}$.

   </details>

5. <!-- q: sketch id="58ad8d56" -->
   On paper, draw a signal flow graph with two forward paths from $R$ to $C$: the top path of gain 8 touched only by a loop $L_1 = -2$, the bottom path of gain 5 touched only by a loop $L_2 = -4$, the loops not touching each other. Then compute $\Delta$ and $T$.

   <details><summary>Answer</summary>

   ![Answer graph with two forward paths, the top of gain 8 with loop minus 2 and the bottom of gain 5 with loop minus 4, Delta equals 15 and T equals 3.67.](images/ct-w30-13-sketch.svg)

   What to check:
   - $\Delta = 1 - (-2 - 4) + (-2)(-4) = 1 + 6 + 8 = 15$, because the loops do not touch.
   - Cofactors: $\Delta_1 = 1 - L_2 = 5$ and $\Delta_2 = 1 - L_1 = 3$.
   - $T = (8 \times 5 + 5 \times 3)/15 = 55/15 = 3.67$.

   </details>

## Before moving on
<!-- bite: 13607b54-828b-4ef8-82e3-2aed394f5124 -->

You can find any transfer function from a signal flow graph with Mason's formula. **Next:** [[control-theory/14-time-response-1|14 — Time Response 1: First- and Second-Order Systems]], which asks what the transfer functions you can now read off actually do over time.

## Related
<!-- bite: 8e1a3daa-d42c-4fbb-a3c5-af925589b205 -->
- Previous: [[control-theory/12-signal-flow-graphs-1|12 — Signal Flow Graphs 1: Nodes, Branches and Loops]] — the path and loop lists this formula consumes.

Lesson 12 listed every path and loop of a graph, but gave no number for the system as a whole. How do those lists combine into one transfer function?

## About this lesson
<!-- bite: 3b00a321-d198-4e0d-bda5-df2f7dfbaa5d -->

**Level:** Intermediate. **Covers:** Mason's gain formula, the determinant and cofactors, a single-path example with touching loops, a two-path example with non-touching loops, and the step-by-step procedure.

**Where it sits:** lesson 13 of 66, part 2 of 2 on signal flow graphs.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University, chapter 4 (section 5, examples 3 to 8). Both examples are checked numerically against a direct solution in `scripts/diagrams/control_theory.py`.
The new worked examples are pictured with `ct-w30-13-` images from `scripts/diagrams/control_wave30.py`, which asserts every $\Delta$, cofactor and $T$ before drawing.
