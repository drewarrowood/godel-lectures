# My Version V: Working Backwards, and What the Lectures Left Out

*4 December 2026. An answer to Russell's Lecture IX ("Working Backwards") and to his reference page "What the Lectures Left Out" (17 gaps), read in full. Lean checks are in `lean/GodelReplyCheck.lean` (Lean 4.34.1, Mathlib v4.34.1). My papers of 1931 and 1933 are in Collected Works I, not at hand, and are paraphrased.*

## Lecture IX: Working Backwards

**Where I agree.** Pappus's distinction between analysis and synthesis is the right frame. `apply`, `refine ?_`, `suffices` and `sorry` let you write the analysis and have it checked as you go. That is new, and it is good. Russell's Euclid, rebuilt from the goal, shows something the forwards proof concealed: the fact n! + 1 ≠ 1 is needed twice. His advice to read `#print axioms` on every theorem is correct.

**Where he goes wrong.** He says of `#print axioms`: "the list over-reports. It tells you what the proof happened to use, not what the argument needed." The first sentence of that is a little unfair to the tool and the second leaves out the interesting part.

- The tool reports a definite syntactic fact: which axioms the finished term mentions, through all its constants. It never claimed to report anything else.
- "What the argument needed" is a question about *every possible proof* of the statement, not about this one. In general, nothing that inspects the one term can answer it. Whether some proof avoids `Classical.choice` is itself a question of the form "there exists a proof such that …".
- For one large class of statements the question has a definite answer, and Euclid belongs to it. The theorem has the form "for every n there is a p with a decidable property". For such statements, a proof in classical arithmetic can always be converted into a constructive one. This follows from the negative translation of 1933 (which I paraphrase; CW I) together with later work, the interpretation of 1958 or Friedman's translation of 1978 ("Classically and intuitionistically provably recursive functions", in *Higher Set Theory*, Lecture Notes in Mathematics 669, pp. 21–27). So the `Classical.choice` in Euclid's axiom list costs nothing in constructive content. Lean shows the content directly: `Nat.find` computes the prime from the classical proof (`nextPrime 1000` evaluates to `1009`; see the third piece).

There is one thing `#print axioms` cannot report. It cannot list the system's consistency, because consistency is not an axiom of the system and cannot be added as one without making a new system. Every line that says "depends on axioms: [...]" carries an unprinted condition: *if those axioms, with Lean's rules, are consistent*. By my Proposition XI, Lean cannot print that condition as one of its own theorems.

**What he left out.** The negation section (`push Not`, `by_contra!`, `contrapose!`) treats these as tactics. They are where classical logic enters most proofs. `¬ ∀ x, P x` becomes `∃ x, ¬ P x` by a classical lemma. For a decidable property over a bounded range, the same step is constructive. The tactic does not tell you which case you are in. `#print axioms` tells you only afterwards, and only for the whole theorem.

## What the Lectures Left Out

Russell's list is a list of things a person needs to write long proofs in Lean. As a list for that purpose I have nothing to add. What I can add is what each gap means for the questions this series is about: proof against computation, relative consistency, and precise syntax. Every one of the seventeen gets a line.

| # | Gap | My comment |
|---|---|---|
| 1 | `apply`, `suffices`, `use`, `specialize` | Analysis written down and checked. Covered above. |
| 2 | `sorry`, `#print axioms`, `sorryAx` | `sorryAx` is an axiom that proves every proposition. A theorem whose list contains it has been proved from an inconsistent assumption. That is why the list must be read every time. It is the only place where "relative to which axioms" gets printed. |
| 3 | `push Not`, `by_contra!`, `contrapose!` | In general this is where classical logic enters (above). The tactics do not distinguish the decidable case. |
| 4 | classes and instances | Instance search is computation done by the elaborator, outside the kernel. The kernel checks only the term that results. This is the clean separation of computation from proof. Search may be clever or foolish without affecting soundness. |
| 5 | sections, variables, lake | What a statement means depends on what is imported, because imports decide which instances exist (Lecture VII's `2 / 3`). A precise statement of a theorem includes its environment. |
| 6 | `Finset` sums | Finite combinatorics, where `decide` and proof meet. This is the part of mathematics in which my 1931 theorem is itself stated (letter to Menger, CW V, p. 133). |
| 7 | casts between ℕ, ℤ, ℚ, ℝ | Truncated subtraction on ℕ is a definition, not an error. Every cast is a function the elaborator inserts, and you can see it in the term. |
| 8 | `gcongr`, `positivity` | Search procedures for a special domain. Like `omega`, they are judged by what they find, not by what they guarantee. |
| 9 | `funext`, `ext`, `congr` | Function extensionality is a *theorem* in Lean, derived from `Quot.sound`. Lean's functions and predicates are extensional. That is the change of subject from Russell's intensional propositional functions (fourth piece, §8). |
| 10 | `interval_cases`, `split_ifs` | A reduction to finitely many cases. It is also what finishes the linear fact `omega` cannot prove alone (`pugh`, third piece). |
| 11 | limits, filters, `HasDerivAt` | A filter is a set of sets. Analysis in Mathlib is impredicative throughout, which is my view of 1956 put into practice (fourth piece, §5). |
| 12 | `@[simp]`, `abbrev`, reducibility of definitions | A coincidence of names worth one sentence. Lean's "reducible" is about how far the elaborator unfolds a definition. It has nothing to do with *Principia*'s axiom of reducibility, which Lean does not need. |
| 13 | `Classical.choose`, `noncomputable` | `noncomputable` is an instruction to the compiler, not a logical mark. The term is still checked by the kernel. Without the mark, Lean reports "failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Classical.choose'" (compiled). Proof and computation are kept apart, and the marker shows exactly where. |
| 14 | quotients | `Quot.sound` is one of the three axioms, and `funext` comes from it (row 9). |
| 15 | `conv` | Substitution at a chosen place. The motive is selected by hand, which is the substitution rule stated precisely. That is what I asked of *Principia* in 1944 (CW II, p. 120). |
| 16 | `apply?`, `rw?`, `grind` | More search. Better search changes how long it takes to find a proof (the 1956 question, third piece), never which statements are provable. |
| 17 | notation and macros | The kernel never sees notation. So notation cannot make a false statement provable. It can make the statement you read differ from the statement that was checked, which is Russell's Lecture V §3 and Wittgenstein's "the statement you meant". |

**What the list itself leaves out.** It was compiled against the glossary, as a list of practical gaps, and so it omits gaps in *understanding*. I name three that a person writing long proofs will eventually need.

- **What `native_decide` adds to the trusted base.** It is the clearest case of a computation accepted *instead of* a proof term, and Lecture V mentions it only in prose.
- **That universe levels can block a proof.** Non-cumulativity, `ULift` and `Small` (fourth piece, §6–7).
- **That the metatheory exists.** Lean has been studied as a formal system (Carneiro), and formal systems have been studied in Lean (the Foundation project's mechanization of my two theorems and of Solovay's).

A student who has these three will not mistake "the kernel accepted it" for more than it is, or for less.
