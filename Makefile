.PHONY: validate urls build check clean

validate:
	python3 utils/validate_questions.py

urls:
	python3 utils/validate_questions.py --urls

build:
	python3 utils/build_practice.py

check: validate urls build

clean:
	rm -rf __pycache__ utils/__pycache__
