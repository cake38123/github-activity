import requests

def main():
    while True:

        event_labels = {
            "PushEvent" : "Pushed commits to",
            "WatchEvent" : "Starred",
            "ForkEvent" : "Forked"
        }

        print("GitHub Activity!")

        username = input("Username: ").strip()

        username = 'sindresorhus'

        url = f'https://api.github.com/users/{username}/events'
        print(f"Requesting {url}", flush=True)

        response = requests.get(
            url,
            timeout=10,
        )
        response.raise_for_status()
        print(f"Response status: {response.status_code}")

        events = response.json()
        if events:
            
            for event in events:
                event_type = event['type']
                repo = event['repo']['name']
                action = event['payload'].get('action')

                if event_type == "IssueEvent" and action:
                    message = f"{action.capitalize()} an issue in {repo}"
                elif event_type == "PullRequestEvent" and action:
                    message = f"{action.capitalize()} a pull request in {repo}"
                else:
                    label = event_labels.get(event_type)
                    message = f"{label} {repo}" if label else f"{event_type} in {repo}"

                print(f" - {message}")

        else:
            print(f"No public events returned for {username}.")

        break

if __name__ == "__main__":
    main()