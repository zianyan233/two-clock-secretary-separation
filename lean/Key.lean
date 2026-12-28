import Std

/- Natural-number certificate for the finite large-stream inequalities.
   Time denominator D=500; K is divisible by 1,...,20.  The two
   weighted accept probabilities are 36/500 and 275/500. -/
namespace Clocks
def D : Nat := 500
def K : Nat := 232792560
def sumN : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n+1, f => sumN n f + f n

def coef (e : Nat) := 200 * D^e - 77 * 377^e
def surv (m x : Nat) :=
  (D-x)^m + sumN m (fun j => coef (m-1-j) * (D-x)^j)
def moment (h x : Nat) := (D-x)^(h+1) * (K/(h+1))
def integral (m h x : Nat) :=
  sumN m (fun j => coef (m-1-j) * moment (h+j) x)
def base (m : Nat) :=
  500 * integral m 0 200 +
  225 * (moment m 123 - moment m 200) +
  275 * (moment m 123 - moment m 340)
def goal (m : Nat) := 154 * K * D^(m+1)
def checks (m : Nat) : Bool :=
  decide (goal m ≤ base m) &&
  decide (154 * D^m ≤ 36 * surv m 200 + 275 * surv m 340)
def cross (m h : Nat) : Bool :=
  decide (goal m + 225 * integral (m-h) h 200 + 275 * integral (m-h) h 340
    ≤ base m + 189 * surv (m-h) 200 * moment h 200)
def row (m : Nat) := checks m && (List.range (m+1)).all (cross m)

set_option maxRecDepth 4096
set_option maxHeartbeats 4000000
theorem finite_large : (List.range 20).all row = true := by decide
#print axioms finite_large

theorem all_ranks (m h : Nat) (hm : m < 20) (hh : h ≤ m) :
    checks m = true ∧ cross m h = true := by
  have rowm := List.all_eq_true.mp finite_large m (List.mem_range.mpr hm)
  have both := Bool.and_eq_true_iff.mp rowm
  exact ⟨both.1, List.all_eq_true.mp both.2 h (List.mem_range.mpr (by omega))⟩

/- After clearing denominators in the correction to the ordinary bound,
   it suffices that 225 * 300^(h+2) >= 154 * 500 * (h+2) * 160^(h+1). -/
theorem ordinary_tail (h : Nat) (hh : 2 ≤ h) :
    154 * 500 * (h+2) * 160^(h+1) ≤ 225 * 300^(h+2) := by
  induction hh with
  | refl => decide
  | @step n hn ih =>
    calc
      _ = 154 * 500 * ((n+1+2)*160) * 160^(n+1) := by
        rw [Nat.pow_succ 160 (n+1)]
        ac_rfl
      _ ≤ 154 * 500 * ((n+2)*300) * 160^(n+1) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (by omega))
      _ = (154 * 500 * (n+2) * 160^(n+1)) * 300 := by ac_rfl
      _ ≤ (225 * 300^(n+2)) * 300 := Nat.mul_le_mul_right _ ih
      _ = _ := by rw [Nat.pow_succ 300 (n+2)]; ac_rfl

#print axioms all_ranks
#print axioms ordinary_tail
end Clocks
