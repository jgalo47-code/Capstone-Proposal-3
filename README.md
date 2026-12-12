# Classroom Cleanliness Assessment and Interactive Decision Support Dashboard
### Facility Management at Agusan del Sur State University (ADSSU)

A student-survey-based assessment of classroom cleanliness at ADSSU, with a static interactive dashboard that helps facility managers see **which conditions and colleges need attention first**.

**Live demo:** enable GitHub Pages (see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)) and open `/dashboard/`.

## Key findings (n = 24)

| Metric | Result |
|---|---|
| Mean cleanliness index (0–100) | **46.6** (median 42.4) |
| Respondents rating classrooms Poor / Needs improvement | **15 of 24 (62.5%)** |
| Lowest-scoring areas | Enough trash bins (35.4), Pest/insect-free (39.6), Damaged facilities addressed (40.6) |
| Most observed problem | Scattered garbage (11 of 24) |
| Cleaning rarely or never observed | 18 of 24 (75%) |
| Problems never reported | 14 of 24 (58%) |
| Believe a digital monitoring system would help | 22 Yes, 2 Maybe |
| Most wanted feature | Identification of classrooms needing cleaning (13 of 24) |

Full discussion: [docs/FINDINGS.md](docs/FINDINGS.md).

## Repository structure

```
├── dashboard/            Static dashboard (index.html + generated data.js)
├── data/
│   ├── raw/              Original Google Forms export (.xlsx)
│   └── processed/        Cleaned, coded responses (CSV)
├── docs/                 Methodology, data dictionary, findings, recommendations, deployment
├── outputs/summary.json  Computed statistics
├── src/analyze.py        Cleaning + analysis pipeline
├── requirements.txt
└── LICENSE
```

## Quick start

```bash
pip install -r requirements.txt
python src/analyze.py            # regenerates data/processed, outputs/, dashboard/data.js
cd dashboard && python -m http.server 8000   # open http://localhost:8000
```

To update the dashboard with new responses, replace `data/raw/survey_responses.xlsx` (same column order) and re-run the script.

## Documentation

- [Methodology](docs/METHODOLOGY.md) – instrument, scales, index computation
- [Data dictionary](docs/DATA_DICTIONARY.md) – every column in the processed CSV
- [Findings](docs/FINDINGS.md) – results and interpretation
- [Recommendations](docs/RECOMMENDATIONS.md) – actions for facility management
- [Deployment](docs/DEPLOYMENT.md) – publishing on GitHub Pages

## Limitations

Small, self-selected sample (24 students, 67% 4th-year); results are indicative, not statistically representative of ADSSU. See [Methodology](docs/METHODOLOGY.md#limitations).

## Data privacy

The survey contains no names or contact details. Timestamps are retained at date level only in the processed file. Remove `data/raw` before publishing if your ethics protocol requires it.

## License

MIT – see [LICENSE](LICENSE).
