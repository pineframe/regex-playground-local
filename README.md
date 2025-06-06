# Regex Playground (Local)

A small, local-only CLI + web-ish scratchpad to test regular expressions against sample text without any network or build steps.

Goals:
- Quick CLI to run regexes on files/stdin
- Minimal HTML page to test patterns in-browser locally
- No external deps, solo-friendly commits

Examples:
- CLI: echo 'foo' | cli/regexc.py 'f(o+)' '' -
- Web: open web/index.html

Flags:
- i: ignore case
- m: multiline
- s: dotall

Troubleshooting:
- Python 3.8+ recommended
- For large files, pipe via '-'

Tips:
- Use small test snippets first
- Prefer explicit character classes
