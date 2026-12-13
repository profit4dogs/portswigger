import requests as req
import sys
import argparse


def parse_arguments() -> argparse.Namespace:
    """
    Parse command line arguments.

    Returns:
        argparse.Namespace: Parsed command line arguments.
    """
    parser = argparse.ArgumentParser(description='HTTP Inspector Tool')
    parser.add_argument('url', help='The URL to inspect')
    parser.add_argument('-t', '--timeout', type=float, default=10, min=2, max=300, help='Timeout for the request in seconds')
    parser.add_argument('-p', '--preview', type=int, default=500,min=20, max=2000, help='Maximum size of response body to display')

    return parser.parse_args()

def fetch_response(url: str, timeout: float):
    return req.get(url, timeout)

def display_response(response: req.Response, preview: int) -> None:
    content_type = response.headers.get('content-type','unknown')
    s = response.status_code
    size = len(response.content)
    print(f"Content-Type: {content_type}")
    print(f"Status Code: {s}")
    print(f"Response Body Size: {size}")
    if content_type.startswith('text/'):
        print(response.text[:preview])

def main() -> None:
    args = parse_arguments()

    print("HTTP Inspector Tool")
    print("===================")
    try:
        r = fetch_response(args.url, args.timeout)
        display_response(r, args.preview)
    except req.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()