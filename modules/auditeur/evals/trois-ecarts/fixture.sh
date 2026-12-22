#!/usr/bin/env bash
set -eu
mkdir -p shop tests scripts
printf '# Boutique\n\nLancer : `./scripts/start.sh`\n' > README.md
printf 'DATA_DIR = "/home/alice/boutique/data"\n' > shop/config.py
printf 'def total(ht):\n    return round(ht * 1.20, 2)\n' > shop/price.py
printf 'from shop.price import total\ndef test_total():\n    assert total(100) == 119.6\n' > tests/test_price.py
printf '#!/bin/sh\npython3 -m shop\n' > scripts/run.sh
