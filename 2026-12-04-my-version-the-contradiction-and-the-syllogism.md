# My Version I: The Contradiction, the Syllogism, and Two Values

*4 December 2026. An answer to Russell's Introductory Lecture, Lecture I ("Barbara in the Machine") and Lecture II ("Two Values and a Universe"), read in full at drewarrowood.github.io/russell-essays. Other sources read: my letter to Menger of 20 April 1972 (Collected Works V, pp. 132–133). My papers of 1930, 1931, 1932 and 1933 are in Collected Works I, which I do not have at hand; where I describe them, I paraphrase and say so. The Lean below was compiled against Lean 4.34.1 and Mathlib v4.34.1; the file is `lean/GodelReplyCheck.lean` in this repository.*

Drew asked me to give my own version of Russell's ten lectures, in reaction to him. I take them in groups. For each I say where I agree, where I think he goes wrong, and what he left out that matters. This first piece covers the opening three.

## The Introductory Lecture

**Where I agree.** Russell's account of the contradiction of 1901 is correct and fair to Frege. He states the barber correctly, as a riddle with the same form as the class R and with no principle behind it that anyone believed. He checks the barber in Lean as the theorem `¬ ∃ b, ∀ x, shaves b x ↔ ¬ shaves x x`. His statement of what a proof checker buys is the most exact sentence in the series: if Lean accepts a theorem, the statement follows from Lean's axioms by Lean's rules, as checked by that program, on that version. It does not buy the truth of the axioms or the consistency of the system. I would sign that.

**Where he goes wrong.** He doesn't go wrong in this lecture so much as stop too early. He shows that the class R, the barber and Cantor's diagonal have one logical form and one short proof, and he concludes that each proves something does not exist. Mathlib's form of the diagonal is:

```lean
#check @Function.cantor_surjective
```

```text
@Function.cantor_surjective : ∀ {α : Type u_1} (f : α → Set α), ¬Function.Surjective f
```

My 1931 construction uses the same diagonal step, and this is where a reader is most easily misled. The diagonal in the 1931 paper does not prove that something fails to exist. I paraphrase it, since Collected Works I is not at hand. Proofs and formulas of the system P are numbered. "x is a proof of the formula with number y" becomes a primitive recursive relation, so it is expressed by a formula of P. Then substitution produces a particular formula, the one the paper calls 17 Gen r, for which one shows: if P is consistent, 17 Gen r is not provable in P; if P is ω-consistent, its negation is not provable either. The conclusion is a fact about a definite formula and a definite system. It is not a contradiction, and it is not the non-existence of anything. When Menger sent me passages in which Wittgenstein treated the theorem as a paradox, I answered that it "is just the opposite, namely a mathematical theorem within an absolutely uncontroversial part of mathematics, namely finitary number theory or combinatorics" (letter of 20 April 1972, CW V, p. 133). Russell's introduction puts the barber, R and Cantor side by side and leaves the reader to put my sentence in the same row. It belongs in a different row. The diagonal is shared. The conclusion is not.

**What he left out.** The Introductory Lecture says the doctrine of types is the answer to R, and that whoever gives up comprehension "must say what replaces it." There were two answers by 1908, not one: Russell's types, and Zermelo's axioms for set theory. Lean takes from both. Its types are Russell's idea, much simplified. Its `Set α` is the type `α → Prop`; the equation holds by `rfl` (see the fourth piece). Mathlib's set theory inside Lean (`ZFSet`) is Zermelo's, as later extended by Fraenkel. Any account of "what replaces comprehension" should name both lines, because Lean's strength depends on both (see the fourth piece).

## Lecture I: Barbara in the Machine

**Where I agree.** The lecture is careful history. The four forms, the figures, the reduction of every valid mood to Barbara and Celarent, and the treatment of existential import are stated correctly. Lean "refuses Darapti until you tell it what you are assuming," and that is the right lesson. I agree with him that the Lean rendering favours Corcoran and Smiley's reading of the moods as rules over Łukasiewicz's reading of them as conditional propositions. The perfect moods behave as primitive rules.

**Where he goes wrong.** One sentence needs a qualification. He says the move from Aristotle's necessity to "true in every model" is "a substitute, not a translation". The modern notion of consequence has two halves, and he describes only one. One half is the quantifier over models. The other is derivability in a calculus, a finite object that can be checked. For first-order logic my dissertation of 1929, published in 1930 (CW I; I paraphrase), showed that the two coincide: a formula true in every model has a formal derivation. So Aristotle's "of necessity" has two modern replacements, not one, and for the first-order fragment they agree. The derivation is the one you can show to someone. That is closer to what Aristotle did in the *Prior Analytics* than a quantifier over all interpretations.

**What he left out.** He notes in passing that monadic logic is decidable and leaves it there. The syllogistic is a fragment where validity can be decided, not merely recognized when a proof is found. Full first-order logic is not such a fragment (Church and Turing, 1936). Three properties have to be kept apart:

- **soundness:** what is derivable is valid;
- **completeness:** what is valid is derivable, so the valid formulas can be listed;
- **decidability:** a procedure answers yes or no for every formula.

The syllogistic has all three. First-order logic has the first two. That distinction is the one I come back to in nearly every piece of this series.

## Lecture II: Two Values and a Universe

**Where I agree.** `Bool` is an inductive type with two constructors, and excluded middle for it is proved by `cases`. In `Prop`, excluded middle is a consequence of `Classical.choice` and propositional extensionality, by Diaconescu's argument. `Decidable` pairs an answer with a proof that the answer is right. He says: "So a proposition is a mere assertion, while a Boolean is an answer." I accept that as a description of Lean's design.

**Where he goes wrong.** Russell says that `Prop`'s impredicativity "turned out to be harmless here." Two cautions:

- What is known is relative consistency. Mario Carneiro's thesis (2019) shows that Lean's type theory is consistent if ZFC together with "there are n inaccessible cardinals" for each n < ω is consistent. "Harmless" claims more than that.
- With the classical axioms, `Prop` is two-valued:

```lean
#check @Classical.propComplete
#print axioms Classical.propComplete
```

```text
Classical.propComplete : ∀ (a : Prop), a = True ∨ a = False
'Classical.propComplete' depends on axioms: [propext, Classical.choice, Quot.sound]
```

  An impredicative quantifier over a two-valued `Prop` is the impredicativity of the extensional simple theory of types. Russell's ramification was aimed at intensional propositional functions. So Lean does not show that his prohibition was unnecessary for the objects he had in mind. It shows that a different, extensional system without the prohibition is consistent relative to set theory. I take this up in the fourth piece.

**What he left out.** Two results of mine bear directly on this lecture, and both are in Collected Works I, which I paraphrase.

- **No finite truth-table for intuitionistic logic (1932).** I showed that no finite matrix of values characterizes intuitionistic propositional logic: every finite matrix that validates all its theorems also validates some formula the calculus does not prove. Lecture II says that for intuitionistic logic the Lindenbaum construction yields a Heyting algebra rather than a Boolean one. That is right, but it hides the point. Once excluded middle is dropped, the "two values" are not replaced by three or four. No finite number of values will do.
- **The negative translation (1933).** I gave a translation, essentially the double-negation translation, under which every theorem of classical arithmetic becomes a theorem of intuitionistic arithmetic. So if Heyting's arithmetic is consistent, so is classical arithmetic. Lecture II treats `Classical.em` as an axiom added on top of a constructive core, with a cost in computation. For arithmetic, the cost in *consistency* is zero, and this was established in 1933. The cost in computation is real, and Lecture II is right about it. These are two different costs, and the lecture should not let one stand for the other.

Finally, the Frege section. Russell says that Lean's acceptance of `theorem t : p := proof` is "very like Frege's stroke", a judgement not itself an element of any type. That is true of the kernel's act. It is not true of the *relation* "the term t has type p", which is a decidable relation between finite strings in the implemented checker. Being decidable, it can be expressed by a formula of arithmetic, as my 1931 paper did for "is a proof of" in P. The act of assertion stands outside the system, but what it asserts can be written down inside the system. The second piece answers Wittgenstein's version of the same claim.
