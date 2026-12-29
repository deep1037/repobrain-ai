.PHONY: test lint typecheck run
test:
	pytest
lint:
	python -m compileall -q app tests
typecheck:
	python -m compileall -q app
run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
