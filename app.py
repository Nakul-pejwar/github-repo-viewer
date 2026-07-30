import requests

username = input("Enter your Github username: ")

url = f"https://api.github.com/users/{username}/repos"

response = requests.get(url)

if response.status_code == 200:
    repos = response.json()

    print(f"Repositories of user '{username}':")
    for repo in repos:
        print(f"- {repo['name']}")

else:
    print(f"Failed to fetch repositories for user '{username}'. Status code: {response.status_code}")