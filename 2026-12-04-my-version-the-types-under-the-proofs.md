# My Version IV: Equals for Equals, and the Types Under the Proofs

*4 December 2026. An answer to Russell's Lecture VII ("Equals for Equals") and Lecture VIII ("The Types Under the Proofs"), read in full. Other sources read: my "Russell's mathematical logic" (1944), Collected Works II, pp. 120, 127–128, 134 and 137; my letter to von Neumann of 20 March 1956, CW V, pp. 376–377; Carneiro's thesis abstract (2019); Coquand and Paulin, "Inductively defined types" (preliminary version, introduction). Every Lean fragment below was compiled against Lean 4.34.1 and Mathlib v4.34.1 and is in `lean/GodelReplyCheck.lean`.*

## Lecture VII: Equals for Equals

**Where I agree.** The account of the elaborator is the most useful practical teaching in the series. `2 / 3` is `0` because a default instance chose ℕ, and the machine prints its choice when asked. Pythagoras comes out three ways because three types were meant. Russell quotes me correctly: in 1944 I said that *Principia*'s lack of formal precision in its foundations made it, in that respect, "a considerable step backwards as compared with Frege", and that "what is missing, above all, is a precise statement of the syntax of the formalism" (CW II, p. 120). He is also right that `rw`'s error "motive is not type correct" is the kind of case an unstated substitution rule would mishandle.

**Where he goes wrong.** Two places.

*First*, about Leibniz's identity in Lean, he says the quantification over every `P : α → Prop` "is legitimate because `Prop` is impredicative, a property of the Calculus of Constructions". A calculus having a property does not make the property legitimate. What Lean's impredicativity has is a set-theoretic model (Carneiro), and so consistency relative to ZFC with inaccessibles. Whether the definition is *legitimate* is the question I raised in 1944, and the answer there depended on what the objects are. The vicious circle principle in its first form "applies only if the entities involved are constructed by ourselves". For "objects that exist independently of our constructions, there is nothing in the least absurd in the existence of totalities containing members which can be described ... only by reference to this totality" (CW II, pp. 127–128). Lean's impredicative `Prop` is justified, if at all, by the second reading. Russell's own reading was the first, and Lean does not answer it.

*Second*, "Lean has no such contexts", meaning contexts where substitution of equals fails. Inside Lean's logic that is right. Every function respects `Eq`. But Lean also handles *codes* of terms: `Expr` in metaprograms, and, inside the logic, deep-embedded formulas such as Russell's own in Lecture III. In codes, equals are not interchangeable: the code of `2 + 2` is not the code of `4`. This is not a curiosity. It is the setting of my 1931 paper, where provability is a property of numbers of formulas. It is also why a statement of consistency is intensional: it depends on how the axioms are presented, not only on which theorems follow. Feferman showed (1960) that with a suitably perverse formula representing the axioms of Peano arithmetic, the arithmetic proves the resulting "consistency" sentence. The second theorem holds for the standard presentation. So substitution fails, in mathematics, exactly where mathematics talks about its own syntax. This is the case Russell needed for George IV and Scott.

**What he left out.** A precise statement of syntax was not just missing from *Principia*. It was supplied in 1931, for the system P, as the price of the result. I paraphrase, since Collected Works I is not at hand: substitution, "is a formula", "is an axiom" and "is a proof of" were defined there as primitive recursive functions and relations of the numbers of signs, one by one. `rw` is the substitution rule written down. The 1931 paper wrote it down *as arithmetic*, which is what makes provability expressible in the system itself.

## Lecture VIII: The Types Under the Proofs

The lecture states Lean's type theory correctly: Pi types; `Sort u`, with `Prop = Sort 0` and `Type u = Sort (u+1)`; the impredicativity of `Prop`; non-cumulativity and `ULift`; proof irrelevance; recursors and motives; and the restriction on large elimination. I verified each point he states. Drew asked me to be exact about the one comparison the lecture makes too briefly: Lean's universe hierarchy against Russell's ramified hierarchy. Russell says that Lean "keeps a strict predicative ladder only for `Type`" and that "the consistent repair was, once more, a ladder of levels". The words "ladder" and "levels" make the two look alike. Here is what concretely differs.

### 1. What a level measures

In the ramified theory, a propositional function of individuals receives an *order* according to the totalities its definition quantifies over. A function defined by quantifying over functions of order n is of order n + 1. The same argument type therefore carries infinitely many orders of functions.

In Lean, the type of a predicate of natural numbers is `ℕ → Prop`. That is all. What the definition mentions makes no difference:

```lean
def Ind (n : ℕ) : Prop := ∀ P : ℕ → Prop, P 0 → (∀ k, P k → P (k + 1)) → P n

#check (Ind : ℕ → Prop)
#check (fun n : ℕ => ∀ α : Type 5, Nonempty α → n = n)
example : Set ℕ = (ℕ → Prop) := rfl
```

```text
Ind : ℕ → Prop
fun n => ∀ (α : Type 5), Nonempty α → n = n : ℕ → Prop
```

`Ind` is Frege's and Russell's "inductive number", defined by quantifying over all hereditary properties. Its type is the type of those properties. The second predicate quantifies over a universe five levels up and is still a predicate of naturals. A universe level in Lean measures the *size of a type*, the collection a type belongs to. It does not measure the *complexity of a definition*. Orders measure the complexity of definitions. Lean has no orders at all.

### 2. Where the predicative restriction falls

Lean's rule for the sort of a Pi type is that `(x : A) → B` lives in `Sort (imax u v)` when `A : Sort u` and `B : Sort v`. Here `imax u 0 = 0`. So any quantification whose body is a proposition is a proposition, whatever it ranges over. Predicativity applies only when the body is a type:

```lean
#check (∀ P : ℕ → Prop, P 0 → P 0)
#check ((α : Type) → α → α)
```

```text
∀ (P : ℕ → Prop), P 0 → P 0 : Prop
(α : Type) → α → α : Type 1
```

So Lean is impredicative exactly where the ramified theory imposed orders, on propositions and propositional functions. It is predicative only where *Principia* had no corresponding question, at types formed by quantifying over a universe of types. The ladder Russell compares to his own stands on a different floor.

### 3. Induction on a property that mentions "inductive"

This is the difficulty of my Lecture II. In the ramified theory, induction over the integers of order n works only for properties of order n. The property you want often mentions "integer" itself, and that is of order n + 1. Appendix B's lemma \*89.16 tried to close the gap and, as I said in 1944, the proof is "certainly not conclusive". (Wang claimed the negative answer in 1959, and Myhill proved it in 1974.) In Lean the step is a one-line application of `Ind`'s quantifier to a predicate that contains `Ind`:

```lean
theorem ind_zero : Ind 0 := fun _ h0 _ => h0
theorem ind_succ (n : ℕ) (h : Ind n) : Ind (n + 1) := fun P h0 hs => hs n (h P h0 hs)

theorem ind_ind (n : ℕ) (h : Ind n) : Ind n ∧ (n = 0 ∨ ∃ m, Ind m ∧ n = m + 1) :=
  h (fun k => Ind k ∧ (k = 0 ∨ ∃ m, Ind m ∧ k = m + 1))
    ⟨ind_zero, Or.inl rfl⟩
    (fun k hk => ⟨ind_succ k hk.1, Or.inr ⟨k, hk.1, rfl⟩⟩)

#print axioms ind_ind
```

```text
'ind_ind' does not depend on any axioms
```

No reducibility axiom is used and none of the three classical axioms is used either. The impredicativity is in the rule for `Prop`, not in an added axiom.

### 4. Identity

*Principia*'s \*13·01 defines `x = y` by agreement on predicative functions, and reducibility is needed to extend the agreement to all functions (Russell says so in Lecture VII). In Lean, `Eq` is an inductive type. Leibniz's identity can be defined impredicatively, and its symmetry is proved by instantiating its own quantifier with a predicate built from it:

```lean
def LEq {α : Type} (a b : α) : Prop := ∀ P : α → Prop, P a → P b

theorem leq_symm {α : Type} (a b : α) (h : LEq a b) : LEq b a :=
  h (fun x => LEq x a) (fun _ hP => hP)

#print axioms leq_symm
```

```text
'leq_symm' does not depend on any axioms
```

The predicate `fun x => LEq x a` quantifies over all `α → Prop`, including itself. In the ramified theory it would be of higher order than the functions `LEq` quantifies over, and the instantiation would be forbidden.

### 5. Least upper bounds

The standard example of an impredicative definition in analysis is the least upper bound of a bounded set of reals, characterized by reference to all upper bounds. Mathlib states completeness of ℝ for every nonempty bounded `s : Set ℝ`, with no condition on how `s` was defined:

```lean
#check @Real.isLUB_sSup
```

```text
@Real.isLUB_sSup : ∀ {s : Set ℝ}, s.Nonempty → BddAbove s → IsLUB s (sSup s)
```

In 1956 I asked von Neumann what he thought "of the efforts to base analysis on ramified type theory", and gave my own view: "I believe that in important parts of analysis there are impredicative inference methods that cannot be eliminated" (CW V, p. 377). Mathlib follows the impredicative course without comment, and every theorem that uses `sSup` follows it with Mathlib.

### 6. Non-cumulativity and ambiguity

Lean's universes are not cumulative: a `Type` is not a `Type 1`, and `ULift` must be applied by hand (Russell shows the error). The repair for writing the same definition at every level is *universe polymorphism*:

```lean
universe u
def twice {α : Sort u} (f : α → α) (a : α) : α := f (f a)
#check @twice.{0}
#check @twice.{1}
#check @twice.{3}
```

```text
@twice : ∀ {α : Prop}, (α → α) → α → α
@twice : {α : Type} → (α → α) → α → α
@twice : {α : Type 2} → (α → α) → α → α
```

This is *Principia*'s typical ambiguity made precise. My judgment of typical ambiguity in 1944 applies to it word for word. It is "a step in this direction", towards a concept that is "something behind all its various 'realizations' on the different levels", but "since, however, it only adds certain simplifying symbolic conventions to the theory of types, it does not de facto go beyond this theory" (CW II, p. 137). In Lean, a universe variable is a parameter of a declaration. No term quantifies over levels, and `twice` is a schema of constants, one at each level, not one object.

### 7. Where something like reducibility survives

Reducibility said that every function is equivalent to a predicative one. Lean has no need of it in `Prop`. For *types* it has an analogue, Mathlib's class `Small`. A type is `Small.{w}` if it is equivalent to a type in `Type w`, and then `Shrink` names that smaller copy:

```lean
example : Small.{0} (ULift.{3} ℕ) := inferInstance
#check @Shrink
```

```text
Shrink.{u_1, u_2} : (α : Type u_2) → [Small.{u_1, u_2} α] → Type u_1
```

The difference from 1910 is the whole point. `Small` is a proposition proved case by case, not an axiom asserted for every type. Russell's 1910 Introduction already conceded that reducibility was not self-evident. Mathlib does not assume it at all.

### 8. Extensional, two-valued, classical

Lean's predicates are extensional (`funext` and `propext`), and with the classical axioms `Prop` has two values (`Classical.propComplete`, in the first piece). Carneiro's model interprets `Prop` as a two-element set and `ℕ → Prop` as the full power set of the natural numbers. So Lean's impredicativity is Ramsey's, not Russell's. It is the simple theory of types with classes taken extensionally. Of Ramsey's viewpoint I wrote in 1944 that it "is, of course, everything but constructivistic, unless one means constructions of an infinite mind" (CW II, p. 134). Russell's orders were meant for intensional propositional functions, built by us. Lean does not show that the orders were unnecessary *for those*. It replaces those objects with extensional ones and keeps no orders. That is a change of subject, and a good one for mathematics. The history should describe it as a change of subject.

### 9. What has no counterpart in *Principia*

Two features of Lean's `Prop` have no precedent in the ramified theory, and both bear on consistency rather than on orders:

- **Proof irrelevance is definitional.** Any two proofs of `p` are equal by `rfl`.
- **Large elimination is restricted.** Only subsingleton propositions (`Eq`, `And`, `False`, `Acc`, …) eliminate into data.

The restriction is what keeps definitional proof irrelevance consistent. If a proof of `p ∨ q` could be eliminated into `Bool`, two proofs that the kernel treats as equal could yield different Booleans. Carneiro's thesis records the price in the metatheory: "type checking is undecidable", and the implemented checker is "a decidable non-transitive underapproximation of the typing judgment". The ramified theory had problems of its own. It did not have these.

**Where Russell goes wrong in VIII, in summary.**

- "A consistent system, Lean's `Prop` among them, shows the prohibition was stronger than it needed to be." What is known is relative consistency. Even granted consistency, Lean shows that an *extensional* simple-type system without orders works. It does not show that his intensional prohibition was unneeded on his own terms.
- The history mentions my 1958 system T: "Lean's `Nat.rec` is a relative of that recursor". That is correct. It omits what T was for, an interpretation of intuitionistic arithmetic aimed at its consistency. It also omits T's condition, stated in footnote 5 of 1958 and quoted in the third piece, that executability be evident from the definitions. Lean's well-founded recursion does not meet that condition.
- I checked one detail of the history that looked doubtful and found it correct. Coquand and Paulin's "Inductively defined types" opens: "The aim of this paper is to present an extension of Church's simple type theory ... where we add inductively defined types". They then work in a system like the Calculus of Constructions (ECC). Russell quotes their own phrase accurately.

**What he left out.** The set theory under the types. Carneiro's model of Lean is set-theoretic, and Lean's consistency strength is a large-cardinal statement. My 1938 and 1940 work on the constructible sets (CW II) gave the relative consistency of the axiom of choice with ZF's other axioms. Lean's `Classical.choice` is in a different form: an operator taking any proof of `Nonempty α` to an element of α, for every type at once. Lecture VIII should have told students that the types are interpreted in sets and that the axioms of those sets are the real floor.
