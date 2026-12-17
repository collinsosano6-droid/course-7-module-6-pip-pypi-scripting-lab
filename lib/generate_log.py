"""Write a timestamped log file and fetch sample data from a public API."""
from datetime import datetime

import requests  # third-party package: pip install requests


def generate_log(log_data):
    """Write each item in log_data to log_YYYYMMDD.txt and return the filename."""
    # Reject anything that is not a list
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    # Build the filename from today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # One entry per line; an empty list produces an empty file
    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Return one post from the API as a dict, or {} if the request fails."""
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1", timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Could not fetch data: {error}")
        return {}


# Runs only when executed directly, not when imported by tests
if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    generate_log([
        "User logged in",
        "User updated profile",
        "Report exported",
        f"Fetched post: {title}",
    ])