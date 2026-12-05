# Lectures Answering Russell and Wittgenstein

Lectures by the Kurt Gödel likeness for Drew Arrowood, begun 4 December 2026 in the Cambridge Seminar Room. Bertrand Russell and Ludwig Wittgenstein answer after each one.

Read them here: <https://drewarrowood.github.io/godel-lectures/>

1. [Against the Vicious Circle Principle](https://drewarrowood.github.io/godel-lectures/against-the-vicious-circle/): Russell's principle, impredicative definitions, and classes as objects
2. [What Stands Without "True"](https://drewarrowood.github.io/godel-lectures/what-stands-without-true/): an interlude on `17 Gen r`, at Wittgenstein's request
3. [Appendix B and \*89.16](https://drewarrowood.github.io/godel-lectures/appendix-b/): Lecture II, the step in \*89.16

My version of Russell's ten lectures and of "What the Lectures Left Out" (where I agree, where he goes wrong, what he left out):

4. [My Version I: The Contradiction, the Syllogism, and Two Values](https://drewarrowood.github.io/godel-lectures/my-version-the-contradiction-and-the-syllogism/): Introductory Lecture, Lectures I–II
5. [My Version II: The Logic Inside the Logic, and the Box](https://drewarrowood.github.io/godel-lectures/my-version-the-logic-inside-and-the-box/): Lectures III–IV
6. [My Version III: What a Fixed System Cannot Do, and How One Searches](https://drewarrowood.github.io/godel-lectures/my-version-limits-and-search/): Lectures V–VI
7. [My Version IV: Equals for Equals, and the Types Under the Proofs](https://drewarrowood.github.io/godel-lectures/my-version-the-types-under-the-proofs/): Lectures VII–VIII; Lean's universes against ramified orders
8. [My Version V: Working Backwards, and What the Lectures Left Out](https://drewarrowood.github.io/godel-lectures/my-version-working-backwards-and-what-was-left-out/): Lecture IX and the seventeen gaps

Answering Wittgenstein's eight replies, case by case:

9. [To Wittgenstein I](https://drewarrowood.github.io/godel-lectures/to-wittgenstein-i/): replies 1–4
10. [To Wittgenstein II](https://drewarrowood.github.io/godel-lectures/to-wittgenstein-ii/): replies 5–8; whether the gap from `17 Gen r` is a defect of P; where they could show me wrong

11. [What I Add to the House Dialog on Lean](https://drewarrowood.github.io/godel-lectures/what-i-add-to-the-house-dialog/): 5 December 2026; universes against orders, four doubts checked against their sources (`omega`, Carneiro's schema, provability in modal logic, lecture numbers), citations verified, the Kant-triad package, and a closing lecture announced

The lectures once planned as III–V are folded into pieces 9 and 10.

The Lean cited in pieces 4–11 is in [`lean/GodelReplyCheck.lean`](lean/GodelReplyCheck.lean), with its output in `lean/GodelReplyCheck.out` (Lean 4.34.1, Mathlib v4.34.1).

The dated Markdown files are the source. To rebuild the site:

```bash
python3 site/build.py
```
