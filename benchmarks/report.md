# TERSE benchmark report

Corpus: **20 prompts** across 5 categories (code review, debugging, architecture, learning, quick Q&A).

Modes measured: **bullet, caveman, dense, engineer, headline, schema, spartan, telegraph, tweet, zen**

Metrics: character reduction, word reduction, estimated-token reduction (see `methodology.md` for the estimator). Preservation pass rate = fraction of prompts where inline code, code blocks, and seeded identifiers all survived compression.

## Headline results

| Mode | Mean reduction | Min | Max | Preservation pass |
|---|---|---|---|---|
| `zen` | **77.5%** | 69.3% | 87.2% | 30.0% |
| `dense` | **76.4%** | 65.0% | 85.3% | 45.0% |
| `engineer` | **75.7%** | 58.2% | 88.9% | 45.0% |
| `caveman` | **75.1%** | 65.8% | 85.1% | 50.0% |
| `tweet` | **73.3%** | 61.9% | 79.8% | 45.0% |
| `headline` | **72.9%** | 62.7% | 80.4% | 45.0% |
| `telegraph` | **71.9%** | 62.4% | 83.7% | 45.0% |
| `schema` | **68.5%** | 54.6% | 78.4% | 25.0% |
| `spartan` | **62.0%** | 51.6% | 73.0% | 55.0% |
| `bullet` | **58.6%** | 48.5% | 68.0% | 50.0% |

## Per-metric breakdown

| Mode | Char reduction | Word reduction | Token reduction |
|---|---|---|---|
| `zen` | 77.1% ± 4.6% | 77.9% ± 4.5% | 77.5% ± 4.4% |
| `dense` | 74.1% ± 5.0% | 78.8% ± 4.5% | 76.3% ± 4.6% |
| `engineer` | 75.1% ± 6.7% | 76.3% ± 6.7% | 75.7% ± 6.6% |
| `caveman` | 73.9% ± 4.5% | 76.4% ± 4.8% | 75.1% ± 4.5% |
| `tweet` | 72.2% ± 5.4% | 74.4% ± 5.4% | 73.2% ± 5.2% |
| `headline` | 71.0% ± 5.1% | 74.9% ± 5.0% | 72.8% ± 4.9% |
| `telegraph` | 70.2% ± 5.8% | 73.7% ± 5.4% | 71.8% ± 5.5% |
| `schema` | 65.7% ± 6.0% | 71.4% ± 6.5% | 68.3% ± 6.1% |
| `spartan` | 60.3% ± 5.9% | 63.6% ± 6.3% | 61.9% ± 5.9% |
| `bullet` | 57.4% ± 4.9% | 59.7% ± 4.9% | 58.5% ± 4.7% |

## Per-category view

### architecture

| Mode | Mean reduction |
|---|---|
| `dense` | 81.6% |
| `caveman` | 80.2% |
| `zen` | 80.0% |
| `engineer` | 78.9% |
| `telegraph` | 78.8% |
| `tweet` | 77.4% |
| `headline` | 74.1% |
| `spartan` | 65.8% |
| `schema` | 65.2% |
| `bullet` | 57.9% |

### code-review

| Mode | Mean reduction |
|---|---|
| `zen` | 75.5% |
| `caveman` | 75.4% |
| `dense` | 72.2% |
| `telegraph` | 71.4% |
| `headline` | 69.8% |
| `tweet` | 69.4% |
| `engineer` | 69.0% |
| `spartan` | 63.0% |
| `schema` | 62.6% |
| `bullet` | 58.2% |

### debugging

| Mode | Mean reduction |
|---|---|
| `zen` | 79.1% |
| `dense` | 77.1% |
| `tweet` | 75.9% |
| `caveman` | 74.8% |
| `engineer` | 73.9% |
| `telegraph` | 71.5% |
| `headline` | 71.1% |
| `schema` | 70.9% |
| `spartan` | 59.7% |
| `bullet` | 57.9% |

### learning

| Mode | Mean reduction |
|---|---|
| `headline` | 75.7% |
| `tweet` | 75.6% |
| `dense` | 75.1% |
| `zen` | 74.7% |
| `engineer` | 74.0% |
| `caveman` | 71.4% |
| `schema` | 69.9% |
| `telegraph` | 67.5% |
| `bullet` | 58.0% |
| `spartan` | 56.6% |

### quick-qa

| Mode | Mean reduction |
|---|---|
| `engineer` | 82.7% |
| `zen` | 78.2% |
| `dense` | 76.2% |
| `caveman` | 74.0% |
| `headline` | 73.8% |
| `schema` | 73.6% |
| `telegraph` | 70.3% |
| `tweet` | 67.9% |
| `spartan` | 64.5% |
| `bullet` | 60.7% |

## How to reproduce

```bash
cd benchmarks
python runner.py
```

Reads `corpus.json`, writes `results.json`, regenerates this report.

See `methodology.md` for the full measurement methodology, including honest limitations.
