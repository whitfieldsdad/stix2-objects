DOT_FILES := $(shell find . \( -name .git -o -name .venv -o -path ./latest -o -path ./historical \) -prune -o -type f -name '*.dot' -print)

default: latest historical
	$(MAKE) expand

# Run the whole pipeline (in this project's virtual environment, even if another one is active)
run:
	env -u VIRTUAL_ENV poetry run pipeline

# Delete everything that can be rebuilt using `make run`
clean:
	find latest historical -type f ! -name stix2-bundle.json -delete

latest:
	poetry run python3 main.py download latest-datasets.json -o latest --skip-existing=false --force-overwrite=false

historical:
	poetry run python3 main.py download historical-datasets.json -o historical --skip-existing=true

expand:
	@set -e; for f in latest/*/stix2-bundle.json historical/*/stix2-bundle.json; do \
		[ -e "$$f" ] || continue; \
		echo "Expanding $$f"; \
		poetry run python3 main.py expand "$$f" --generate-one-bundle-per-object-type --no-generate-one-bundle-per-object-id -o "$$(dirname "$$f")"; \
	done

diagrams: $(DOT_FILES:=.svg)

%.dot.svg: %.dot
	dot -Tsvg $< -o $@

.PHONY: default run clean latest historical expand diagrams
