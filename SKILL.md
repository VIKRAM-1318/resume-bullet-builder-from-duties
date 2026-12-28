---
name: resume-bullet-builder-from-duties
description: Paste your role, target role, tools and one duty per line; get back resume bullets with word counts and a marker wherever a number is missing. Numbers are never invented.
when_to_use: When a job seeker knows what they did at work but their resume bullets sound weak or vague, and they want honest bullets in about two minutes.
allowed-tools: []
version: 1.0.0
---

# Resume Bullet Builder From Duties

## What it does

Paste your role, the role you want, the tools you used and one duty per
line, and get back **one resume bullet per duty**, each with a **word
count**, a count of **how many bullets carry a number**, and an
`[ADD A NUMBER: ...]` marker on every bullet that still needs one.

## Who it's for

Job seekers, career changers and students whose resume says "responsible
for..." and who want bullets that show what they actually did. Nothing to
install, no account: paste text in, get finished bullets back.

## How to use it

```text
role: <your current or most recent role>
target_role: <the role you are applying for>
tools: <comma-separated tools or software you used>
duty: <what you did> | result: <the result, with a number if you know one>
duty: <next duty>
```

## Gated stages

1. **Stage 1 - intake.** Missing role, target role or tools become
   `[FILL IN: ...]` markers. Nothing is guessed.
2. **Stage 2 - weak openings removed.** "Responsible for", "helped with"
   and "worked on" are stripped so the bullet starts with your action.
3. **Stage 3 - numbers checked.** A bullet with no number in your input
   gets an `[ADD A NUMBER: ...]` marker. Numbers are never invented.
4. **Stage 4 - counts and next step.** Every bullet gets a word count,
   plus a skills line from your tools. The paid next step is
   **Job Posting Cover Letter Writer ($5)**.

## Hard rules

1. **Invent nothing.** No number, result, tool or employer that was not in
   your input.
2. A result is only attached to a bullet if you supplied it on that line.
3. Replace every `[ADD A NUMBER: ...]` and `[FILL IN: ...]` before sending.

## Example session

Input (fictional sample, `sample_data/sample_input.txt`): customer support
associate at a fictional online store, 4 duties, tools Zendesk, Google
Sheets, Slack. Output (verified dry run, full text in
`sample_data/expected_output.md`): **4 bullets of 12, 18, 11 and 18 words;
2 of 4 carry a number (40 tickets a day, 12 articles); 2 carry an
[ADD A NUMBER] marker; 0 fill-ins**; validator 0 errors. An input with one
duty only produced 1 bullet, 1 add-a-number marker and 3 fill-ins instead
of invented facts, also 0 validator errors.

## How it works

Fixed cleaning rules plus deterministic counting, no guesswork. The package
includes a Python 3 (standard library only) demo of the same rules plus an
independent validator that recomputes bullets and fails on any invented
number.

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/bullets.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/bullets.json
# bullets=4 with_number=2 add_number=2 fill_ins=0 / 0 errors
```

## Honest limits

It rewrites what you tell it; it does not know your workplace, check a job
posting, or promise interviews. Bullets are only as strong as the duties
and numbers you supply. Sample data is fictional and labelled.

## License

MIT - see `LICENSE`.
