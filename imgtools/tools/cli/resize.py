""" 画像群をまとめてリサイズする
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("img_dir", type=str, help="img dir")
    parser.add_argument("--out_dir", type=str, default="None", help="default is <img_dir>_resized")
    parser.add_argument("--resolution", type=str, default="640x480",
                        help="Resize resolution. Format is WidthxHeight. \
                        If you keep aspect ratio, use WidthxAny or AnyorHeight")
    parser.add_argument("--y", action="store_true", help="skip ask process")

    return parser
