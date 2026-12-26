PAPERS := \
	01-formula-branching-program-lower-bounds \
	02-exact-formula-counting \
	03-nof-polynomially-many-players \
	04-nsubexp-not-in-nc1 \
	05-linear-size-directional-affine-dispersers

.PHONY: all clean check sync-defs $(PAPERS)

all: sync-defs $(PAPERS)

sync-defs:
	for p in $(PAPERS); do \
		cp common/defs.sty papers/$$p/defs.sty; \
	done

$(PAPERS):
	@echo "=== Building $@ ==="
	cd papers/$@ && \
	pdflatex -interaction=nonstopmode -halt-on-error main.tex && \
	bibtex main && \
	pdflatex -interaction=nonstopmode -halt-on-error main.tex && \
	pdflatex -interaction=nonstopmode -halt-on-error main.tex && \
	pdflatex -interaction=nonstopmode -halt-on-error main.tex

check:
	for p in $(PAPERS); do \
		python3 scripts/check_style.py papers/$$p/main.tex; \
	done

clean:
	for p in $(PAPERS); do \
		rm -f papers/$$p/*.aux papers/$$p/*.bbl papers/$$p/*.blg papers/$$p/*.log papers/$$p/*.out papers/$$p/*.toc papers/$$p/*.fls papers/$$p/*.fdb_latexmk; \
	done
