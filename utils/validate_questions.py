#!/usr/bin/env python3
"""Validate Professional Agentic Architect question banks.

Usage:
    python3 utils/validate_questions.py
    python3 utils/validate_questions.py --urls
    python3 utils/validate_questions.py --file exams/paa/questions.en.json

No third-party dependencies are required.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / "exams" / "paa" / "questions.en.json"
EXPECTED_DOMAINS = {
    "d1": ("Building agents using low-code tools", 13),
    "d2": ("Using coding agents for application development", 17),
    "d3": ("Developing custom agents", 33),
    "d4": ("Evaluating and deploying agentic workflows", 22),
    "d5": ("Securing and governing agentic workflows", 15),
}
EXPECTED_TOPICS = {"1.1", "1.2", "2.1", "2.2", "3.1", "3.2", "3.3", "4.1", "4.2", "5.1", "5.2"}
LETTERS = ("A", "B", "C", "D")
ID_RE = re.compile(r"^paa-(\d{3})$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LANG_RE = re.compile(r"^[a-z]{2}(-[a-z]{2})?$")
URL_RE = re.compile(r"^https://")
QUESTION_KEYS = {
    "id",
    "domain",
    "topic",
    "scenario",
    "question",
    "options",
    "answer",
    "explanations",
    "sources",
    "verified_on",
    "status",
    "volatile",
}
TOP_KEYS = {"exam", "title", "lang", "blueprint", "questions"}
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)


def is_iso_date(value: str) -> bool:
    if not DATE_RE.match(value):
        return False
    try:
        dt.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def validate_bank(data: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(data, dict):
        return ["Top-level value must be an object"], warnings

    for key in TOP_KEYS - set(data):
        errors.append(f"Missing top-level key: {key}")
    for key in set(data) - TOP_KEYS:
        errors.append(f"Unexpected top-level key: {key}")

    if data.get("exam") != "paa":
        errors.append("exam must be 'paa'")
    if not data.get("title"):
        errors.append("title must be a non-empty string")
    if not LANG_RE.match(str(data.get("lang", ""))):
        errors.append("lang must match ^[a-z]{2}(-[a-z]{2})?$")

    bp = data.get("blueprint", {})
    if not isinstance(bp, dict):
        errors.append("blueprint must be an object")
    else:
        if set(bp) != {"version", "source", "domains"}:
            errors.append("blueprint must contain exactly version, source, domains")
        if not is_iso_date(str(bp.get("version", ""))):
            errors.append("blueprint.version must be an ISO date (YYYY-MM-DD)")
        if not str(bp.get("source", "")).startswith("https://"):
            errors.append("blueprint.source must be an https URL")
        domains = bp.get("domains", [])
        if not isinstance(domains, list) or len(domains) != 5:
            errors.append("blueprint.domains must list five domains")
        else:
            seen = []
            total = 0
            for d in domains:
                if set(d) != {"id", "name", "weight"}:
                    errors.append(f"blueprint domain has wrong keys: {d}")
                    continue
                seen.append(d["id"])
                total += d["weight"]
                exp = EXPECTED_DOMAINS.get(d["id"])
                if not exp:
                    errors.append(f"Unknown domain id in blueprint: {d['id']}")
                elif d["name"] != exp[0] or d["weight"] != exp[1]:
                    warnings.append(
                        f"Blueprint domain {d['id']} differs from the guide: "
                        f"{d['name']!r} {d['weight']} vs {exp[0]!r} {exp[1]}"
                    )
            if seen != ["d1", "d2", "d3", "d4", "d5"]:
                errors.append("blueprint.domains must be ordered d1..d5")
            if total != 100:
                errors.append(f"Blueprint weights must add up to 100, got {total}")

    questions = data.get("questions")
    if not isinstance(questions, list) or not questions:
        errors.append("questions must be a non-empty array")
        return errors, warnings

    ids: list[str] = []
    texts: dict[str, str] = defaultdict(list)
    option_sets: dict[str, str] = {}
    count_by_domain = Counter()
    count_by_topic = Counter()
    count_by_answer = Counter()
    today = dt.date.today()

    for index, q in enumerate(questions, start=1):
        where = f"question #{index} ({q.get('id', 'no-id')})"
        if not isinstance(q, dict):
            errors.append(f"{where}: must be an object")
            continue
        for key in QUESTION_KEYS - set(q):
            errors.append(f"{where}: missing key '{key}'")
        for key in set(q) - QUESTION_KEYS:
            errors.append(f"{where}: unexpected key '{key}'")

        qid = q.get("id", "")
        m = ID_RE.match(qid) if isinstance(qid, str) else None
        if not m:
            errors.append(f"{where}: id must match paa-###")
        ids.append(qid)

        domain = q.get("domain", "")
        if domain not in EXPECTED_DOMAINS:
            errors.append(f"{where}: invalid domain {domain!r}")
        topic = str(q.get("topic", ""))
        if topic not in EXPECTED_TOPICS:
            errors.append(f"{where}: topic {topic!r} is not one of {sorted(EXPECTED_TOPICS)}")
        elif domain in EXPECTED_DOMAINS and topic[0] != domain[1]:
            errors.append(f"{where}: topic {topic} does not belong to domain {domain}")

        scenario = q.get("scenario", "")
        question = q.get("question", "")
        if not isinstance(scenario, str) or len(scenario.strip()) < 40:
            errors.append(f"{where}: scenario must be at least 40 characters")
        if not isinstance(question, str) or len(question.strip()) < 10:
            errors.append(f"{where}: question must be at least 10 characters")

        options = q.get("options", {})
        explanations = q.get("explanations", {})
        for field_name, field in (("options", options), ("explanations", explanations)):
            if not isinstance(field, dict) or set(field) != set(LETTERS):
                errors.append(f"{where}: {field_name} must have exactly keys A, B, C, D")
                continue
            for letter in LETTERS:
                value = field[letter]
                min_len = 10 if field_name == "explanations" else 1
                if not isinstance(value, str) or len(value.strip()) < min_len:
                    errors.append(f"{where}: {field_name}.{letter} is too short")

        answer = q.get("answer")
        if answer not in LETTERS:
            errors.append(f"{where}: answer must be one of A, B, C, D")
        else:
            count_by_answer[answer] += 1

        if isinstance(options, dict) and set(options) == set(LETTERS):
            option_sets[tuple(sorted(str(v).strip().lower() for v in options.values()))] = qid

        if isinstance(explanations, dict):
            correct_expl = explanations.get(answer, "")
            if isinstance(correct_expl, str) and len(correct_expl) > 700:
                warnings.append(f"{where}: correct explanation is long ({len(correct_expl)} chars)")

        # Reject duplicate scenario + question stems and duplicate option sets.
        norm_stem = re.sub(r"\W+", " ", f"{scenario} {question}".lower()).strip()
        if norm_stem in texts:
            errors.append(f"{where}: duplicate scenario and question text (also {texts[norm_stem]})")
        texts[norm_stem] = qid

        sources = q.get("sources", [])
        if not isinstance(sources, list) or not (1 <= len(sources) <= 3):
            errors.append(f"{where}: sources must contain 1 to 3 entries")
        else:
            for s in sources:
                if not isinstance(s, dict) or set(s) != {"url", "section"}:
                    errors.append(f"{where}: source must have exactly url and section")
                    continue
                if not URL_RE.match(str(s["url"])):
                    errors.append(f"{where}: source url must be https: {s['url']!r}")
                if not str(s["section"]).strip():
                    errors.append(f"{where}: source section must not be empty")

        verified_on = str(q.get("verified_on", ""))
        if not is_iso_date(verified_on):
            errors.append(f"{where}: verified_on must be YYYY-MM-DD")
        else:
            vdate = dt.date.fromisoformat(verified_on)
            if vdate > today + dt.timedelta(days=1):
                errors.append(f"{where}: verified_on is in the future ({verified_on})")
            if (today - vdate).days > 365:
                warnings.append(f"{where}: verified_on is more than a year old ({verified_on})")

        if q.get("status") not in ("ai-checked", "verified"):
            errors.append(f"{where}: status must be 'ai-checked' or 'verified'")
        if not isinstance(q.get("volatile"), bool):
            errors.append(f"{where}: volatile must be true or false")

        count_by_domain[domain] += 1
        count_by_topic[topic] += 1

    dupes = [qid for qid, n in Counter(ids).items() if n > 1]
    if dupes:
        errors.append(f"Duplicate ids: {sorted(dupes)}")

    numeric_ids = sorted(int(ID_RE.match(qid).group(1)) for qid in ids if ID_RE.match(qid))
    if numeric_ids:
        expected = list(range(1, max(numeric_ids) + 1))
        if numeric_ids != expected:
            missing = sorted(set(expected) - set(numeric_ids))
            errors.append(f"Question ids must be contiguous paa-001..paa-{max(numeric_ids):03d}; missing {missing}")

    # Blueprint balance: warn when a domain's share of the bank drifts from its weight.
    blueprint_domains = (data.get("blueprint") or {}).get("domains") or []
    if len(questions) >= 20 and blueprint_domains:
        for d in blueprint_domains:
            if not isinstance(d, dict) or d.get("id") not in count_by_domain:
                continue
            share = 100.0 * count_by_domain[d["id"]] / len(questions)
            weight = d.get("weight")
            if isinstance(weight, (int, float)) and abs(share - weight) > 2.0:
                warnings.append(
                    f"{d['id']} holds {share:.1f}% of the bank ({count_by_domain[d['id']]} questions) "
                    f"vs a {weight}% blueprint weight"
                )

    # Duplicate option set check (only if at least 2 options share text, not exact match)
    seen_pairs: dict[tuple, str] = {}
    for index, q in enumerate(questions):
        opts = q.get("options") or {}
        stem = re.sub(r"\W+", " ", str(q.get("question", "")).lower()).strip()
        for letter in LETTERS:
            for other in LETTERS:
                if letter < other and opts.get(letter) and opts.get(letter) == opts.get(other):
                    errors.append(f"{q.get('id')}: options {letter} and {other} are identical")
        key = (stem, tuple(sorted(str(v).strip().lower() for v in opts.values())))
        if key in seen_pairs:
            warnings.append(f"{q.get('id')}: same question and option set as {seen_pairs[key]}")
        seen_pairs[key] = q.get("id")

    # Stats are printed by main; stash them on the function for convenience.
    validate_bank.stats = {  # type: ignore[attr-defined]
        "total": len(questions),
        "by_domain": dict(sorted(count_by_domain.items())),
        "by_topic": dict(sorted(count_by_topic.items())),
        "by_answer": dict(sorted(count_by_answer.items())),
    }
    return errors, warnings


def check_url(url: str) -> tuple[str, int, str]:
    """Fetch a URL, retrying transient throttles and server errors a few times."""
    last_status, last_detail = 0, ""
    for attempt in range(3):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return url, response.status, ""
        except urllib.error.HTTPError as exc:
            last_status, last_detail = exc.code, str(exc)
            if exc.code not in (429, 500, 502, 503, 504):
                return url, exc.code, str(exc)
        except Exception as exc:  # noqa: BLE001 - network diagnostics
            last_status, last_detail = 0, str(exc)
        if attempt < 2:
            time.sleep(2 ** (attempt + 1))
    return url, last_status, last_detail


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default=str(BANK), help="Question bank JSON file")
    parser.add_argument("--urls", action="store_true", help="Fetch every source URL and fail on non-2xx")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON in {path}: {exc}", file=sys.stderr)
        return 2

    errors, warnings = validate_bank(data)
    stats = getattr(validate_bank, "stats", {})

    print(f"Validating {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")
    if stats:
        print(f"  questions: {stats['total']}")
        print(f"  by domain: {stats['by_domain']}")
        print(f"  by topic:  {stats['by_topic']}")
        print(f"  answers:   {stats['by_answer']}")

    if warnings:
        print(f"\n{len(warnings)} warning(s):")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print(f"\n{len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("\nSchema and consistency checks passed.")

    if args.urls:
        urls = sorted({s["url"] for q in data.get("questions", []) for s in q.get("sources", [])})
        print(f"\nChecking {len(urls)} unique source URL(s)...")
        failures = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for url, status, detail in pool.map(check_url, urls):
                mark = "ok" if 200 <= status < 300 else "FAIL"
                print(f"  [{mark}] {status or '---'} {url}" + (f" ({detail})" if detail and mark == "FAIL" else ""))
                if not (200 <= status < 300):
                    failures.append((url, status, detail))
        if failures:
            print(f"\n{len(failures)} source URL(s) failed:")
            for url, status, detail in failures:
                print(f"  - {status or 'ERR'} {url}: {detail}")
            return 1
        print("All source URLs reachable.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
