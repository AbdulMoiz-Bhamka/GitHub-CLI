# main.py

import argparse
import requests
from datetime import datetime, timedelta

parser = argparse.ArgumentParser(description="Github trending Repositories CLI")

parser.add_argument("--duration", default="week", help="day , week, month or year")

parser.add_argument(
    "--limit", type=int, default=10, help="Number of repository to display"
)

args = parser.parse_args()

def get_date_from_duration(duration):
    today = datetime.now()

    durations = {"day": 1, "week": 7, "month": 30, "year": 365}

    days = durations.get(duration)

    if days is None:
        return None

    target_date = today - timedelta(days=days)

    return target_date.strftime("%Y-%m-%d")

def fetch_repositories(created_after):

    url = (
        f"https://api.github.com/search/repositories"
        f"?q=created:>{created_after}"
        f"&sort=stars"
        f"&order=desc"
    )

    response = requests.get(url)

    return response



date = get_date_from_duration(args.duration)
respose = fetch_repositories(date)

# if date:
print(f"Duration: {args.duration}")
print(f"Limit: {args.limit}")
print(f"Date: {date}")

print(f"Status Code: ", respose.status_code)
# else:
    # print("Invalid duration. Use day, week, month or year.")

data = respose.json()
print(type(data))

# firstrepo = data["items"][0]["full_name"]

# print(firstrepo)

repositories = data["items"]

for index , repo in enumerate(repositories[:args.limit], start=1):
    # print(index)
    name = repo["full_name"]
    stars = repo["stargazers_count"]
    language = repo["language"]
    description = repo["description"]
    print("=" * 60)
    print(f"{index}.{name}")
    print(f"Stars  :{stars}")
    print(f"Language :{language}")
    print(f"Desciption :{description}")
    
    




