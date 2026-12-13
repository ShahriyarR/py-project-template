.PHONY: help generate test-template clean

TEMPLATE_DIR := $(CURDIR)
GENERATED_DIR ?= /tmp/py-template-generated
TEMPLATE_UV_INDEX ?= https://pypi.org/simple

help: ## Show this help
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

generate: ## Generate a throwaway project into GENERATED_DIR
	rm -rf "$(GENERATED_DIR)"
	UV_INDEX="$(TEMPLATE_UV_INDEX)" uvx copier copy --trust --defaults \
		--data project_name=py-template-generated \
		--data package_name=py_template_generated \
		--data author_full_name="Template CI" \
		--data author_email=ci@example.com \
		"$(TEMPLATE_DIR)" "$(GENERATED_DIR)"

test-template: generate ## Generate and verify a project end to end
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv sync --locked --all-groups
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv run ruff check .
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv run ruff format --check .
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv run mypy
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv run pytest --cov
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv run bandit -r src
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv run pip-audit
	cd "$(GENERATED_DIR)" && UV_INDEX="$(TEMPLATE_UV_INDEX)" uv build

clean: ## Remove the generated throwaway project
	rm -rf "$(GENERATED_DIR)"
