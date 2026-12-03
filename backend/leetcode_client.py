import time
import requests

URL = "https://leetcode.com/graphql"
QUERY = """
query getUserProfile($username: String!) {
  matchedUser(username: $username) {
    username
    submitStats: submitStatsGlobal {
      acSubmissionNum {
        difficulty
        count
      }
    }
  }
}
"""

HEADERS = {
    "Content-Type": "application/json",
    "Referer": "https://leetcode.com",
    "User-Agent": "Mozilla/5.0",
}

def fetch_user_stats(username: str):
    response = requests.post(
        URL,
        json={"query": QUERY, "variables": {"username": username}},
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    user = data.get("data", {}).get("matchedUser")
    if not user:
        return None

    counts = {"All": 0, "Easy": 0, "Medium": 0, "Hard": 0}
    for entry in user["submitStats"]["acSubmissionNum"]:
        counts[entry["difficulty"]] = entry["count"]

    score = counts["Easy"] * 1 + counts["Medium"] * 3 + counts["Hard"] * 5
    return {
        "username": username,
        "easy": counts["Easy"],
        "medium": counts["Medium"],
        "hard": counts["Hard"],
        "total": counts["All"],
        "score": score,
    }

if __name__ == "__main__":
    usernames = ["tourist", "neal"]  # Replace with your friends' usernames
    results = []

    for name in usernames:
        stats = fetch_user_stats(name)
        if stats:
            results.append(stats)
        time.sleep(0.5)  # Pause half a second between requests

    results.sort(key=lambda x: x["score"], reverse=True)
    for rank, row in enumerate(results, start=1):
        print(f"#{rank} {row['username']} - Score: {row['score']} (E:{row['easy']} M:{row['medium']} H:{row['hard']})")