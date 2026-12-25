# TechScholarPK

Scholarships for CS and IT students in Pakistan. Plain HTML and CSS, updated by a small Python pipeline.

- The `.html` files, `css/` and `images/` are the website.
- `pipeline/run.py` finds open scholarships with Claude, checks each one again on its official page, and rebuilds the site.
- `.github/workflows/website.yml` runs the pipeline every day and publishes the website to GitHub Pages.

A scholarship is published only if the second check confirms the official page, eligibility for Pakistani students and the same deadline. Everything else goes to `pipeline/data/review.json`. At most two are added per day, and expired ones are removed.

## Setup

1. Settings > Pages > Source: **GitHub Actions**
2. Settings > Secrets and variables > Actions > add `ANTHROPIC_API_KEY`

To run it on your own computer, put the key in `pipeline/.env` and use `python pipeline/run.py --dry-run`. Never commit that file.
