import requests as req
import sys
import argparse

def validate_preview(preview: str) -> int:
    """
    Check the range of the preview argument.
    """
    try:
        value = int(preview)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Preview must be an integer, got '{preview}'")
    if not (20 <= value <= 2000):
        raise argparse.ArgumentTypeError(f"Preview must be between 20 and 2000, got '{preview}'")
    return value

def validate_timeout(timeout: str) -> float:
    """
    Check the range of the timeout argument.
    """
    try:
        value = float(timeout)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Timeout must be a float or int, got '{timeout}'")
    if not (1.0 <= value <= 300.0):
        raise argparse.ArgumentTypeError(f"Timeout must be between 1.0 and 300.0, got '{timeout}'")
    return value

def parse_arguments() -> argparse.Namespace:
    """
    Parse command line arguments.

    Returns:
        argparse.Namespace: Parsed command line arguments.
    """
    parser = argparse.ArgumentParser(description='HTTP Inspector Tool')
    parser.add_argument(
        'url',
        help='The URL to inspect')
    parser.add_argument(
        '-t',
        '--timeout',
        type=validate_timeout,
        default=10.0,
        help='Timeout for the request in seconds (1.0 to 300.0)')
    parser.add_argument(
        '-p',
        '--preview',
        type=validate_preview,
        default=500,
        help='Maximum size of response body to display in characters (20 to 2000)')

    return parser.parse_args()

def fetch_response(url: str, timeout: float) -> req.Response:
    return req.get(url, timeout=timeout)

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