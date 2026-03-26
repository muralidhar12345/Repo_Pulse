import argparse
from github_api import fetch_repos
from parser import process_repos

parser = argparse.ArgumentParser()
parser.add_argument("--days", type=int, default=7)
parser.add_argument("--limit", type=int, default=5)

args = parser.parse_args()

data = fetch_repos(args.days)
repos = process_repos(data, args.limit)

for repo in repos:
    print(repo)