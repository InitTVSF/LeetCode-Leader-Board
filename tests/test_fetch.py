import time
import requests

leetcode_url = "https://leetcode.com/graphql"

query = """ 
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

def fetch_user_stats( username : str):
    response = requests.post(
        leetcode_url,
        json = {
            "query" : query,
            "variables" :{"username":username}
        },
        headers = HEADERS,
        timeout = 10,
        )
    response.raise_for_status()
    data  = response.json()
    user = data.get("data", {}).get("matchedUser")
    #print(data)
    #print(f"USER details : {user}")
    count = {'All':0, 'Easy' : 0 , 'Medium' : 0, "Hard": 0 }
    for event in user['submitStats']['acSubmissionNum']:
        count[event["difficulty"]] = event["count"]
    score = count["Easy"]*1  + count["Medium"]*1 + count["Hard"]*3
    return {
    "Username" : username,
    "Easy" : count["Easy"],
    "Medium" : count["Medium"],
    "Hard" : count["Hard"],
    "Total Questions" : count["All"],
    "Score" : score 

    }
    

if __name__ == "__main__":
    usernames = ["mkanyal001","qXUi13CItq"]
    results = []
    for name in usernames:
        stats = fetch_user_stats(name)
        if stats:
            results.append(stats)
        time.sleep(0.5)
    for user in results:
        print(f""" Name : {user["Username"]} Score : {user["Score"]} 
        Easy , Medium , Hard   : {user["Easy"]  , user["Medium"] , user["Hard"] }""")


        #'matchedUser': {'username': 'mkanyal001', 'submitStats': {'acSubmissionNum': [{'difficulty': 'All', 'count': 68}, {'difficulty': 'Easy', 'count': 52}, {'difficulty': 'Medium', 'count': 15}, {'difficulty': 'Hard', 'count': 1}]}}}} """