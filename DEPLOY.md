# SARATHI — Deployment Guide

## Run Locally
```bash
pip install streamlit plotly pandas numpy
streamlit run app.py
```

## Deploy on Streamlit Cloud (Free, 5 min)
1. Push to GitHub repo
2. Go to share.streamlit.io
3. Connect repo → select app.py
4. Deploy

## Deploy on any server
```bash
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

## Offline Demo (DRDO presentation)
```bash
streamlit run app.py --server.port 8501 --browser.gatherUsageStats false
```
Then open: http://localhost:8501
