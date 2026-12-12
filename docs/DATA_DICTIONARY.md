# Data Dictionary — `data/processed/responses_clean.csv`

| Column | Type | Description |
|---|---|---|
| response_id | int | Sequential ID (1–24) |
| submitted | date | Submission date |
| college | text | CCIS, CTE, CAS, CA, CEIT, CBA |
| year_level | text | 2nd, 3rd or 4th Year |
| classroom_reported | text | Free-text classroom/building (not standardised) |
| usage_frequency | text | Every day, 3–4 times a week, 1–2 times a week, Occasionally |
| overall_rating_5 | int 1–5 | Overall classroom condition rating |
| Floors free from dust, dirt, litter | int 1–4 | 1 Very Low … 4 High |
| Chairs/tables clean and arranged | int 1–4 | |
| Board is clean | int 1–4 | |
| Trash bins available, not overflowing | int 1–4 | |
| Pleasant, comfortable environment | int 1–4 | |
| Windows, doors, walls clean | int 1–4 | |
| Students dispose of trash properly | int 1–5 | Agreement |
| Trash bins in accessible areas | int 1–5 | |
| Garbage collected regularly | int 1–5 | |
| No unpleasant odors | int 1–5 | |
| Free from pests and insects | int 1–5 | |
| Lights and fans working | int 1–5 | |
| Floors and ceilings in good condition | int 1–5 | |
| Desks and chairs safe and usable | int 1–5 | |
| Enough trash bins | int 1–5 | |
| Damaged facilities reported and addressed | int 1–5 | |
| cleaning_observed | text | How often cleaning is observed |
| notice_dirty_when | text | When the room is typically noticed to be dirty |
| common_problem | text | Selected most common problem |
| report_frequency | text | How often the student reports problems |
| problem_text | text | Open-ended: most common problem |
| suggestion_text | text | Open-ended: suggested improvements |
| digital_system_helpful | text | Yes / Maybe |
| preferred_feature | text | Preferred dashboard feature |
| cleanliness_index | float 0–100 | Derived; see Methodology |
| rating_band | text | Derived band |
