.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1410 demo
grafico:
	./bin/ara1410 grafico assets/grafico.svg
serve:
	./bin/ara1410 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1410 grafico /tmp/ara1410-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1410-grafico-check.svg
	./bin/ara1410 demo > /dev/null
	./bin/ara1410 plan exemplo/estacao.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
