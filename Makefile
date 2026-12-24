# All targets operate from the repository root. Publishing is always explicit.
.PHONY: help install-hooks check verify build publish watch archive

help:
	@printf '%s\n' \
	  'make install-hooks    Enable validation before pushing this checkout' \
	  'make check    Check the file layout, local links, documents and evidence' \
	  'make verify   Run the six implementations on the configured Mac' \
	  'make build    Compile the current documents and illustrations' \
	  'make archive  Rebuild the historical stop record separately' \
	  'make publish  Publish the registered work to main once' \
	  'make watch    Publish now and repeat every 60 seconds'

install-hooks:
	@bash scripts/install-hooks.sh

check:
	@bash scripts/check.sh

verify:
	@bash scripts/verify.sh

build:
	@bash scripts/build.sh

archive:
	@bash -ec 'source scripts/environment.sh; python archive/2026-12-24-stop/stop-check.py; python archive/2026-12-24-stop/stop-record.py'

publish:
	@bash scripts/push_to_main.sh --once

watch:
	@bash scripts/auto_push_every_60s.sh
