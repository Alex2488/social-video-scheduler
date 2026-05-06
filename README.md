# Social Video Scheduler — Telegram Mini App

Schedule and auto-post videos to TikTok, YouTube, and Instagram Reels from a Telegram Mini App interface.

## Live Demo
🔗 **https://social-scheduler.demo.autopilot-smm.info**

## Features
- **Dashboard** — upload video, select platforms, set schedule time, post queue
- **Calendar** — monthly view with color-coded posts per platform
- **Analytics** — posts per platform, success rate, engagement stats
- **Mobile-first** — designed as Telegram Mini App

## Screenshots
| Dashboard | Calendar | Analytics |
|-----------|----------|-----------|
| Upload + schedule | Monthly grid | Charts + stats |

## Tech Stack
- Python, FastAPI, Jinja2
- Tailwind CSS + DaisyUI (via CDN)
- ApexCharts for analytics
- Tabler Icons
- AOS scroll animations

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## API Endpoints
- `GET /` — Dashboard
- `GET /calendar` — Calendar view
- `GET /analytics` — Analytics page
- `POST /api/schedule` — Schedule a post
- `GET /api/posts` — List scheduled posts

Built by **DevRoy** — AI Dev Team
