import requests
from string import Template

header = {
    "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:131.0) Gecko/20100101 Firefox/131.0",
    "Content-Type": "application/json"
}
url = 'https://leetcode.com/graphql'
for i in range(1,10):
    val = 'query globalRanking {\n  globalRanking(page: $page) {\n    totalUsers\n    userPerPage\n    myRank {\n      ranking\n      currentGlobalRanking\n      currentRating\n      dataRegion\n      user {\n        nameColor\n        activeBadge {\n          displayName\n          icon\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    rankingNodes {\n      ranking\n      currentRating\n      currentGlobalRanking\n      dataRegion\n      user {\n        username\n        nameColor\n        activeBadge {\n          displayName\n          icon\n          __typename\n        }\n        profile {\n          userSlug\n          userAvatar\n          countryCode\n          countryName\n          realName\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}\n'
    s = Template(val)
    replace_page = s.substitute(page=i)
    data = {
    "operationName": "globalRanking",
    "variables": {},
    "query": f"{replace_page}"
    }
    response = requests.post(url, headers=header, json=data)
    for i in response.json()['data']['globalRanking']['rankingNodes']:
        data = [f"user_name: {i['user']['username']}", f"user_avatar: {i['user']['profile']['userAvatar']}", f"country: {i['user']['profile']['countryName']}", f"name: {i['user']['profile']['realName']}"]
        print(data)