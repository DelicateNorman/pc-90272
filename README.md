# Pinned critical response in three dimensions

[PC-90272](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90272) · [Question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2625) · [Eleven-page proof](proof.pdf) · [Checks and scope](checks.md) · [Output](check_output.txt) · [Log](log.md) · [Tool activity](trace/development.jsonl)

**Updated partial result.** [Four-page supplement](cut.pdf) · [Checks](cut_output.txt) · [New log](cut-log.md) · [Additional tool records](trace/cut.jsonl). With $E_n=n/(\log(2n))^5$ the bounds on the plus mean and the response per site improve asymptotically to $C E_n^{-1/28}$ from above and $c E_n^{2/35}$ from below, respectively. The subcube comparison tends to one for $s=o(E_n^{3/70})$. No fixed lower fraction at full scale is claimed.

For the improved result read pp. 1–5 of the first proof through (5), then [the stronger bound](cut.md), [the kernel estimate](potential.md), [the one-component conditioning argument](residual.md) and [the averaging step](cut-average.md), then pp. 9–11 of the first proof. The new argument uses only one Simon–Lieb cut. It avoids modifying and then reconstructing current configurations.

**First bound.** At the critical temperature of the cubic nearest-neighbor Ising model, put $D_n=n/\log(2n)$. The center mean with exterior plus pins on a radius-$n$ box is at most $C D_n^{-1/44}$. In the radius-$2n$ box with **any** exterior signs, the central radius-$n$ spin sum has variance per central site at least $cD_n^{2/55}$. For subcubes of radius $o(D_n^{3/110})$ the pinned-to-free variance ratio tends to one uniformly. The question asks for a positive constant lower bound on the ratio for the entire central cube. This remains open in this work.

## Reading guide

1. [Statement](result.md), [mixed currents and the ghost](ghost.md), [finite-volume folding](fold.md).
2. [Conditional contact identity](contacts.md) and [density estimates](density.md).
3. [Weighted passage](passage.md), [reverse multiplicity](bridges.md), [averaging and recursion](average.md).
4. [Integrated correlation](bulk.md), [centered variance](response.md), [finite comparison recalled from the proposal](comparison.md).

The current argument builds on [Pei, §§3, 5, 7](https://arxiv.org/abs/2612.12311v1). The susceptibility estimate uses [Duminil-Copin and Panis, (1.13)](https://arxiv.org/abs/2404.05700v2). The other specific inputs and links are given where used. No computer proof or numerical value of a physical constant is needed.

## Reproduction

Use Python 3.12.3, standard library only, assertions enabled, in this directory:

~~~sh
python3 -B current_check.py
python3 -B graph_check.py
python3 -B geometry_check.py
python3 -B controls.py
python3 -B cut_check.py
python3 -B schur_check.py
python3 -B cut_controls.py
~~~

To build the two PDFs run **python3 -B render.py** and **python3 -B render.py --cut** with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivations, testing and writing. Original text and data CC BY 4.0, original code Apache-2.0.
