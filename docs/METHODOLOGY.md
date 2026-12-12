# Methodology

## Instrument
An online questionnaire (Google Forms) of 29 questions, collected 7–12 December 2026 from 24 ADSSU students. Sections:

1. **Profile** – college, year level, classroom/building, frequency of classroom use.
2. **Overall rating** – a single 1–5 rating of classroom conditions.
3. **Observed conditions (6 items, 4-point scale)** – 1 Very Low, 2 Low, 3 Average, 4 High: floors, chairs/tables, board, trash bins, pleasantness, windows/doors/walls.
4. **Facility and waste management (10 items, 5-point agreement scale)** – 1 = lowest agreement, 5 = highest: trash disposal, bin placement, garbage collection, odors, pests, lights/fans, floors/ceilings, desks/chairs, bin sufficiency, reporting of damage.
5. **Cleaning practices** – observed cleaning frequency, when dirt is noticed, common problems, reporting frequency.
6. **Open-ended** – most common problem, suggested improvements.
7. **Digital system** – perceived usefulness and desired dashboard features.

## Cleanliness Index
Each of the 16 rated items is rescaled to 0–1 using `(x − 1) / (max − 1)` (max = 4 or 5). A respondent's **Cleanliness Index** is the mean of their 16 rescaled items × 100. College and overall values are means of respondent indices.

| Band | Index |
|---|---|
| Poor | < 33.3 |
| Needs improvement | 33.3 – 50 |
| Fair | 50 – 66.7 |
| Good | ≥ 66.7 |

**Item priority** (dashboard table): item index < 40 → High, 40–55 → Medium, ≥ 55 → Low.

## Data cleaning
- Rating labels such as `3 Average` are converted to the integer 3.
- Free-text classroom names are retained as reported; they were not standardised, so analysis is by **college**, not building.
- The first rating question ("How would you rate the following classroom conditions?") is interpreted as an overall 1–5 rating and is reported separately, not included in the index.
- Blank open-ended answers are stored as empty strings.

## Limitations
- n = 24, self-selected; 16 of 24 are 4th-year students. College groups have 1–7 respondents (CBA has 1), so college comparisons are descriptive only.
- Perception-based, not an on-site inspection audit.
- Likert-type items are treated as interval for averaging, a common but debatable convention.
- The two scales differ in length; rescaling makes them comparable but not identical in meaning.
