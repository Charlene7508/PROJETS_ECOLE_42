install:
	python3 -m pip install .

run:
	@python3 a_maze_ing.py config.txt

debug:
	python3 -m pdb a_maze_ing.py config.txt

lint:
	flake8 . --exclude=venv,build
	mypy . --exclude 'venv/|build/' --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 . --exclude=venv,build
	mypy . --exclude 'venv/|build/' --strict --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

clean:
	rm -rf .mypy_cache __pycache__ */__pycache__ build dist *.egg-info

.PHONY: install run debug lint lint-strict clean