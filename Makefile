.PHONY: test run

test:
	uv run python -m pytest

run:
	uv run streamlit run src/app.py