# Deployment

## Publish to GitHub
```bash
cd adssu-classroom-cleanliness-dashboard
git init && git add . && git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-username>/adssu-classroom-cleanliness-dashboard.git
git push -u origin main
```

## GitHub Pages
1. Repository → **Settings → Pages**.
2. Source: **Deploy from a branch** → branch `main`, folder `/ (root)`.
3. Open `https://<your-username>.github.io/adssu-classroom-cleanliness-dashboard/` (root `index.html` redirects to the dashboard).

## Updating
Replace `data/raw/survey_responses.xlsx`, run `python src/analyze.py`, commit and push.
