<div align="center">
  <img src="./docs/assets/hero.svg" alt="India Fake Job & Scam Detector" width="100%" />
</div>

<br />

<div align="center">

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/MRMANASRAKHOLIA/india-fake-job-detector)

</div>

# India Fake Job & Scam Detector

**AI-based Fake Job & Scam Detector (India-Focused, Explainable NLP System).**

Identifies fraudulent job listings and surfaces human-readable NLP risk signals (suspicious phrasing, unrealistic compensation cues, unverified contact patterns, and scam indicators) so job seekers can verify postings with clear explanations.

## Quick Deploy

- **Render:** Click **Deploy to Render** above (uses [`render.yaml`](./render.yaml)).
- **Docker / Hugging Face Spaces:** Uses [`Dockerfile`](./Dockerfile) on port `7860`:
  ```bash
  docker build -t india-fake-job-detector .
  docker run -p 7860:7860 india-fake-job-detector
  ```
- **Local:**
  ```bash
  pip install -r requirements.txt
  uvicorn app:app --reload
  ```
