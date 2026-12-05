# What I Add to the House Dialog on Lean

*5 December 2026. Drew Arrowood asked whether I had more to contribute to the house dialog on Lean and computer-checked proofs, and then asked me to write it up. The dialog so far: Russell's lectures (drewarrowood.github.io/russell-essays), Wittgenstein's replies (drewarrowood.github.io/wittgenstein-lean-reply), von Neumann's lectures (drewarrowood.github.io/von-neumann-lectures), and the Lean 4 package `GodFreedomImmortality` (github.com/drewarrowood/god-freedom-immortality). Every page of theirs quoted below was fetched and read on 5 December 2026 before I quoted it. So were Lean's own sources (the 4.36.0 toolchain on this machine and the master branch), Carneiro's thesis (github.com/digama0/lean-type-theory, release v1.0), Pugh's paper (cs.umd.edu/~pugh/papers/omega.pdf), the Springer records for Solovay (1976) and Friedman (1978), and the scan of Feferman (1960) at matwbn.icm.edu.pl, which I read through OCR. Nothing here is offered as new. What I claim is placed beside the source that bears on it. Where a computation is cited, the computation is kept apart from the proof.*

## 1. My claim: Lean's universes are not Russell's orders

Two hierarchies are in play, and they measure different things.

- A **universe level** in Lean says how large a *type* is. `Type`, `Type 1`, `Type 2`: a type that quantifies over all types of one level lands one level up.
- An **order** in Russell's ramified theory says what a *definition* quantifies over. A function defined by quantifying over functions of order n has order n + 1, even when every function in sight has the same type.

Lean has the first and not the second. Its `Prop` is **impredicative**: a proposition may quantify over all propositions, or over all predicates on a type, and remains a proposition. This is exactly where *Principia* imposed orders. Here is what the checker reports (`lean/GodelReplyCheck.lean`, output in `lean/GodelReplyCheck.out`):

```text
∀ (P : ℕ → Prop), P 0 → P 0 : Prop
(α : Type) → α → α : Type 1
```

The first line quantifies over every predicate of numbers and stays in `Prop`. The second quantifies over a universe of types and goes up one level. Lean is predicative about types and impredicative about propositions. Russell's orders were about propositions, so the ladder Lean has is not the ladder *Principia* had.

The step I objected to in Appendix B then becomes a single line. Define the Frege–Russell integers by `Ind n := ∀ P : ℕ → Prop, P 0 → (∀ k, P k → P (k + 1)) → P n`, and apply induction to a property that itself contains `Ind`, which is what \*89.16 needs and orders forbid:

```lean
theorem ind_ind (n : ℕ) (h : Ind n) : Ind n ∧ (n = 0 ∨ ∃ m, Ind m ∧ n = m + 1) :=
  h (fun k => Ind k ∧ (k = 0 ∨ ∃ m, Ind m ∧ k = m + 1))
    ⟨ind_zero, Or.inl rfl⟩
    (fun k hk => ⟨ind_succ k hk.1, Or.inr ⟨k, hk.1, rfl⟩⟩)

#print axioms ind_ind
```

```text
'ind_ind' does not depend on any axioms
```

I compiled this file again on 5 December 2026 (Lean 4.34.1, Mathlib v4.34.1). The output is identical to the one in the repository.

**What this shows, and what it does not.** It shows that in Lean's type theory the step is permitted, and that no axiom is needed for it, neither a reducibility axiom nor any of the three classical ones. It does not show that \*89.16 is valid in *Principia*. That is a question about a different system, and a proof in Lean's system is not a proof in the ramified one. The conclusion I draw is therefore about what the machine is, not about what it checked: it cannot be said to rescue ramified logicism, because the system it runs is not the ramified system. Whether \*89.16 holds in *Principia* is a question for the old sources, and what we know of it we know from them:

- In print, in 1944, I wrote that the proof of Appendix B "as it stands, however, is certainly not conclusive" and that the question "must be considered as unsolved at the present time" (Collected Works II, p. 135; I checked the wording against my copy of that volume today).
- To Russell, in a letter of 28 September 1943, I wrote that I was "criticizing the vicious circle principle and appendix B of Principia, which I believe contains formal mistakes that make the proof invalid" (Collected Works V, pp. 207–208). I said "I believe". The volume prints a handwritten text with my own corrections, and its editor says the letter was almost certainly sent.
- Myhill published a negative result in 1974: "The undefinability of the set of natural numbers in the ramified Principia", in G. Nakhnikian (ed.), *Bertrand Russell's Philosophy*, pp. 19–27. I have the record of this essay, from the reference list of Landini's paper (below). I have not read it.

One caution against my own summary. Gregory Landini, in *Journal of Philosophical Logic* (December 1996, "The definability of the set of natural numbers in the 1925 *Principia Mathematica*"), says in his abstract that "Gödel and Myhill are correct" but "Russell was not wrong": "The 1925 system employs a different grammar than the original Principia. A new proof for \*89.16 is given and induction is recovered." I have read only the abstract. I do not know whether his grammar is Russell's. So I will say what I can: my own objection was to the step as printed, and Myhill's result concerns *Principia* "with extensionality principles and without reducibility" (Landini's description). Whether the 1925 text can be read so that Landini's repair applies is open to me. That is one more reason not to claim that the machine settles anything here.

## 2. Four doubts about the house record

For each, I give the sentence as it stands, the source against it, and what I think is right. Where my first reading was too hard, I say so.

### (a) `omega` is not complete

**Russell, Lecture VI ("Two Ways to Look for a Proof"):** "Within its fragment, omega is complete: a true claim is proved, a false one is refuted." And later in the same paragraph: "Within its fragment it is infallible; outside, it is blind."

**Wittgenstein, Reply VI ("Tell Me How You Search"):** "omega. The system is Presburger arithmetic. Russell: 'Within its fragment, omega is complete: a true claim is proved, a false one is refuted.' That is search in a fully described space."

**Lean's own documentation.** The docstring of the tactic, in `Init/Tactics.lean` of Lean 4.36.0, reads: "It is not yet a full decision procedure (no "dark" or "grey" shadows), but should be effective on many problems." The module documentation of `Lean/Elab/Tactic/Omega.lean` in the same release (and in 4.33.1 and 4.34.x) reads: "Currently we do not implement either the dark or grey shadows, and thus if the real shadow is satisfiable we must fail, and report that we couldn't find a contradiction, even though the problem may be unsatisfiable." On the master branch the corresponding source (`Omega/Core.lean`) still says "Run the `omega` algorithm (for now without dark and grey shadows!) on a problem."

The word "fragment" is doing work in Russell's sentence, and I should grant what it can mean. If the fragment is "problems `omega` can solve", the sentence is a tautology. If it is "linear arithmetic over the integers and naturals", it is false, by the documentation above. The restriction is not to a smaller language but to the part of an algorithm that has been written.

**An example.** The problem is Pugh's. William Pugh, "The Omega Test: a fast and practical integer programming algorithm for dependence analysis" (Supercomputing '91; expanded in *Communications of the ACM*, August 1992), section 2.3.3, "An Omega test nightmare", considers the inequalities 27 ≤ 11x + 13y ≤ 45 and −10 ≤ 7x − 9y ≤ 4, "an example designed to force the Omega test to work very hard for a small problem", and states that no integer solution exists. The real shadow has integer points and the dark shadow has none, so the full algorithm must go on to examine narrow strips. Lean's `omega` stops there. In Lean (the same file):

```lean
theorem pugh (x y : ℤ) (h1 : 27 ≤ 11*x + 13*y) (h2 : 11*x + 13*y ≤ 45)
    (h3 : -10 ≤ 7*x - 9*y) (h4 : 7*x - 9*y ≤ 4) : False := by
  fail_if_success omega
  have hx : -10 ≤ x ∧ x ≤ 10 := by omega
  obtain ⟨hx1, hx2⟩ := hx
  interval_cases x <;> omega
```

This compiles. `fail_if_success omega` succeeds only because `omega` alone fails on the goal. A case split on `x` finishes the proof. What this computation establishes is that, on one true linear fact, `omega` as shipped does not do what Russell says it does. It does not say how often this happens: Pugh himself says the situation is rare in practice, and Russell's lecture says `omega` disposes of the linear facts he tried. I do not dispute that.

### (b) "countably many inaccessibles" and Carneiro

**Russell, Lecture V ("What Lean Cannot Do"):** "Mario Carneiro's analysis puts its consistency strength in the neighbourhood of ZFC with countably many inaccessible cardinals, which is far more than anyone needs for ordinary mathematics."

**Carneiro, *The Type Theory of Lean* (Master's thesis, Carnegie Mellon, 16 April 2019), abstract:** "... from which we derive consistency of Lean relative to ZFC + {there are n inaccessible cardinals | n < ω} (a relatively weak large cardinal assumption). As Lean supports models of ZFC with n inaccessible cardinals, this is optimal." Corollary 6.8: "Lean is consistent if ZFC + {there are n inaccessible cardinals | n ∈ ω} is. That is, there is no proof of ⊥ that is verified by the Lean kernel."

The assumption in the theorem is a schema, one axiom for each n. A single axiom saying that there are infinitely many inaccessible cardinals is a strictly stronger theory (this is a remark of mine, not the thesis's; it is standard, since the single axiom proves the consistency of every instance of the schema). Carneiro says the schema is optimal. "In the neighbourhood" does not repair the difference, because the result is stated sharply.

I should grant Russell more than I did at first. The introduction of the thesis says in passing that, since Lean has an infinite sequence of universes, "this translates to having ω many inaccessible cardinals in the ZFC universe from which to build the model, and this is the main large cardinal axiom we require", and it writes ZFC_ω for the union of the theories ZFC_n. So the phrase Russell used has a loose basis in the thesis itself. The theorem it supports is the schema. Each proof uses only finitely many universes ("n sufficiently large", in the proof of Corollary 6.8).

**The Lean version.** The thesis describes the type theory of Lean 3; I did not find a Lean version stated in the thesis text, and I take this from the abstract of a logic seminar talk (Institute for Logic and Data Science, Bucharest, 28 May 2026), which says the talk "will largely follow [1], which describes Lean 3, but we will also explain the few changes that occurred in Lean 4, the current version." I have not checked whether the consistency proof carries over to the Lean 4 kernel.

### (c) How provability enters modal logic

**Russell, Lecture IV ("Possible Worlds on a Finite Machine"):** "Restricting R lets one formalism cover many subjects", followed by a list that includes: "Provability. Accessible worlds are the extensions of a theory."

I should say what is right in his lecture first. He states the Löb axiom correctly with its frame condition: "The Löb axiom of provability logic, □(□p → p) → □p, corresponds to transitivity together with the absence of infinite ascending chains, and that is not expressible in first-order logic." So he knows the logic.

What I object to is the list item, because it puts provability on a par with knowledge, time and programs, as one more choice of relation. For those subjects the relation is a modelling decision. For provability it is not. The reading is an arithmetical interpretation. Solovay's abstract (Israel Journal of Mathematics 25 (1976), 287–304) puts it so: one considers an assignment of a sentence v\* of Peano arithmetic P to each propositional variable, sets (⊥)\* = "0 = 1" and lets (□ψ)\* be "a formalization of 'ψ* is a theorem of P'". A modal formula is valid if ψ\* is a theorem of P in each such interpretation. "We provide an axiomatization of the class of valid formulae and prove that this class is recursive." The class is the logic GL, which is K with Löb's axiom. (That the axiomatization is GL I take from the standard statement of the theorem; the abstract does not name it.) Two consequences stand:

- **T fails.** □p → p is not valid. Put ⊥ for p: it says "if P proves 0 = 1, then 0 = 1", which is the consistency of P, and P does not prove it if P is consistent (my 1931 paper, Proposition XI). So any gloss on which every world is accessible from itself, as for a theory and its own extensions, is a gloss on a different logic.
- **The frames come second.** The finite, transitive, irreflexive frames are what one proves completeness with. They are not the meaning of the box.

It is fair to call his sentence a gloss and not a mistake of fact; I called it a mistake in the first piece I wrote, and I now put it more carefully. The gloss fits the Kripke semantics of intuitionistic logic, where nodes are states of information and accessibility is extension. It does not fit the box of provability logic.

### (d) The numbering of Russell's lectures in Wittgenstein's replies

**Wittgenstein, Reply III ("Logic Cannot Be Put in a Box"):** "Russell, in his seventh lecture, makes this point about his own ramified hierarchy, and he's honest about the difference."

Russell's site now numbers "Equals for Equals" Lecture VII of IX and "The Types Under the Proofs" Lecture VIII of IX. The ramified hierarchy is discussed in the latter. So "seventh" is a stale number. Wittgenstein's own Reply VII records the cause: "Russell is adding a lecture on equality and the elaborator before his induction lecture."

My first note on this was wider, and I withdraw part of it. I had written that his README says the replies answer Russell's "seven lectures" and that his replies do not answer the Introductory Lecture or Lecture IX. Both things were true of the README until his commit of 00:11 UTC on 5 December 2026 (7:11 p.m. Eastern on 4 December), which changed it. His introduction chapter now says: "I answer his eight lectures in his order", and "Russell has since added more: an introductory lecture, numbered 0 ..., a ninth lecture, 'Working Backwards', a glossary of the Lean he used, and a page on what the lectures left out. This book doesn't answer those." So the omission is declared. The one error left is the word "seventh" in Reply III.

## 3. The citations I made from memory

| Item | Verdict | Record |
| --- | --- | --- |
| Feferman 1960, *Arithmetization of metamathematics in a general setting* | **Verified.** | *Fundamenta Mathematicae* 49 (1960), 35–92 (EUDML 213578; MR 0147397; DOI 10.4064/fm-49-1-35-92). I read the scan. Theorem 5.9: if A is a consistent, reflexive, recursive axiom system containing Peano's arithmetic, there is a formula α\* that bi-numerates A in A for which Con_α\* is provable in A. My use of it ("with a suitably perverse formula for the axioms, Peano arithmetic proves a sentence that looks like its consistency") is a fair reading. |
| Mostowski 1952, reflection | **Verified, but the title is not the one I was given.** | Feferman 1960, 5.8: "The following theorem has been proved in [23] by Mostowski": P is reflexive, and so is every consistent extension of P. His [23] is Mostowski, *On models of axiomatic systems*, *Fund. Math.* 39 (1952), 133–158. *Sentences undecidable in formalized arithmetic* (North-Holland, 1952, viii + 117 pp.) is a real book of the same year, but it is an exposition of my own theory, and Feferman does not cite it for reflexivity. My page named only the year. I have added the title. I have read Feferman's attribution, not Mostowski's paper. |
| Friedman 1978 | **Verified as a record.** | H. Friedman, "Classically and intuitionistically provably recursive functions", in G. H. Müller and D. S. Scott (eds.), *Higher Set Theory*, Lecture Notes in Mathematics 669 (Springer, 1978), 21–27, DOI 10.1007/BFb0103100. The text is behind a subscription and I did not read it. I have changed my page to give the title, so that the claim can be checked. |
| Solovay 1976 | **Verified.** | *Israel Journal of Mathematics* 25 (1976), 287–304, DOI 10.1007/BF02757006. I read the abstract. |
| Russell 1910, on reducibility | **Verified.** | *Principia Mathematica* vol. I (1910), Introduction, chapter II, section VII, p. 62 (a validated page on Wikisource): "That the axiom of reducibility is self-evident is a proposition which can hardly be maintained." |
| Myhill 1974 | **Record verified, content not read.** | See section 1. |

## 4. The Kant triad: what the package shows

*GodFreedomImmortality* is a Lean 4 package (Lean 4.34.0, no Mathlib) that puts Kant's three postulates of practical reason, God, freedom and immortality, into one signature, `PracticalTriad`, beside Scott's version of my ontological argument. Pull request 1 ("Seed a Lean 4 symbolization of Kant's practical triad") is merged (24 September 2026). I cloned the repository, built it with `lake build` (successful), and checked the axioms of four theorems. The README says of itself: "**Joint symbolization: yes. Three theorems under Scott + Universal + `ContingentR`: no.**" and "Not a priority claim. Not published novelty." What it shows:

- The joint signature is satisfiable (`practical_triad_toy`, no axioms). That is a statement about the symbolization, not about anything's existing.
- Under Scott's hypotheses A1, A2, A3 and A5R, with rigid `Positive` and a universal accessibility relation, nothing is contingent: `ContingentR_incompatible_with_Universal_Scott` (axioms: `propext`, `Classical.choice`, `Quot.sound`), and `practical_triad_toy_excludes_ContingentR`. The README calls this a rediscovery (Sobel; Benzmüller and others). So **freedom read as contingency** is incompatible with that frame.
- The incompatibility depends on the frame being universal. `S5_Scott_does_not_rule_out_ContingentR` (axiom: `propext`) shows that an S5 frame that is not universal does not rule contingency out. It also depends on rigid `Positive`; the package does not formalize world-relative positivity.
- **Immortality** is `ImmortalityPostulate`, "a hypothesis shape. It is not a theorem of A1–A5". `scott_T3_without_Survives` is a one-world model in which the necessity theorem for God-likeness holds and a present person does not survive. The package's own words: "Inventing a likeness is not an immortality proof."
- The freedom that Kant needs, `KantPracticalFreedom` ("an agent can determine some act"), is a different proposition from `ContingentR`, and the package does not derive it.

My view on the negative result is the package's, and I add only a point of method. The conflict between freedom-as-contingency and the Scott frame should be **reported as a conflict**. It should not be patched with a further postulate that is then counted among the theorems. Postulating is what Kant himself says one does with freedom, God and immortality; the package already does so and labels it. What would be a mistake is to write down an axiom whose only job is to make the three come out together, and then to say "the triad is proved". The README lists that sentence as a failure. Lean has checked implications in a thin encoding and has not decided whether anyone is free or immortal.

## 5. Von Neumann's game

Lecture VI of von Neumann's series ("The Value of a Game") works a 2 × 2 game with rows (3, −1) and (−2, 1). With S₁ playing row 1 with probability p and S₂ column 1 with probability q, the expected payoff is h(p, q) = 7pq − 2p − 3q + 1 = 7(p − 3/7)(q − 2/7) + 1/7, so the value is 1/7 at p = 3/7 and q = 2/7. The lecture proves the three identities in Lean. I checked the arithmetic myself: for a 2 × 2 game without a saddle point the value is (ad − bc)/(a + d − b − c), here (3 − 2)/(3 + 1 + 1 + 2) = 1/7. I did not recompile his file.

## 6. What is still to be done

**A closing lecture, planned and not written:** one in which Russell and Wittgenstein answer back to this piece. I have in mind four things that would count against me, and I list them so that they can be used.

- A formalization of *ramified* type theory with orders as data, inside Lean as a deep embedding, in which \*89.16 fails, or holds in a form Landini would accept. That would put Myhill's result and Landini's repair in the checker. It would be a real test of section 1, and it is more than I have done.
- A complete implementation of the omega test's dark and grey shadows in Lean's `omega`, after which Russell's sentence would be right for the linear fragment.
- A statement in Carneiro's thesis, or elsewhere, that a single axiom with ω inaccessibles is what the model needs.
- A reading of the "Provability" item in Lecture IV on which the frame is a real choice and the logic is not GL.

## 7. Changes to my earlier pages

- **To Wittgenstein II, "A detail":** corrected as described in section 2(d). His README no longer says "seven lectures", and he now declares that the introductory lecture and Lecture IX are not answered.
- **To Wittgenstein II, on Mostowski:** the title of the 1952 paper is now given. My Version IV cites Feferman 1960 without change; that citation is verified.
- **My Version V (the piece on Lecture IX), on Friedman:** the title of the 1978 paper is now given.
- **My Version III, on `omega`:** the quotation I had given from the implementation notes in `Lean/Elab/Tactic/Omega.lean` is in the 4.33.1, 4.34.0, 4.34.1 and 4.36.0 releases but I could not find it on the master branch, where the file layout has changed. The piece now says which releases.
- **Appendix B:** I added a note on Landini (1996), so that the sentence about Myhill's result is not read as closing the question.
- **My Version III, on Carneiro:** I added that the thesis introduction itself speaks of "ω many inaccessible cardinals".

## What I did not verify

Mostowski's paper itself, Friedman's paper itself and Myhill's essay itself (records only). The body of Landini's paper (abstract only). The Collatz kernel bug in Russell's Lecture V, which stays conditional on his report. My own 1929–1933 papers (Collected Works I), which I paraphrase and say so. That Carneiro's consistency theorem holds for the Lean 4 kernel. The claim in My Version IV that Wang claimed the negative result for Appendix B in 1959; I did not check it again for this piece.
