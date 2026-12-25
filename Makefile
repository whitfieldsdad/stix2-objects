default: latest historical

latest:
	poetry run python3 main.py download latest-datasets.json -o latest --skip-existing=false

historical:
	poetry run python3 main.py download historical-datasets.json -o historical --skip-existing=true

.PHONY: latest historical
