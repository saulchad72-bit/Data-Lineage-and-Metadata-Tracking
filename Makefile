.PHONY: run test lint clean
run:
	python cli.py
test:
	python -m unittest discover -s tests -v
lint:
	python -m compileall -q .
clean:
	rm -f output.json
