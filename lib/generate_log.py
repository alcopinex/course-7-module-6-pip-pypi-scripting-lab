from datetime import datetime


# Get a post from a public website
def fetch_data():
    import requests  # imported here so the tests do not need it

    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        # No internet or the website did not answer
        return {}

    if response.status_code == 200:
        return response.json()

    return {}


# Write each item in a list to a file
def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    today = datetime.now().strftime("%Y%m%d")
    filename = "log_" + today + ".txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(entry + "\n")

    print("Log written to", filename)
    return filename


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")

    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported",
        "Post title: " + title,
    ]

    generate_log(log_data)