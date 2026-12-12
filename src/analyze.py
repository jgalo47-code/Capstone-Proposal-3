"""Cleans the survey export and produces processed data, summary stats and dashboard data.

Usage:  python src/analyze.py
"""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data/raw/survey_responses.xlsx"

OBS = {  # 4-point scale (1 Very Low .. 4 High)
    "Floors free from dust, dirt, litter": "Classroom floors are free from dust, dirt, and litter.",
    "Chairs/tables clean and arranged": "Chairs and tables are clean and properly arranged.",
    "Board is clean": "Blackboard or whiteboard is clean.",
    "Trash bins available, not overflowing": "Trash bins are available and not overflowing.",
    "Pleasant, comfortable environment": "The classroom has a pleasant and comfortable environment.",
    "Windows, doors, walls clean": "Windows, doors, and walls are clean.",
}
LIK = {  # 5-point agreement scale
    "Students dispose of trash properly": "Students properly dispose of their trash.",
    "Trash bins in accessible areas": "Trash bins are placed in accessible areas.",
    "Garbage collected regularly": "Garbage is collected regularly.",
    "No unpleasant odors": "The classroom does not have unpleasant odors.",
    "Free from pests and insects": "The classroom is free from pests and insects.",
    "Lights and fans working": "Classroom lights and electric fans are functioning properly.",
    "Floors and ceilings in good condition": "Classroom floors and ceilings are in good condition.",
    "Desks and chairs safe and usable": "Desks and chairs are safe and usable.",
    "Enough trash bins": "The classroom has enough trash bins.",
    "Damaged facilities reported and addressed": "Damaged classroom facilities are reported and addressed.",
}

def main():
    d = pd.read_excel(RAW)
    c = list(d.columns)
    out = pd.DataFrame({
        "response_id": range(1, len(d) + 1),
        "submitted": d[c[0]].dt.date.astype(str),
        "college": d[c[1]].str.strip(),
        "year_level": d[c[2]].str.strip(),
        "classroom_reported": d[c[3]].astype(str).str.strip(),
        "usage_frequency": d[c[4]].str.strip(),
        "overall_rating_5": d[c[5]],
    })
    for i, k in enumerate(OBS):  # columns G-L (index 6-11)
        out[k] = d[c[6 + i]].astype(str).str.extract(r"(\d)")[0].astype(int)
    for i, k in enumerate(LIK):  # columns M-V (index 12-21)
        out[k] = d[c[12 + i]].astype(int)
    out["cleaning_observed"] = d[c[22]]
    out["notice_dirty_when"] = d[c[23]]
    out["common_problem"] = d[c[24]]
    out["report_frequency"] = d[c[25]]
    out["problem_text"] = d[c[26]].fillna("")
    out["suggestion_text"] = d[c[27]].fillna("")
    out["digital_system_helpful"] = d[c[28]]
    out["preferred_feature"] = d[c[29]]

    # Cleanliness index 0-100 (mean of rescaled items)
    obs_n = (out[list(OBS)] - 1) / 3
    lik_n = (out[list(LIK)] - 1) / 4
    out["cleanliness_index"] = (pd.concat([obs_n, lik_n], axis=1).mean(axis=1) * 100).round(1)
    out["rating_band"] = pd.cut(out.cleanliness_index, [-1, 33.3, 50, 66.7, 101],
                                labels=["Poor", "Needs improvement", "Fair", "Good"]).astype(str)
    out.to_csv(ROOT / "data/processed/responses_clean.csv", index=False)

    items = []
    for k in OBS: items.append(dict(item=k, scale=4, mean=round(out[k].mean(), 2), index=round(((out[k]-1)/3).mean()*100, 1), group="Observed condition"))
    for k in LIK: items.append(dict(item=k, scale=5, mean=round(out[k].mean(), 2), index=round(((out[k]-1)/4).mean()*100, 1), group="Facility & waste management"))
    items.sort(key=lambda x: x["index"])
    for i in items: i["priority"] = "High" if i["index"] < 40 else ("Medium" if i["index"] < 55 else "Low")

    def by(col):
        g = out.groupby(col).agg(n=("response_id", "count"), index=("cleanliness_index", "mean")).round(1).reset_index()
        return g.sort_values("index").to_dict("records")
    vc = lambda col: out[col].value_counts().to_dict()
    summary = dict(
        n=len(out), mean_index=round(out.cleanliness_index.mean(), 1),
        median_index=round(out.cleanliness_index.median(), 1),
        overall_rating_mean=round(out.overall_rating_5.mean(), 2),
        bands=vc("rating_band"), items=items,
        by_college=by("college"), by_year=by("year_level"),
        cleaning_observed=vc("cleaning_observed"), notice_dirty_when=vc("notice_dirty_when"),
        common_problem=vc("common_problem"), report_frequency=vc("report_frequency"),
        digital_helpful=vc("digital_system_helpful"), preferred_feature=vc("preferred_feature"),
        usage=vc("usage_frequency"),
        responses=out[["response_id", "college", "year_level", "cleanliness_index", "rating_band", "common_problem"]].to_dict("records"),
    )
    (ROOT / "outputs/summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (ROOT / "dashboard/data.js").write_text("window.ADSSU_DATA = " + json.dumps(summary, default=str) + ";\n")
    print(json.dumps({k: summary[k] for k in ("n","mean_index","median_index","bands","by_college")}, indent=1))
    for i in items: print(i)

main()
