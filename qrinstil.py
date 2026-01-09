import argparse
from argparse import ArgumentParser
from pathlib import Path
import os
import re

import qrcode
from qrcode.image.styledpil import StyledPilImage


icon_path = Path(__file__).parent / "images/icon-black.png"

def main():
    """
    Entry point for qri CLI command (and direct module execution)
    :return:
    """
    parser = create_arg_parser()
    args = parser.parse_args()
    create_qr_code(args.target_url)


def create_arg_parser() -> ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a QR code with an embedded icon")
    parser.add_argument(
        "target_url",
        type=str,
        nargs="?",
        default="https://instil.co",
        help="The URL to encode in the QR code (default: https://instil.co)"
    )
    return parser


def create_qr_code(target_url: str):
    print(f"Generating QR Code for: {target_url}")
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H)
    qr.add_data(target_url)

    img_3 = qr.make_image(image_factory=StyledPilImage, embeded_image_path=icon_path)

    qr_code_filename = output_path(target_url)
    img_3.save(qr_code_filename)
    print(f"QR code saved to: {qr_code_filename}")


def output_path(url) -> str:
    filename = f"qr_{sanitise(url)}.png"
    return os.path.join(os.getcwd(), filename)


def sanitise(url) -> str:
    """

    >>> sanitise("https://instil.co/feedback")
    'instil_co_feedback'
    >>> sanitise("http://example.com/")
    'example_com'
    >>> sanitise("https://my-site.org/page?query=123")
    'my_site_org_page_query_123'
    >>> sanitise("https://site.com//multiple///slashes")
    'site_com_multiple_slashes'
    >>> sanitise("https://test.com/path#anchor")
    'test_com_path_anchor'

    """
    # Remove protocol (http://, https://)
    sanitized = re.sub(r'^https?://', '', url)
    # Remove trailing slashes
    sanitized = sanitized.rstrip('/')
    # Replace non-alphanumeric characters with underscores
    sanitized = re.sub(r'[^a-zA-Z0-9]', '_', sanitized)
    # Remove consecutive underscores
    sanitized = re.sub(r'_+', '_', sanitized)
    # Remove leading/trailing underscores
    sanitized = sanitized.strip('_')
    return sanitized


if __name__ == "__main__":
    main()

