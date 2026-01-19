.PHONY: run

run:
	@if [ -z "$$OPENAI_API_KEY" ]; then \
		echo "ERROR: OPENAI_API_KEY is not set"; \
		echo "Set it like: export OPENAI_API_KEY='sk-...'"; \
		exit 1; \
	fi
	PYTHONPATH=src python -m receiptt.main receipts --print
