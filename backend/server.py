import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from leetcode_client import fetch_user_stats

app = FastAPI()

# Allows a frontend running on a different local port to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

USERNAMES = ["tourist", "neal"]
CACHE_TTL_SECONDS = 900  # 15 minutes

cached_board = []
last_updated = 0.0

def build_leaderboard():
    rows = []
    for name in USERNAMES:
        stats = fetch_user_stats(name)
        if stats:
            rows.append(stats)
        time.sleep(0.5)

    rows.sort(key=lambda x: x["score"], reverse=True)
    for idx, row in enumerate(rows, start=1):
        row["rank"] = idx
    return rows

@app.get("/api/leaderboard")
def get_leaderboard():
    global cached_board, last_updated
    now = time.time()

    if not cached_board or (now - last_updated) > CACHE_TTL_SECONDS:
        cached_board = build_leaderboard()
        last_updated = now

    return {"updated_at": last_updated, "leaderboard": cached_board}