.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1818 demo
grafico:
	./bin/ara1818 grafico assets/grafico.svg
serve:
	./bin/ara1818 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1818 grafico /tmp/ara1818-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1818-grafico-check.svg
	./bin/ara1818 demo > /dev/null
	./bin/ara1818 compare exemplo/policies.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
