<div align="center">
  <img src="./docs/assets/hero.svg" alt="India Fake Job & Scam Detector" width="100%" />
</div>

<br />

<div align="center">

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/MRMANASRAKHOLIA/india-fake-job-detector)
[![GitHub Stars](https://img.shields.io/github/stars/MRMANASRAKHOLIA/india-fake-job-detector?style=flat&color=a78bfa)](https://github.com/MRMANASRAKHOLIA/india-fake-job-detector/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/MRMANASRAKHOLIA/india-fake-job-detector?color=38bdf8)](https://github.com/MRMANASRAKHOLIA/india-fake-job-detector/commits/main)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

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

---

## Star History

<div align="center">
  <a href="https://star-history.com/#MRMANASRAKHOLIA/india-fake-job-detector&Date">
    <img src="https://api.star-history.com/svg?repos=MRMANASRAKHOLIA/india-fake-job-detector&type=Date" alt="Star History Chart" width="100%" />
  </a>
</div>
