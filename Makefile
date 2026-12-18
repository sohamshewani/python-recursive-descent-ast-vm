all:
	make -C src
	make -C tests

src:
	@echo 'Building source files...'
	@python3 -m build

tests:
	@echo 'Running tests...'
	@python3 -m unittest discover -p '*_test.py'

.PHONY: all src tests
