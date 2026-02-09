PYTHON_SRC = src/main/python

.PHONY: run test lint clean

run:
	cd $(PYTHON_SRC) && python -m app.entrypoint --job $(JOB) --env $(ENV)

test:
	PYTHONPATH=$(PYTHON_SRC) pytest tests/ -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null; true
	find . -name "*.pyc" -delete 2>/dev/null; true
