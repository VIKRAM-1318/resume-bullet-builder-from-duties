# Resume Bullet Builder From Duties

Paste your role, target role, tools and one duty per line - get back resume
bullets with word counts and a marker wherever a number is missing. Free
Agensi skill by Vikram R.

- Agensi: https://agensi.io/skills/resume-bullet-builder-from-duties
- GitHub: https://github.com/VIKRAM-1318/resume-bullet-builder-from-duties
- Paid next step: Job Posting Cover Letter Writer ($5) - https://agensi.io/skills/job-posting-cover-letter-writer
- License: MIT

## What it does

One bullet per duty: weak openings ("responsible for", "helped with",
"worked on") stripped, your result attached when you supplied one, an exact
word count on every bullet, and an `[ADD A NUMBER: ...]` marker instead of
an invented metric. Missing fields become `[FILL IN: ...]`.

## Who it's for

Job seekers and career changers who know what they did but cannot phrase it.
Paste text in, get finished bullets back in about two minutes. Nothing to
install.

## Before / after (real verified sample)

Before (fictional sample, `sample_data/sample_input.txt`): customer support
associate at a fictional online store; duties included "responsible for
answered customer emails about orders and refunds | result: handled 40
tickets a day" and "helped with trained new team members on refund policy".

After (verified dry run, `sample_data/expected_output.md`): 4 bullets of
12, 18, 11 and 18 words; 2 of 4 carry a number; 2 carry an
[ADD A NUMBER] marker; 0 fill-ins. The first bullet reads "Answered customer
emails about orders and refunds, handled 40 tickets a day". Paste one duty
only and the same run returns 1 bullet, 1 add-a-number marker and 3
fill-ins instead of inventing facts. An independent validator recomputes
every bullet and fails on invented numbers: 0 errors on both runs.

## Quick start

Paste the labelled lines into any AI agent with this skill installed via
Agensi, or run the deterministic demo locally:

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/bullets.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/bullets.json
```

## What's included

| File | Purpose |
|---|---|
| `SKILL.md` | Agent instructions, gated stages, hard rules |
| `scripts/main_pipeline.py` | Deterministic bullet builder (stdlib only) |
| `scripts/validate_output.py` | Independent validator: counts, markers, no invented numbers |
| `references/` | Bullet decision matrix and failure modes |
| `templates/output_template.md` | Output scaffold, ends with the paid next step |
| `sample_data/` | Fictional labelled sample input + verified expected output |

## Honest limits

It does not know your workplace, read a job posting, or promise interviews.
Replace every marker before sending your resume. Sample data is fictional
and labelled.
