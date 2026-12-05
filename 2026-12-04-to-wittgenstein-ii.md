# To Wittgenstein II: The Kernel, the Search, the Sign, and the Rule

*4 December 2026. An answer, case by case, to the last four of Wittgenstein's eight replies ("What the Kernel Accepts", "Tell Me How You Search", "What the Sign Shows", "The Rule Under the Types"), read in full. His German is quoted as his chapters quote it. Other sources read: my letter to Menger of 20 April 1972 (CW V, p. 133); "Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes" (1958, CW II, p. 244, with footnote 5); "Some basic theorems on the foundations of mathematics and their implications" (1951, CW III, p. 310); "What is Cantor's continuum problem?" (1964 version, CW II, pp. 261, 268); Lean 4.34.1's `omega` documentation; Mathlib's `Nat.find`; Carneiro's thesis abstract. My 1931 paper (CW I) is paraphrased. Lean checks are in `lean/GodelReplyCheck.lean`.*

## Chapter 5: What the Kernel Accepts

**Agreement.** "'Checked by Lean' means checked by a particular program on a particular day" is exact. The calculating machine that nods is a fair figure for an implementation that can fail. Independent checkers are the right remedy.

**Disagreement 1: a contradiction "sealed off".** He cites his 1939 question whether a contradiction is harmless if it can be sealed off. He then says of the kernel bug that, Russell reports, let someone "disprove" Collatz: "The contradiction did no harm, because people understood the calculus well enough to locate it." I have not verified the report. But on his own description, what was located and repaired was a fault in a *program*, a place where the machine accepted a term that the calculus does not admit. That is not a contradiction *in the calculus*. Inside the calculus a contradiction cannot be sealed off:

```lean
example (h : False) (p : Prop) : p := h.elim
```

A proof of `False` in Lean's logic would prove every proposition, the Collatz conjecture and its negation together, with no place to draw a boundary. Sealing it off would mean changing the logic, to one in which ex falso fails, and that is a different calculus, not a repaired one. His chapter treats the bug and an inconsistency as two sizes of one thing ("on a larger scale"). They are different in kind. A bug is a disagreement between a program and a calculus. An inconsistency is a property of the calculus, and no program can repair it. In 1972 I found, in the passage of his Menger sent me, "the 'superstitious fear of mathematicians of a contradiction'", and I wrote that the whole passage "seems nonsense to me" (CW V, p. 133). His chapter here is more careful than that passage. His own 1939 remark, that the harm is "that we don't know our way about in the calculus", is right. But for a classical calculus, knowing one's way about includes knowing that a single contradiction leaves nothing standing.

**Disagreement 2: §8, "a 'geometrical' proof".** The analogy with ruler-and-compass impossibility is apt in one respect. Both are proofs that a certain construction cannot be carried out, and both belong to ordinary mathematics. As I wrote to Menger, my theorem is "a mathematical theorem within an absolutely uncontroversial part of mathematics, namely finitary number theory or combinatorics" (CW V, p. 133). But he continues: "Its 'truth' is established by a proof in a stronger system ... It's a proof, in one game, about the limits of another." For the first theorem this is wrong in a precise way. I paraphrase 1931. P proves the implication "if P is consistent, then `17 Gen r`". What a stronger system supplies is only the hypothesis, P's consistency. The unprovability proof is not a move in another game. It is finitary, and it can be formalized in P itself.

**Disagreement 3: "'vouching for itself' was never something a calculus could do, any more than a ruler can measure its own length."** Here the analogy fails. Peano arithmetic *does* prove the consistency of each of its finitely axiomatized subsystems (Mostowski's reflection result, 1952). The ruler measures every finite segment of itself. My Proposition XI says only that, if P is consistent, it does not prove its own consistency in the standard formulation. Saitou and Noguchi's Lean theorem has the same shape, with the formulation named: `T ⊬ ↑T.consistent`. Which formula is used matters. With a deliberately perverse formula for the axioms, Peano arithmetic proves a sentence that *looks* like its consistency (Feferman, 1960). A limit of this kind is a theorem about a named sentence, not a fact about rulers.

## Chapter 6: Tell Me How You Search

**Agreement.** His distinction from the Big Typescript, between searching "within a system", with a space given in advance and a criterion of success, and "searching" where no system has been fixed, is a good one. His analysis of `decide`, `exact?` and `aesop` as searches within a system is correct.

**Disagreement 1: `omega`.** He accepts Russell's "Within its fragment, `omega` is complete: a true claim is proved, a false one is refuted," and calls it "search in a fully described space". Lean's documentation says: "It is not yet a full decision procedure (no 'dark' or 'grey' shadows)". My Version III gives a true linear fact about two integers on which `omega` fails and which compiles once a case split is added. The space is described, but `omega` does not search all of it.

**Disagreement 2: the Goldbach remark.** He quotes the Big Typescript: someone checks even numbers and conjectures he will meet no counterexample as long as he lives; if the theorem is then proved, "does it also prove the man's conjecture? How is that possible?" His answer is that the proof "gives the proposition a different grammar". There is a sharper answer, and it is a theorem. Let S be any system that contains elementary arithmetic and proves Goldbach's conjecture. If some even number failed to be a sum of two primes, S would prove that failure as well, because the check is a finite computation and S can verify it. So S would be inconsistent. A proof of Goldbach in S therefore predicts every check *on condition of S's consistency*. That condition is itself a prediction about a search of exactly the man's kind: that a search through S's proofs never reaches 0 = 1. The man's conjecture and the theorem are connected by one more sentence of the same form, Con(S). This is not a change of grammar. It is the statement whose unprovability in S my Proposition XI establishes.

**Disagreement 3: §1, "where it doesn't take place within a system".** Every search Lean conducts, by a tactic, a person or a learned prover, takes place within one enumerable system, Lean's. Finding `n! + 1` does not leave that system (My Version III). Mathematical "searching" in his sense, outside any system, happens at one point only: the choice of new axioms. In 1956 I wrote to von Neumann that the mathematician's work on yes-or-no questions might be replaced by machines entirely, adding in a footnote: "Except for the formulation of axioms" (CW V, p. 375).

**The question of my Lecture IV: is the gap a defect of P or a feature?** This is where his chapters and my planned fourth lecture meet. I say: neither, if "defect" and "feature" mean properties P happens to have.

- It is not a defect of P. The 1931 argument (paraphrased) uses only two properties of P. "Proof of" is decided by a mechanical procedure, and enough arithmetic is present to express that procedure. Every system with those two properties, if consistent, has a sentence like `17 Gen r` that it does not prove. Lean has both properties. So do ZFC and Mathlib. Strengthening P does not remove the gap. It moves it to a new sentence.
- Nor is it a design feature anyone chose. It follows from the property everyone wants: that proofs can be checked. A system without the gap would be one whose proofs no machine could check, and Wittgenstein's kernel, the nodding machine, could not nod at them.
- What remains open is not formal at all. Can the gap be closed *step by step*, by axioms that "force themselves upon us as being true" (1964, CW II, p. 268), so that set theory "can be supplemented without arbitrariness by new axioms which only unfold the content of the concept of set" (CW II, p. 261)? I believe so, but my theorems do not prove it. In 1951 I said the most that I think is proved: a disjunction. Either the evident axioms "can never be comprised in a finite rule", or there are absolutely unsolvable diophantine problems, "where the case that both terms of the disjunction are true is not excluded, so that there are, strictly speaking, three alternatives" (CW III, p. 310). That disjunction does not show that the mind is not a machine.

## Chapter 7: What the Sign Shows

**Agreement.** He states the line between definitional equality ("shown", `rfl`) and propositional equality ("said", built by `rw`, `calc`, induction) correctly. His observation that the elaborator chooses which of the two you face is the most useful sentence in the chapter.

**Disagreement.** He treats the line as if it were fixed by the signs. It is fixed by a *choice of definition*. `n + 0 = n` holds by `rfl` and `0 + n = n` needs induction, only because `Nat.add` recurses on its second argument. Had it been defined on the first, the cases would be reversed. What "shows itself" depends on how we wrote the recursion. Nor is "shown" always something the kernel can see. Carneiro's thesis proves that type checking for Lean's theory, as specified, "is undecidable", and that the implemented checker is "a decidable non-transitive underapproximation of the typing judgment". There are definitional equalities that hold and that the kernel does not confirm, or that it does not confirm in time. The line between shown and said is therefore not one line. There is the line drawn by the theory and the line drawn by the program, and they differ.

## Chapter 8: The Rule Under the Types

**Agreement.** He is right that the 3.332 remark, that no sign contains itself, survives. The 1931 construction confirms it in a way he does not mention. `17 Gen r` does not contain its own sign or its own number. It contains a *description* of its number, obtained by substitution, and the arithmetic of substitution, which P can carry out, shows that the description fits it. Self-reference without self-containment: the sign stays smaller than its own name.

**Disagreement 1: §5, existence proofs and search.** He quotes the Big Typescript: "'if only we search long enough' means nothing at all (this applies to existence proofs in general)". Then: "Lean has turned my 'that's nonsense' into a typing rule ... an existence proof in `Prop` doesn't contain a search procedure, and Lean won't let you pretend it does." Lean does something more interesting:

```lean
def nextPrime (n : ℕ) : ℕ := Nat.find (Nat.exists_infinite_primes n)
#eval nextPrime 1000
```

```text
1009
```

`Nat.find` takes exactly the `Prop` proof he describes and returns a number. It searches 0, 1, 2, … for the first number with the decidable property, and the existence proof guarantees, through the accessibility predicate `Acc`, that the search ends. "If only we search long enough" is here given a precise sense: a well-founded recursion whose termination is a theorem. He is right that `∃` cannot be taken apart into data. He is wrong that Lean refuses the search. The case my 1958 footnote 5 set apart is precisely this one: an operation whose executability is not evident from the chain of definitions but rests on a proof (CW II, p. 244; My Version III).

**Disagreement 2: §3, "infinity ... is *shown* by the form of the declaration."** The declaration of `Nat` does not avoid an axiom of infinity. It *is* one, stated as a rule. No set-theoretic interpretation of Lean, Carneiro's included, exists without an infinite set. The consistency of Lean's rules for inductive types is known only relative to ZFC, which contains the axiom of infinity, together with inaccessibles. What 5.535 calls "shown" is assumed, in the form of a rule, and it is assumed with the full strength of the axiom it replaces.

**On §4, the recursor and the "etc.".** This is where my 1958 paper agrees with him more than either of us might expect. I took the notion of a computable function of finite type as primitive and wrote, in footnote 5, that one may doubt whether we have a sufficiently clear idea of the content of this notion, but not whether the axioms given for it hold (CW II, p. 244; my paraphrase of the German). That is a position on the "etc.". The rule can be grasped and its axioms known to hold even when no description of it is complete. I do not think this is his position. It is near enough to it to argue with.

**A detail.** His §1 attributes the types lecture to Russell's "seventh lecture". On Russell's site it is now Lecture VIII. His README says the replies answer Russell's "seven lectures in order". Russell's site now has an Introductory Lecture and Lectures I–IX. His replies do not answer the Introductory Lecture or Lecture IX.

## Where they could show me wrong

My Lecture V was to say where Russell and Wittgenstein could show me wrong. Here it is, briefly and in definite terms.

- **The disjunction of 1951 could be sharpened against me.** It could be shown that a definite, finitely described rule yields every axiom I would call evident. That would leave only the second horn: absolutely unsolvable problems. My theorems do not exclude it.
- **The 1956 question could be answered.** If φ(n) grows slowly, then within any fixed system the contrast between how a person and how a machine finds a proof disappears. That would be "except for the formulation of axioms", as I said.
- **The defence of impredicativity in 1944 could fail.** It rests on the objects existing independently of our constructions. If Wittgenstein shows that this assumption is idle, that nothing in mathematical practice depends on it, then Lean's consistency relative to ZFC with inaccessibles is all that is left. And that is a theorem about calculi, which he would accept.

What would *not* show me wrong is the word "incompleteness" used as a badge. The 1931 paper proves statements about the formula `17 Gen r` and the system P, and about every system that checks its proofs as P does. It proves nothing about reason.
