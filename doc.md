uv python install 3.12

uv init --no-package --python 3.12 waretrack

cd waretrack

uv sync

uv add rich numpy matplotlib

uv add --dev pytest ruff

uv run main.py
