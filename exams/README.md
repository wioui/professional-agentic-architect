# Exams

This directory holds the question banks and exam notes.

| Exam | Code | Title | Questions | Domains |
| --- | --- | --- | ---: | ---: |
| [paa](paa/) | `paa` | Google Cloud Professional Agentic Architect | 100 | 5 |

## Files

- `paa/questions.en.json` — the English question bank (source of truth).
- `paa/practice.en.md` — generated readable version with answers and explanations (`python3 utils/build_practice.py`).
- `paa/README.md` — exam blueprint, domain breakdown and study checklist.
- `questions.schema.json` — the JSON Schema every question bank must follow.

## Question format

Each bank is a JSON object with `exam`, `title`, `lang`, `blueprint` and `questions`. Each question has:

| Field | Meaning |
| --- | --- |
| `id` | `paa-###`, contiguous and unique |
| `domain` | `d1`–`d5`, matching the blueprint |
| `topic` | Official sub-objective (`1.1` … `5.2`) |
| `scenario` | The situation, constraints and symptom |
| `question` | The decision being asked |
| `options` | Exactly `A`, `B`, `C`, `D` |
| `answer` | The single best option |
| `explanations` | One explanation for every option |
| `sources` | 1–3 official links plus the section heading used |
| `verified_on` | Date the sources were last checked |
| `status` | `ai-checked` (sources fetched and claims checked by an AI reviewer) or `verified` (a human re-checked against the source) |
| `volatile` | `true` when the answer depends on a model name, price, limit or preview feature |

## Validation

```bash
python3 utils/validate_questions.py          # structure and consistency
python3 utils/validate_questions.py --urls   # also fetches every source URL
```

The validator checks ID contiguity, domain/topic alignment, option and explanation completeness, duplicate stems, answer distribution, source URL shape and blueprint weights. CI runs it with `--urls` weekly.

## Adding or editing a question

See [CONTRIBUTING.md](../CONTRIBUTING.md). Questions must be written from public official documentation and must never come from a real exam, a braindump or an official practice test.
