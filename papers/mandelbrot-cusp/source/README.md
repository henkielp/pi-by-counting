# Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set

Paul S. Henkiel, April 3, 2025. Revised December 23, 2026 (Version 9.1).

This revision uses the LaTeX source of Version 9. It retains the seven main sections, both mathematical appendices and the five original blue and crimson figures from that version.

## Building the paper

I’ve included the five figures so you can compile the paper without Python.

If you downloaded a ZIP file, extract it first. Open a terminal in the folder containing `main.tex`. Keep the `figures` folder beside it. With TeX Live or MiKTeX installed, run these commands from that folder.

```sh
pdflatex main.tex
pdflatex main.tex
```

The result is `main.pdf` (12 pages). The second pass resolves the references. Run the command once more if LaTeX requests it.

## Reproducing the calculations and figures

You only need Python if you want to check the calculations or redraw the figures. Work in a copy of this folder if you want to compare your results with the supplied files. The first program replaces both CSV files. The second replaces the five figure PDFs.

From the folder containing `main.tex`, run the following commands in a Python environment, preferably a virtual environment. If your system uses `python3`, substitute it for `python` throughout.

```sh
python -m pip install -r requirements.txt
python calculations.py
python figures.py
```

The five escape counts in the second column of `results.csv` should be 8, 30, 312, 3140 and 31414, in that order. For ε = 0.0001, look for 295 in the third column.

Run the two LaTeX commands again to include the regenerated figures. The numbers in the manuscript and Table 1 are typeset directly in `main.tex`. Changing the CSV files does not change the paper. The checks and plot limits in these programs are set up for the examples in the paper.

### Tested environment

The paper was compiled with pdfLaTeX (TeX Live, Linux). The calculations and figures were reproduced with Python 3.12.16 on Linux, using the versions listed in `requirements.txt`.

| Package | Version |
| --- | --- |
| NumPy | 2.3.5 |
| Matplotlib | 3.10.8 |
| mpmath | 1.3.0 |

### What the files contain

- `first_eight.csv` includes the seed and all eight steps for c = 0.35.
- `results.csv` includes the five escape counts, the values just before and at escape, estimates of π, percentage errors, the phase shift in iteration units, and the two continuous times in Appendix A. The column `band_count` counts outputs within 0.1 of 0.5, inclusive.
- `calculations.py` iterates from zero until the value strictly exceeds 2. It checks the counts and final two values with both Decimal at 80 significant digits and mpmath at 105 decimal digits. It also checks the continuous solution at the initial condition and the threshold.
- `figures.py` generates all five PDF figures. Figure 1 uses the cardioid and period-two disk tests and a 500-iteration escape test to render the set. The web diagrams and iteration plots use the recurrence directly.

## Notes on Version 9.1

Section 7 clarifies the choice of escape radius. Appendix A credits the earlier work of Guckenheimer and Holmes, Petry and Klebanoff. The acknowledgments record when Paul Henkiel learned of Petry's explanation.

## Notes on Version 9

The introduction credits Holly Krieger and Brady Haran and identifies the posts by Dave Boll and David Petry. Appendix A identifies the continuous approximation and explains why rounding the time at which the continuous solution reaches 2 can give the wrong count. Appendix B proves the limiting result for the discrete iteration, including the finite escape argument.

For the example in Section 5.3 the script checks that precisely the iterates from 6 through 300 lie within 0.1 of 0.5. This gives 295 of the 312 values. The initial value is indexed by zero and the last iterate is the first value strictly greater than 2.

The references include the original Usenet discussions. The citation for Paul Siewert’s thesis follows the bibliography of the 2025 preprint by Brockmoeller, Scherz and Srkalovic.

## Licensing

I’ve made this paper, its LaTeX source, the five figures and the accompanying educational materials available under [Creative Commons Attribution 4.0 International](./LICENSE-CC-BY.md). You are welcome to use them in your own work. When you share them, please give credit, link to the license and say what you changed, if anything.

You are free to use the numerical results. The same Creative Commons license applies to any rights I hold in the selection or arrangement of the two CSV tables.

The Python programs `calculations.py` and `figures.py` are covered by the [MIT License](./LICENSE). If you redistribute the programs or a substantial portion of them, include the copyright and permission notices.

### Suggested credit for the paper

> Paul S. Henkiel, *Estimating π by Counting Iterations Near the Cusp of the Mandelbrot Set*, Version 9.1, December 23, 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
