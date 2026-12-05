import Mathlib

/-! Checks for the Gödel replies to Russell and Wittgenstein, 4 December 2026. -/

-- 1. Quantifying over all predicates of naturals lands in Prop; over all types, one level up.
#check (∀ P : ℕ → Prop, P 0 → P 0)
#check ((α : Type) → α → α)
#check (Set ℕ : Type)
#check (Set (Set ℕ) : Type)

-- 2. Frege–Russell "inductive number": defined by quantifying over all hereditary properties.
def Ind (n : ℕ) : Prop := ∀ P : ℕ → Prop, P 0 → (∀ k, P k → P (k + 1)) → P n

#check (Ind : ℕ → Prop)

theorem ind_zero : Ind 0 := fun _ h0 _ => h0
theorem ind_succ (n : ℕ) (h : Ind n) : Ind (n + 1) := fun P h0 hs => hs n (h P h0 hs)

-- Induction applied to a property that itself contains Ind: the step *89.16 needs and orders forbid.
theorem ind_ind (n : ℕ) (h : Ind n) : Ind n ∧ (n = 0 ∨ ∃ m, Ind m ∧ n = m + 1) :=
  h (fun k => Ind k ∧ (k = 0 ∨ ∃ m, Ind m ∧ k = m + 1))
    ⟨ind_zero, Or.inl rfl⟩
    (fun k hk => ⟨ind_succ k hk.1, Or.inr ⟨k, hk.1, rfl⟩⟩)

#print axioms ind_ind

-- 3. Leibniz identity, instantiated with itself.
def LEq {α : Type} (a b : α) : Prop := ∀ P : α → Prop, P a → P b

theorem leq_symm {α : Type} (a b : α) (h : LEq a b) : LEq b a :=
  h (fun x => LEq x a) (fun _ hP => hP)

#print axioms leq_symm

-- 4. A witness pulled out of an existence proof by unbounded search.
def nextPrime (n : ℕ) : ℕ := Nat.find (Nat.exists_infinite_primes n)

#eval nextPrime 20
#eval nextPrime 1000
#print axioms Nat.exists_infinite_primes
#print axioms nextPrime

theorem nextPrime_spec (n : ℕ) : n ≤ nextPrime n ∧ (nextPrime n).Prime :=
  Nat.find_spec (Nat.exists_infinite_primes n)

-- 5. Euclid's witness is a program too.
#eval (Nat.factorial 5 + 1).minFac

-- 6. Proof irrelevance and Prop's level.
example (p : Prop) (a b : p) : a = b := rfl
#check (Prop : Type)

-- 7. Quantifying over a large universe inside a predicate still gives a predicate of naturals.
#check (fun n : ℕ => ∀ α : Type 5, Nonempty α → n = n)
example : Set ℕ = (ℕ → Prop) := rfl

-- 8. With the classical axioms, Prop has two values.
#check @Classical.propComplete
#print axioms Classical.propComplete

-- 9. Least upper bounds of arbitrary bounded sets of reals: no order on the set's definition.
#check @Real.isLUB_sSup

-- 10. Universe polymorphism: one declaration, a realization at every level.
universe u
def twice {α : Sort u} (f : α → α) (a : α) : α := f (f a)
#check @twice.{0}
#check @twice.{1}
#check @twice.{3}

-- 11. omega lacks the dark and grey shadows: a true linear fact it cannot prove alone.
theorem pugh (x y : ℤ) (h1 : 27 ≤ 11*x + 13*y) (h2 : 11*x + 13*y ≤ 45)
    (h3 : -10 ≤ 7*x - 9*y) (h4 : 7*x - 9*y ≤ 4) : False := by
  fail_if_success omega
  have hx : -10 ≤ x ∧ x ≤ 10 := by omega
  obtain ⟨hx1, hx2⟩ := hx
  interval_cases x <;> omega

-- 12. A definition that uses choice to produce data must be marked.
noncomputable def someNat (h : ∃ n : ℕ, 0 < n) : ℕ := Classical.choose h

-- 13. The nearest thing to reducibility for types: smallness, proved case by case.
example : Small.{0} (ULift.{3} ℕ) := inferInstance
#check @Shrink

-- 14. Inside the calculus a contradiction is not sealed off: it proves every proposition.
example (h : False) (p : Prop) : p := h.elim

-- 15. Cantor's diagonal, the form shared by the class R, the barber and 17 Gen r.
#check @Function.cantor_surjective
