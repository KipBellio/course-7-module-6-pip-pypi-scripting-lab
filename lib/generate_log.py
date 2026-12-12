import requests
from datetime import datetime

def fetch_data():
    """Fetches data from a public API."""
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        return response.json()
    return {}

def write_log(filename, log_data):
    """Writes a list of log entries to a text file."""
    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")
    print(f"Log written to {filename}")

if __name__ == "__main__":
    # 1. Fetch API data
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)
    
    # 2. Prepare log data
    log_data = [
        "User logged in", 
        "User updated profile", 
        "Report exported",
        f"Fetched API post: {title}"
    ]
    
    # 3. Generate filename and write log
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    write_log(filename, log_data)