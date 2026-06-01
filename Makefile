.PHONY: run reqs

run:
	uv run streamlit run app.py

reqs:
	uv export --format requirements.txt --output-file requirements.txt --no-dev