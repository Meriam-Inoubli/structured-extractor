# Contributing to structured-extractor

Thanks for your interest in contributing! 🙌

## Development setup
```bash
git clone https://github.com/Meriam-Inoubli/structured-extractor.git
cd structured-extractor
pip install -r requirements.txt
pip install ruff pytest
cp .env.example .env   # add your GEMINI_API_KEY
```

## Workflow
1. Create a branch: `git checkout -b feat/my-change`
2. Make your change with clear, focused commits.
3. Run checks locally:
   ```bash
   ruff check .
   pytest -q
   ```
4. Open a Pull Request against `main`.

## Commit style
We use [Conventional Commits](https://www.conventionalcommits.org/):
`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.

## Code style
- Keep it small and readable.
- `ruff` for linting; type hints where they help.
