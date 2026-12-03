def open_url(url):
    host = url.split("://", maxsplit=1)[-1].split("/", maxsplit=1)[0]
    example_dns_records = {"club.example": "203.0.113.10"}

    print(f"1. Browser opens {url}")
    print(f"2. DNS looks up {host}")

    server_address = example_dns_records.get(host)
    if server_address is None:
        print("No example DNS record was found.")
        return

    print(f"   Example address: {server_address}")
    print("3. Browser (the client) sends a request to the server.")
    print("4. The server sends a response.")
    print("5. The browser displays the result.")


if __name__ == "__main__":
    open_url("https://club.example/meetings")
