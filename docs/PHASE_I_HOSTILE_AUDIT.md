# Phase I hostile audit

The baseline inspected was public repository commit `e3fa182555c06ddcb9e15bd995e6b4735e34ece7` and its `docs/FOUNDATION.md`, `docs/PROVENANCE.md`, `model.py`, and tests. The foundational ODE is a mathematical toy system; its state variables are not operational measures of consciousness.

## Historical evidence

The independently replayed explicit Euler run uses `(R, Ψ, Γ)(0)=(.01,.01,.01)`, `dt=.01`, 4000 steps (`t=40`), and the stated nominal coefficients. It reproduces the six-decimal tuple `(0.832932, 0.735200, 1.454134)`, `RΨ=0.612372`, and maximum vector-field residual `7.70595838250898e-8`. A new Windows ARM64 CPython 3.12.10 run and WSL2 ARM64 CPython 3.14.4 run have identical raw Euler hex values; that comparison applies to those new runs only. The historical PowerShell output is rounded, so the historical PowerShell-versus-Ubuntu “bit-for-bit” claim remains unverified.

All nine historical `(a,c)` rows reproduce at six decimal places. The three PASS labels are outputs of code checks, not theorem statements. In the Python script the three checks are `assert` statements and disappear under `-O` and `-OO`; the script still prints PASS. The new `unittest` suite instead reports 12 tests and passes in normal, optimized, and docstring-optimized modes on Windows and WSL2.

## Defects or limits in the original conclusions

1. A small terminal vector-field residual is not a certified distance to the equilibrium. The nominal Euler state differs from the exact equilibrium by about `1.812e-7` in infinity norm. In the weak grid case `(a,c)=(.2,.2)`, the `t=40` residual is `5.678e-5` and the state error is `2.893e-4`; that trajectory is visibly not converged to the reported precision.
2. The PowerShell PASS string says “smooth monotone approach,” but the script does not check coordinatewise monotonicity of the trajectory. The original explanatory-depth check verifies two constant derivative signs; it does not solve an asymptotic dynamics or prove closure.
3. `Π` and `RΨ` have different definitions and interpretations. The latter is only a dimensionless product proxy in the toy model.
4. Matching 6-decimal output and the same finite-difference Euler algorithm does not establish bitwise equivalence between different runtimes or hardware.
5. A local Hurwitz Jacobian proves local exponential stability, not global attraction. The global result needs an independent order-squeeze argument.
6. The nominal contraction test `a c e T < b d g` fails (`0.66 > 0.04725`); local stability does not imply global contraction.

## Audit result

The positive-parameter constant-input model has a defensible global-attraction proof (see `CONSTANT_INPUT_THEOREMS.md`). The original boundedness, quadratic, uniqueness, sensitivity, and limit conclusions hold under their stated positive-parameter hypotheses after the denominator and stability arguments are made explicit. Claims about physical cosmology, consciousness, arbitrary forcing convergence, or actual AI emergence remain unsupported. Historical outputs remain historical evidence; all error bounds, exact resultants, new simulations, and finite-state-world results in this branch are new work.
