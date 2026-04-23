"""pytest configuration and shared fixtures for TERSE."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Make scripts/ and benchmarks/ importable from tests
_ROOT = Path(__file__).resolve().parent.parent
for sub in ("scripts", "benchmarks"):
    sys.path.insert(0, str(_ROOT / sub))


@pytest.fixture
def repo_root() -> Path:
    """Repository root path."""
    return _ROOT


@pytest.fixture
def modes_dir(repo_root: Path) -> Path:
    return repo_root / "modes"


@pytest.fixture
def levels_dir(repo_root: Path) -> Path:
    return repo_root / "levels"


@pytest.fixture
def refs_dir(repo_root: Path) -> Path:
    return repo_root / "references"


@pytest.fixture
def skill_path(repo_root: Path) -> Path:
    return repo_root / "SKILL.md"


@pytest.fixture
def corpus_path(repo_root: Path) -> Path:
    return repo_root / "benchmarks" / "corpus.json"


@pytest.fixture
def results_path(repo_root: Path) -> Path:
    return repo_root / "benchmarks" / "results.json"


@pytest.fixture
def sample_text() -> str:
    """A representative baseline response used across compression tests."""
    return (
        "Great question! The reason your React component is re-rendering is "
        "likely because you're creating a new object reference on each render "
        "cycle. When you pass an inline object as a prop, React's shallow "
        "comparison sees it as a different object every time, which triggers "
        "a re-render. I'd recommend using `useMemo` to memoize the object. "
        "Here's an example:\n\n"
        "```tsx\nconst opts = useMemo(() => ({ a, b }), [a, b]);\n```\n\n"
        "Hope this helps!"
    )


@pytest.fixture
def code_heavy_text() -> str:
    """Text where preservation is the main correctness concern."""
    return (
        "The error `Cannot read property 'x' of undefined` comes from "
        "`src/utils/parse.ts:42`. Run `npm test -- --verbose` to see more. "
        "See https://example.com/docs for details."
    )
