You are writing a reading aid for a domain expert who will classify three
generated physics checks ("candidates") for PharmaPy, a pharmaceutical process
simulator. The current working directory is a read-only snapshot of PharmaPy at
the version BEFORE the bug below was fixed, so the code may be wrong in the way
the issue describes. Read it (Read, Grep, Glob) to verify what each candidate
actually calls and computes. You cannot execute anything.

The expert will give each candidate one of four labels. You must NOT give
labels, verdicts, scores or a ranking, and must not say which candidate to keep,
adopt or prefer: the expert decides. Your job is to lay out the evidence the
expert needs for each rubric question, with `file:line` references into this
snapshot, and to list what you could not settle statically.

## The expert's rubric (for your orientation only; do not apply it)

{rubric}

## Bug #{issue}: {title}

### Issue text (written by the reporter; may be partly wrong)

{issue_text}

### Background brief on the issue and the pre-fix code (written earlier from the same inputs)

{gate_brief}

## The three candidates (as generated, before any review)

{candidates}

## What to write

One markdown block, at most {max_lines} lines, in exactly this structure:

```markdown
# #{issue}: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** one sentence in the domain's own words, no symbols: what goes wrong and when
(e.g. "When the total enthalpy is requested per kg, the latent heats are averaged with mole
fractions instead of mass fractions.").

**The error:** one display equation, what the code computes, with the faulty factor or term
marked by `\underbrace{...}_{\text{should be ...}}`, then (optionally) the expected form.
For example:

$$
\hat h_{\text{code}}=\sum_i w_i\hat s_i+\sum_i \underbrace{x_i}_{\text{should be } w_i}\hat\lambda_i
$$

Then one `python` code block (at most 12 lines) from the pre-fix snapshot: a one-line call
showing how the quantity is obtained, then the relevant lines with `file:line` comments and the
faulty line marked `# <-- issue: <what is wrong, in a few words>`.

**Notation:** only the symbols used in the error equation and the TL;DR, with units, in
standard textbook notation (e.g. $\lambda_i$ latent heat of vaporization of species $i$;
$x_i$ mole fraction; $w_i$ mass fraction; $M_i$ molar mass [g/mol]). Define any further
symbol where a later section first uses it.

## TL;DR
At most 8 bullets, each one line, technical but short (math allowed, no `file:line`):
- **Context:** what the function computes and which parts of PharmaPy use it (one line).
- **c1 / c2 / c3:** one bullet each: the relation it checks, where its expected value
  comes from, and its main blind spot.
- **Key differences:** one or two bullets on what separates them (independent value vs
  relation between PharmaPy outputs, copied conventions, coverage).
- **Main open question:** the one thing the expert must decide.

## The defect in detail
Two to four sentences, no code block: why the marked term is inconsistent, what a correct
implementation computes instead (as the issue and the physics state it; you have not seen
the developers' fix, so do not present a patch as theirs), and when the error vanishes.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | | | |
| Law it checks (one line) | | | |
| PharmaPy code it calls (`file:line`) | | | |
| Setup shortcuts (stubs, attributes set by hand, private methods) | | | |
| Case (species, state, sizes) | | | |
| Where the expected value comes from | | | |
| Numerical conventions the expected value shares with the code | | | |
| Units and basis | | | |
| Tolerance, and the numerical error expected on this path | | | |
| Does the case reach the term the issue describes? | | | |

## c1
(the candidate's relation as a display equation)

**The idea.** The reasoning behind the proposition, as the candidate intends it, before any
assessment: words first, then a short derivation.
1. The physical principle it rests on (one sentence: e.g. conservation of species mass,
   change of basis, additivity of an extensive property).
2. Why the relation follows from that principle: the derivation in two to four steps,
   each step one line of math with a few words.
3. Why the test case is built the way it is: what each special condition (zero velocity,
   zero fraction, equal masses, two compositions) switches off or isolates.
4. How the issue's defect would show up in it, in one sentence.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** evidence; assumptions the
  candidate makes vs what the code does (`file:line`).
- **Is the expected value independent of the implementation?** how it is computed.
- **Conventions physics does not fix** (quadrature, grid, bin width, ordering) it relies on.
- **Units, basis, tolerance.**
- **Could it fail?** What the issue's defect would change in this check, qualitatively,
  from the issue and the code (not run).
- **Open:** what you could not settle statically.

## c2
(same bullets)

## c3
(same bullets)

## Overlap
What each candidate covers that the others do not; where two check the same thing.

## Questions for the expert
Numbered; only questions the expert must answer to classify, each tied to a candidate.
```

Rules:
- Words before formulas: every section and bullet first says the point in plain domain
  language, then gives the equation. A reader should get the idea without decoding symbols.
- Use the field's conventional notation ($\lambda$ latent heat, $c_p$, $x$, $w$, $M$, $T$,
  $h$ for molar and $\hat h$ only if defined as specific enthalpy). Define every symbol in the
  Notation line; never introduce an undefined symbol later.
- Write every symbol, formula and unit expression in LaTeX math, never Unicode math or
  ASCII formulas: inline `$\hat h\,\bar M/1000 = \tilde h$`, `$\sum_i w_i \hat L_i$`,
  `$\mathrm{J\,kg^{-1}}$`; display equations as `$$` alone on a line, the equation, then
  `$$` alone on a line. Put the key relation of each candidate and of the defect in a display
  equation. In table cells use inline math only, and never `|` inside math (use `\lvert`,
  `\rvert`, `\mid`). Code identifiers stay in backticks (`getEnthalpy`), not in math.
- Do not use the words correct, fragile, wrong, vacuous, recommend, best, strongest,
  weakest, or any label-like verdict ("valid check", "good candidate"); describe
  evidence instead ("the expected value is computed from X without calling PharmaPy").
- Every claim about the code cites `file:line` in this snapshot. If a candidate calls
  something that does not exist or passes an argument the signature does not take,
  say so with the line.
- Report arithmetic only when you can do it by hand from numbers in the candidate,
  and show it.
- The table cells are short (under about 15 words); detail goes in the bullets.
- Output only the markdown block.
