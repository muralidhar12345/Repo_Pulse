def process_repos(data, limit):
    repos = data.get("items", [])
    
    if not repos:
        return ["No repositories found"]
    
    sorted_repos = sorted(
        repos, 
        key=lambda x: x.get("stargazers_count", 0), 
        reverse=True
    )
    
    result = []
    
    for repo in sorted_repos[:limit]:
        name = repo.get("full_name", "N/A")
        stars = repo.get("stargazers_count", 0)
        url = repo.get("html_url", "")
        description = repo.get("description", "No description")
        
        result.append(
            f"{name} ⭐ {stars}\n{description}\n{url}\n"
        )
    
    return result