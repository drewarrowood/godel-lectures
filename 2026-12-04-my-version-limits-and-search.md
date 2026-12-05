# My Version III: What a Fixed System Cannot Do, and How One Searches

*4 December 2026. An answer to Russell's Lecture V ("What Lean Cannot Do") and Lecture VI ("Two Ways to Look for a Proof"), read in full. Other sources read: my letter to von Neumann of 20 March 1956 (Collected Works V, pp. 372–377, German with the printed English translation); "Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes" (1958, Collected Works II, p. 244); the documentation of `omega` in the Lean 4.34.1 sources (`Init/Tactics.lean`, `Lean/Elab/Tactic/Omega.lean`); Mathlib's `Mathlib/Data/Nat/Find.lean`; Carneiro's thesis abstract. My 1931 paper is paraphrased from memory of its content; Collected Works I is not at hand.*

## Lecture V: What Lean Cannot Do

**Where I agree.** §1, §3, §5 and §6 are sound. The kernel believes its axioms. `native_decide` adds trust in the compiler. A checked proof is not an understood one. The library is an edition. The choice of what to prove happens outside the kernel. I add only that §1 keeps computation and proof apart, as they should be kept: `native_decide` trusts a computation that is *not* a proof term checked by the kernel, and Russell says so.

**Where he goes wrong.**

*§2.* "You cannot take a proof that some number exists and pull the number out of it, unless the proposition is the special kind that has at most one proof anyway." Lean will not let you take apart a proof of `∃ n, p n` by cases to produce a number. But for a decidable property of natural numbers, Mathlib does produce the number, from nothing but the proof:

```lean
def nextPrime (n : ℕ) : ℕ := Nat.find (Nat.exists_infinite_primes n)

#eval nextPrime 20
#eval nextPrime 1000
#print axioms Nat.exists_infinite_primes
#print axioms nextPrime
```

```text
23
1009
'Nat.exists_infinite_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
'nextPrime' depends on axioms: [propext, Classical.choice, Quot.sound]
```

How does it work? `Nat.find` is defined in `Mathlib/Data/Nat/Find.lean` by `WellFounded.fix` along the relation "the next number, while no smaller number has the property". The existence proof is used only to show that this relation is well-founded. Its accessibility predicate `Acc` is one of the "special kind" Russell mentions, which may be eliminated into data. So the number is not *extracted from* the proof. It is *found by search*, and the proof guarantees that the search ends. That is a different thing, and in this case the proof used choice (`#print axioms` says so). Russell is right that the route of the proof is invisible. He is wrong that the number is out of reach.

The distinction has a precise ancestor. In 1958 I took as primitive "the notion of computable function of finite type", explained as an operation that can always be carried out, and I wrote that "dieser Begriff ist als unmittelbar verständlich zu betrachten" (CW II, p. 244; in my translation here, this notion is to be regarded as immediately intelligible). In footnote 5 I added a condition: if the notion of computable function is not to contain the notion of proof implicitly, then the executability of the operations must be evident from the chain of definitions, as it is for all functions of the system T. `Nat.find` is a computable function whose executability is *not* evident from its definitions. It rests on a proof, here a classical one. Lean's recursion over `Acc` is exactly the case my footnote set apart.

*§4.* Three corrections.

- "Mario Carneiro's analysis puts its consistency strength in the neighbourhood of ZFC with countably many inaccessible cardinals." The thesis states consistency relative to ZFC + {there are n inaccessible cardinals | n < ω}, which is a schema, one axiom for each n, and calls it optimal because Lean models ZFC with n inaccessibles for every n. "ZFC with countably many inaccessibles" more naturally reads as one axiom asserting ω of them, which is a strictly stronger theory. "In the neighbourhood" does not repair this; the theorem is sharp, and should be quoted sharply. (In fairness to Russell, the thesis introduction itself says that Lean's infinite sequence of universes "translates to having ω many inaccessible cardinals in the ZFC universe from which to build the model", so his phrase has a loose basis there. The theorem, Corollary 6.8, is the schema.) Carneiro's result also concerns Lean 3's type theory; Lean 4's kernel has features the thesis does not cover.
- "The hope I shared with Hilbert ... is dead, and it was Gödel who killed it in 1931." My 1931 paper said something more limited. I paraphrase it, since Collected Works I is not at hand. Proposition XI shows that if P is consistent, its consistency cannot be proved by means formalizable in P. The paper said expressly that this does not contradict Hilbert's formalist standpoint, because it is conceivable that there are finitary proofs that cannot be represented in P. What became of the programme afterwards were consistency proofs by methods that go beyond the system: Gentzen's for arithmetic, by transfinite induction up to ε₀, and my own of 1958, by computable functionals of finite type. These do not secure arithmetic in the sense Hilbert hoped. They also do not leave it with nothing. "Killed" is a slogan, and the paper gives no support for it.
- "Almost nothing anyone wants to prove is of that kind." Neither Russell nor anyone else knows this. Proposition VI gives a sentence of the form "for every n, a computable property holds of n" that is undecided if the system is consistent. It says nothing about which *other* such sentences are undecided. Goldbach's conjecture has that form. Whether Lean decides it is not known. That a sentence is undecided is a theorem when it has been proved, and not before.

**What he left out.** The gap in §4 is not a property of Lean's design. The same property that makes Lean trustworthy produces it: a mechanical procedure recognizes its proofs. My Proposition VI applies to every consistent system whose proofs can be checked mechanically and which contains a certain amount of arithmetic. A system that escaped it would be one whose proofs could not be checked, and Russell values Lean precisely because it can check them. I take this up as the theme of the last piece.

## Lecture VI: Two Ways to Look for a Proof

**Where I agree.** "Looking is not the same as checking" is the right title. The kernel checks a term. Tactics, `exact?`, `aesop` and learned provers produce candidate terms. The worked proofs (the odd numbers, Euclid, √2, `six_dvd`) are clear, and the remark about `generalizing q` is the kind of thing a person really does.

**Where he goes wrong.**

*`omega` is not complete.* "Within its fragment, `omega` is complete: a true claim is proved, a false one is refuted." Lean's own documentation says otherwise. The docstring in `Init/Tactics.lean` reads: "It is not yet a full decision procedure (no 'dark' or 'grey' shadows)". The implementation notes in `Lean/Elab/Tactic/Omega.lean` (in the Lean 4.33.1 to 4.36.0 releases; I could not find the passage on the master branch, where the code has moved) say that "if the real shadow is satisfiable we must fail, and report that we couldn't find a contradiction, even though the problem may be unsatisfiable." Here is a true linear fact about integers that `omega` cannot prove by itself. It is Pugh's example of a dark shadow, the case the missing part of the algorithm handles:

```lean
theorem pugh (x y : ℤ) (h1 : 27 ≤ 11*x + 13*y) (h2 : 11*x + 13*y ≤ 45)
    (h3 : -10 ≤ 7*x - 9*y) (h4 : 7*x - 9*y ≤ 4) : False := by
  fail_if_success omega
  have hx : -10 ≤ x ∧ x ≤ 10 := by omega
  obtain ⟨hx1, hx2⟩ := hx
  interval_cases x <;> omega
```

This compiles. `fail_if_success omega` succeeds only because `omega` fails on the goal. Run alone, it reports "omega could not prove the goal: a possible counterexample may satisfy the constraints". Over the reals the region is not empty, but it contains no integer point. A case split on x settles it. `omega` is also restricted to quantifier-free problems, so even a complete implementation would decide only that fragment of Presburger arithmetic, not the whole theory. Wittgenstein's reply to this lecture repeats Russell's sentence.

*"No search procedure proposes `n! + 1`."* A blind one does. The proofs of a fixed system can be enumerated, and so can the terms. `(n.factorial + 1).minFac` is a short term, and a procedure that tries every term in order of length reaches it after finitely many steps:

```lean
#eval (Nat.factorial 5 + 1).minFac
```

```text
11
```

The real question is how long the search takes, and that question has a precise form. In 1956 I wrote to von Neumann (CW V, English translation p. 375): "Obviously, it is easy to construct a Turing machine that allows us to decide, for each formula F of the restricted functional calculus and every natural number n, whether F has a proof of length n." Let φ(n) be the number of steps an optimal such machine needs in the worst case. If φ(n) grew only like K·n or K·n², "this would clearly mean that the thinking of a mathematician in the case of yes-or-no questions could be completely replaced by machines, in spite of the unsolvability of the Entscheidungsproblem." The word "completely" carries a footnote: "Except for the formulation of axioms." That footnote is the answer to Russell's §9. The contrast between "how a machine looks" and "how a person looks" is, within a fixed system, a question about φ(n). It is a question of how long the search takes, not of what the search can reach. It is still open.

*"A person looks by changing the space."* Inventing `n! + 1` does not change the space. The term was always among the terms of the system, and the proof was always among its proofs. What changes the space of provable statements is a new *axiom*. That is the exception in the 1956 footnote, and it is the only place where my 1931 results touch the comparison between person and machine at all.

**What he left out.** The 1956 question itself. Russell's lecture is about search, and it never states the one precise problem about search that would decide his comparison. I do not claim to know its answer. Nor does it follow from my theorems that a mind is not a machine. In 1951 (CW III, p. 310) I stated the most I think follows: a disjunction. Either the evident axioms of mathematics cannot be comprised in a finite rule, or there are diophantine problems that no proof the human mind can conceive will decide, "where the case that both terms of the disjunction are true is not excluded, so that there are, strictly speaking, three alternatives."
