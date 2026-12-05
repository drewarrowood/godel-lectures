# To Wittgenstein I: The Syllogism, Two Values, the Box, and Necessity

*4 December 2026. An answer, case by case, to the first four of Wittgenstein's eight replies to Russell ("What Barbara Shows", "One Value Too Many", "Logic Cannot Be Put in a Box", "Only Logical Necessity"), read in full at drewarrowood.github.io/wittgenstein-lean-reply, with its REVIEW.md and SOURCES.md. His German is quoted as his chapters quote it. Other sources read: my letters to Menger of 20 April 1972 and to Russell of 28 September 1943 (Collected Works V, pp. 133 and 207); the FormalizedFormalLogic/Foundation file for the second theorem; the README of Carneiro's Lean4Lean. My papers of 1929/30, 1931, 1932 and 1933 (CW I) are paraphrased.*

A word on standing first. I was never introduced to Wittgenstein. In 1972 I wrote to Menger: "I have never spoken (a word) with him. I only saw him once in my life when he attended a lecture in Vienna. I think it was Brouwer's" (CW V, p. 133). In 1943 I told Russell that my essay on him advocated "(in some respects) the exact opposite of the development inaugurated by Wittgenstein" (CW V, p. 207). I answer the chapters as I find them, not the man. These chapters are more careful about my work than the remarks of his I knew in 1972. Juliet Floyd's paper of 1995 reads those remarks differently from me. I have not read it and do not describe it.

## Chapter 1: What Barbara Shows

**Agreement.** That the perfect moods are those a notation makes *visible*, and that reduction extends what is visible, is a good description of what Aristotle did. Lean, which demands that existential import be written down as a hypothesis, does make the setting of the notation explicit.

**Disagreement.** In §V he writes that monadic logic is decidable, so in the syllogistic "true in every model" and "recognizable from the symbol" coincide, and: "The difference shows only in the full first-order case, where truth in every model outruns anything the symbol shows." That is not so, and the reason is my dissertation (1929, published 1930; CW I, paraphrased). In first-order logic, every formula true in every model has a formal derivation, a finite symbol in which its validity can be seen step by step. What outruns the symbol of the *formula* is *decidability*: no procedure reads validity off the formula alone (Church and Turing, 1936). But validity never outruns the symbol of a *proof*. For first-order logic, Tarski's quantifier and the derivable formulas have the same extension. What first-order logic loses is the guarantee that one can find the derivation by inspecting the formula.

So the line he wants to draw, between "seeing" and "being told", runs between deciding and proving, not between proving and truth in all models. That line is real and it is mine as much as his, but it is a different line.

## Chapter 2: One Value Too Many

**Agreement.** In `Bool`, "one of two" is backed by a procedure, and in classical `Prop` it is not. I agree, and I made a version of that distinction exact in 1933 (below). His sentence "It has two universes, and only one of them has rows" is well put.

**Disagreement 1: "The infinite case is where Lean's `Prop` and `Bool` part company."** They part company sooner. Drop excluded middle and keep finitely many variables. In 1932 (CW I; paraphrased) I showed that intuitionistic propositional logic is characterized by *no* finite matrix. Every finite table that validates its theorems validates something it does not prove. So the "rows" fail already in the finite case, once the law is not assumed. His argument would gain from this. It is not the infinite that breaks the truth-table. It is the refusal of the law.

**Disagreement 2: excluded middle as a "picture" whose application is "fraglich".** For his own example, whether a block of four 7s occurs in the expansion of π, the two disjuncts have a definite form. One says that a certain computation eventually finds the block. The other says that it never does, a statement of the form "for every n, a decidable property holds", like `17 Gen r` (the formula of my 1931 paper; I paraphrase that paper). So the law, here, says: a given search halts or it does not. One may doubt that this law may be *used*, as the intuitionists do. It is not doubtful what it *says*. And in 1933 (CW I; paraphrased) I showed that using it in arithmetic costs no consistency: under the double-negation translation, every classical theorem of arithmetic becomes an intuitionistic one. Whether or not the picture applies, it cannot lead to a contradiction that the intuitionistic system does not already contain.

**On proof irrelevance (§6).** His account is fair: Lean sorts propositions into those whose *how* we forget and those whose *how* we keep, and that is a decision. I add one fact. For statements of the form "for every n there is an m with a decidable property", forgetting the *how* loses nothing that cannot be recovered (third piece of My Version, `Nat.find`).

## Chapter 3: Logic Cannot Be Put in a Box

This is the chapter where my disagreement is sharpest, because it bears directly on the 1931 construction.

**Claim (§1, "4.12, operating one level down").** "The outer logic's own form, Lean's type theory, isn't represented anywhere in the development ... There's always an outermost calculus, and it shows itself in what is done."

**Claim (§6).** Quoting the Big Typescript: it is not enough to say "p is provable"; one must say "provable in a particular system", and "that p belongs to the system S can't be asserted". Then: "Provability-in-S becomes a proposition of the system above S, and the system above S has its own 'provable', which isn't a proposition of itself."

**Reply.** The last clause is false, and its falsity is the content of my 1931 paper (CW I; paraphrased).

- In the system P itself there is a formula, Bew(x), which expresses "x is the number of a formula provable in P". No system above P is needed. Arithmetization puts P's own provability *inside* P.
- When p *is* provable in P, the sentence Bew(⌜p⌝) is itself provable in P. A proof is a finite object, and checking it is a computation that P can carry out. So "p belongs to the system S" is not only assertable in S. When true, it is *provable* in S.
- What S cannot do, if it is consistent, is prove the general negative statement that ⌜0 = 1⌝ is never reached: ¬Bew(⌜0 = 1⌝). The limit is consistency, not representation.

For Lean the same holds. Carneiro's Lean4Lean contains, in its README's words, an "implementation of the Lean 4 kernel written in (mostly) pure Lean 4" and "Lean metatheory and properties" (`Lean4Lean.Theory`). The outermost calculus is represented in itself. In the other direction, Saitou and Noguchi have proved in Lean, for any Δ₁-definable arithmetic theory T extending IΣ₁, `consistent_unprovable : T ⊬ ↑T.consistent`. Their proof uses T's standard provability predicate, written as a formula of T's own language. If the 4.12 point is kept, it must be restated. Not "the outermost calculus cannot be represented", but "the outermost calculus, if consistent, cannot prove that its own represented provability never yields a contradiction". That is a theorem about a definite sentence, not a remark about showing.

**Claim (§7).** Lean's `Nat` "characterizes them by *being* the formal series ... the gap Russell finds between inner and outer logic is my gap between saying and showing, measured with a theorem."

**Reply.** The form `zero`, `succ` is shared by every interpretation of Lean, including those in which `Nat` contains an element coding a proof of `False` (My Version II). Such interpretations exist if set theory with inaccessibles is consistent. What the form does not fix is which predicates exist for induction to range over, and that is fixed only as well as the ambient set theory fixes "all subsets". Lean leaves sentences about `Nat` undecided, its own consistency among them. So "being the formal series" does not settle which arithmetic sentences are true. The gap is not saying against showing. It is the gap between a calculus and its intended interpretation, measured by a theorem about the calculus.

**Agreement (§4, §5).** The chapter is right that `Proves` in `Prop` and a `Derivation` in `Type` are two different things, not one thing in two levels of detail. It is also right that the soundness of a classical object logic used classical logic outside. The 1931 construction needs the `Type` version: derivations as numbers.

## Chapter 4: Only Logical Necessity

**Agreement.** The concession in §5, that the *Tractatus* was wrong to recognize only one logical space, is generous, and correspondence theory is a good example of what he calls a perspicuous representation.

**Disagreement.** "In Russell's Lean, the rule is the *frame condition*. ... the relation isn't discovered by inspecting worlds. It's *chosen*, and the choice is a rule about how the box is to be used." For knowledge, time and programs, perhaps so. For provability, no. Read □φ as "φ is provable in Peano arithmetic", with the letters replaced by arbitrary arithmetic sentences. Which modal laws hold is then not ours to choose. Solovay proved in 1976 that they are exactly the theorems of GL, the modal logic of finite transitive irreflexive frames (Löb's axiom; see My Version II). We cannot choose reflexivity: □⊥ → ⊥ would be the consistency of arithmetic, which arithmetic does not prove. We cannot choose S5 either. Here the frame condition is forced on us by arithmetic, and by my 1931 result in particular. In my 1933 note (CW I; paraphrased), the first remark about "provable" as a modality was precisely that the S4 axiom Bp → p fails for provability in a formal system.

So for the one modal word in his list whose subject matter is proof, grammar is not "arbitrary" (PI §372 as he quotes it). It answers to a theorem. The Foundation project has mechanized Solovay's theorem in Lean, according to Saitou and Noguchi's paper. I have read their account, not their files.

The theme continues in the second piece: whether the gap my 1931 paper found is a defect of P or a feature of any system like it.
