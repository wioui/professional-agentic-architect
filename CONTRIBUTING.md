# Contributing

Thanks for helping make this a better study resource. Corrections, clearer explanations, additional questions and translations are welcome.

## Ground rules

**Never submit a question from a real exam.** That includes anything you remember from a live exam, a braindump, an official practice test or a sample-question form. Every question here is written from public official documentation. Certification content is confidential under Google's certification terms, and pull requests that look like recalled exam content are closed.

Questions are reviewed against three questions:

1. Is every claim in the answer and in each explanation actually stated on a linked official page?
2. Is there one clearly best option under the constraints in the scenario?
3. Is the wording original, rather than copied from documentation?

## Fixing a question

Edit `exams/paa/questions.en.json` and change only what is needed. If you change an answer or an explanation, update `verified_on` to today's date.

Checklist:

- [ ] `scenario` gives the role, system, constraints and symptom; `question` asks for a decision.
- [ ] Exactly four options (`A`–`D`), one clearly best.
- [ ] Every option has its own explanation that says why it is right or the specific reason it is wrong.
- [ ] `sources` has one to three entries. Each `url` is an official documentation page that returns HTTP 200, and each `section` is a real heading or clearly named section on that page.
- [ ] `verified_on` is the day you last read the source. Set `volatile` to `true` when the answer depends on a model name, price, quota or preview feature.
- [ ] The text is your own wording. Do not copy sentences from documentation.

Then run:

```bash
python3 utils/validate_questions.py --urls
python3 utils/build_practice.py
```

Commit the question bank, `practice/data.js` and `exams/paa/practice.en.md` together.

## Adding a question

1. Pick the next free id (`paa-101`, `paa-102`, ...).
2. Choose the `domain` (`d1`–`d5`) and `topic` (`1.1`–`5.2`) from the [exam guide](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf). The topic's first digit must match the domain number.
3. Read the official page you will cite. Write a scenario that turns on one constraint or trade-off, then craft three distractors that represent mistakes engineers actually make.
4. Add the object to `exams/paa/questions.en.json` and run the checks above.

Useful product names as of December 2026: **Gemini Enterprise Agent Platform**, **Agent Runtime** (formerly Agent Engine), **Agent Platform Sessions**, **Memory Bank**, **Agent Gateway**, **Agent Registry**, **Agent Identity**, **Agent Search** (formerly Vertex AI Search), **Agent Retrieval**, **Vector Search**, **RAG Engine**, **Gen AI evaluation service**, **Model Armor**, **CX Agent Studio**, **Workflow Builder** (formerly Agent Designer), **Agents CLI**, **Antigravity**, **Skill Registry**, **Model Garden**. Avoid retired names such as "Vertex AI Agent Engine", "Vertex AI Search" or "Agent Builder" except when explaining the rename.

## Adding a translation

Copy `exams/paa/questions.en.json` to `exams/paa/questions.<lang>.json` using a two-letter language code (`fr`, `de`, `pt-br`, ...). Translate `title`, `scenario`, `question`, `options`, `explanations` and `sources[].section`. Keep `id`, `domain`, `topic`, `answer`, URLs, dates and flags unchanged so translations stay aligned. Validate with:

```bash
python3 utils/validate_questions.py --file exams/paa/questions.<lang>.json --urls
```

The practice lab currently loads `practice/data.js` built from the English bank. To build another language, point `BANK_PATH` in `utils/build_practice.py` at the translated file and save the output to a separate path.

## Changing the practice app or scripts

`practice/index.html` is a single self-contained file: inline CSS and JavaScript, no external libraries or network calls. `utils/*.py` use only the Python 3 standard library. Keep it that way. After editing the script, extract it and check the syntax:

```bash
python3 - <<'EOF'
import re
html = open("practice/index.html", encoding="utf-8").read()
open("/tmp/paa-app.js", "w", encoding="utf-8").write("\n".join(re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)))
EOF
node --check /tmp/paa-app.js
```

## Wrong answer?

Open an issue with the "Wrong answer" template. Include the question id and the page that contradicts the answer. If you can, include the exact quote from the official documentation.

## License of contributions

By opening a pull request you agree that your contribution is published under the repository licenses: [CC BY-NC 4.0](LICENSE) for questions, guide text and generated files, and the [MIT License](LICENSE-CODE) for scripts and the practice app.
