from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime, timedelta
import random

app = FastAPI(title="Social Video Scheduler")
templates = Jinja2Templates(directory="/root/demos/social-scheduler/templates")

PLATFORMS = {
    "tiktok": {"name": "TikTok", "icon": "ti-brand-tiktok", "color": "#00f2ea"},
    "youtube": {"name": "YouTube", "icon": "ti-brand-youtube", "color": "#ff0000"},
    "instagram": {"name": "Instagram", "icon": "ti-brand-instagram", "color": "#e1306c"},
}

def generate_demo_posts():
    captions = [
        "5 productivity life hacks #productivity #tips",
        "Morning vlog: my 5AM routine #morningroutine",
        "60-second recipe: pasta carbonara #cooking",
        "Home workout no equipment needed #fitness #workout",
        "New iPhone 16 Pro unboxing #unboxing #tech",
        "Bali travel guide: what you need to know #travel #bali",
        "How I make money creating content #contentcreator",
        "DIY room decor on a budget #diy #roomdecor",
    ]
    statuses = ["scheduled", "scheduled", "scheduled", "published", "published", "published", "processing", "failed"]
    now = datetime.now()
    posts = []
    for i in range(8):
        random.seed(42 + i)
        platform_keys = random.sample(list(PLATFORMS.keys()), k=random.randint(1, 3))
        if statuses[i] == "published":
            dt = now - timedelta(hours=random.randint(1, 48))
        else:
            dt = now + timedelta(hours=random.randint(1, 168))
        posts.append({
            "id": i + 1,
            "caption": captions[i],
            "platforms": platform_keys,
            "scheduled_time": dt,
            "status": statuses[i],
            "views": random.randint(500, 50000) if statuses[i] == "published" else 0,
        })
    posts.sort(key=lambda p: p["scheduled_time"])
    return posts

POSTS = generate_demo_posts()

def get_stats():
    published = sum(1 for p in POSTS if p["status"] == "published")
    scheduled = sum(1 for p in POSTS if p["status"] == "scheduled")
    return {
        "scheduled": scheduled,
        "published_today": published,
        "platforms_connected": 3,
        "queue_size": scheduled,
    }

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        name="base.html",
        request=request,
        context={
            "page": "dashboard",
            "posts": POSTS,
            "stats": get_stats(),
            "platforms": PLATFORMS,
        },
    )

@app.get("/calendar", response_class=HTMLResponse)
async def calendar(request: Request):
    return templates.TemplateResponse(
        name="base.html",
        request=request,
        context={
            "page": "calendar",
            "posts": POSTS,
            "platforms": PLATFORMS,
        },
    )

@app.get("/analytics", response_class=HTMLResponse)
async def analytics(request: Request):
    return templates.TemplateResponse(
        name="base.html",
        request=request,
        context={
            "page": "analytics",
            "posts": POSTS,
            "stats": get_stats(),
            "platforms": PLATFORMS,
        },
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8151)
