# Finite reconstruction obstruction theorem

## Deterministic estimators

Let U be a target, Y=O_B(U) its complete observation transcript under a fixed query budget B, and let C_B(U)=s(O_B(U)) be a deterministic reconstruction rule. Let D be a pseudometric on the target family.

If O_B(U)=O_B(V), then the selector receives the same input and produces one common reconstruction W=s(O_B(U))=s(O_B(V)). The triangle inequality gives

\[
D(U,V)\le D(U,W)+D(V,W),
\]

hence

\[
\max\{D(U,W),D(V,W)\}\ge \tfrac12D(U,V).
\]

This lower bound applies to every deterministic selector, including selectors that are inconsistent or non-idempotent. It depends only on indistinguishability under the declared observations and the triangle inequality.

## Randomized estimators

Suppose the estimator outputs in a metric or pseudometric space containing U, V, and every estimate. Let \(\widehat U(y,\omega)\) use random tape \(\omega\) whose distribution is independent of the hidden target. Indistinguishable targets U,V induce the same output distribution. Couple them with the same random tape. Applying the triangle inequality pointwise for each \(\omega\) and then taking expectations gives

\[
D(U,V)\le \mathbb E D(U,\widehat U)+\mathbb E D(V,\widehat U),
\]

so at least one target has expected error at least D(U,V)/2. Randomization does not remove the lower bound when the two targets induce the same data and the estimator has no target-dependent side channel.

## Exact finite equivalence-class radius

For a finite transcript class \(E_y=\{U:O_B(U)=y\}\), define

\[
\rho(E_y)=\min_{W\in E_y}\max_{U\in E_y}D(U,W), \qquad
\operatorname{diam}(E_y)=\max_{U,V\in E_y}D(U,V).
\]

For any proposed center W in E_y, choose a diameter-attaining pair U,V. At least one of D(U,W),D(V,W) is at least D(U,V)/2, so

\[
\rho(E_y)\ge \tfrac12\operatorname{diam}(E_y).
\]

Because E_y is finite, both the minimum and maximum are attained. The exact minimax center can be found by evaluating every W in E_y and every U in E_y. The global finite-family minimax radius is max_y rho(E_y).

The machine-readable exhaustive computation in evidence/phase2b/finite_family_bounds.json applies this definition to all 5,832 labeled three-state, two-action, binary-output Moore tables under four declared query budgets and the rooted v2 table pseudometric. For all 31 reset queries through action length four, it finds 1,054 transcript signatures, maximum class diameter 8/9, and worst exact minimax radius 6/9. The ratio is consistent with the theorem's lower bound 4/9. These counts concern labeled tables; rooted isomorphism is reflected by zero pseudometric distance and is not a separate family-size count.

## Observation preservation and idempotence

If the selector is consistent, \(O_B(s(y))=y\) for each attainable transcript y. Therefore

\[
O_B(C_B(U))=O_B(U)
\]

and

\[
C_B(C_B(U))=s(O_B(s(O_B(U))))=s(O_B(U))=C_B(U).
\]

These properties establish observation preservation and idempotence. They do not imply C_B(U)=U, a small reconstruction error, hidden-rule fidelity, or physical self-reconstruction.

For each attainable transcript y, let E_y={U:O_B(U)=y} and c_y=s(y). If s is consistent, c_y belongs to E_y and C_B maps every member of E_y to c_y. Therefore the fixed points in E_y consist exactly of c_y, and globally

```text
Fix(C_B) = { U : U=s(O_B(U)) } = { s(y) : y is attainable }.
```

This characterizes selector representatives, not uniquely identifiable targets. An observation class may contain many non-isomorphic worlds while still having one selected fixed point.

## Lean scope

The file lean/TheoryOfMeMathlib.lean kernel-checks the generic pseudometric two-target lower bound, its indistinguishable-observation specialization, observation preservation, and selector idempotence. The finite-class minimax statement above follows from the same two-target lemma by choosing a diameter-attaining pair in a finite class. The exact enumerations are independently implemented and tested in Python. No ODE or cosmological theorem is represented as Lean-checked.

