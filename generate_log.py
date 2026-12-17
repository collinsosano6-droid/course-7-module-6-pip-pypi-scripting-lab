"""Root entry point that reuses the code in lib/generate_log.py."""
from lib.generate_log import fetch_data, generate_log

# Runs only when executed directly: python generate_log.py
if __name__ == "__main__":
    title = fetch_data().get("title", "No title found")
    generate_log(["User logged in", "User updated profile", f"Fetched post: {title}"])
