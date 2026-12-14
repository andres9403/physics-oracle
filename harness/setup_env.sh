#!/usr/bin/env bash
# Install PharmaPy's locked Assimulo environment (plan Section 4.3).
set -euo pipefail
export PATH=$HOME/.pixi/bin:$PATH
cd ~/research/PharmaPy
pixi --version
pixi install -e assimulo --locked
pixi run -e assimulo python -c 'import assimulo, PharmaPy; print("ok", PharmaPy.__file__)'
