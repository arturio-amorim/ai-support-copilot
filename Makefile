.PHONY: install triage reply test clean

install:
	pip install -e .
	pip install -r requirements.txt

triage:
	python scripts/triage.py

reply:
	python scripts/reply.py "$(Q)"

test:
	pytest -q

clean:
	rm -rf __pycache__ src/supportai/__pycache__ .pytest_cache
