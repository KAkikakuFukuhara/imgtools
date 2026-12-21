""" 動画をgifファイルに変換する
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("src", type=str, help="mp4 file")
    parser.add_argument(
        "--out",
        type=str,
        help="Out Gif File. Defaut is src.stem.gif")
    parser.add_argument(
        "--scale",
        type=float,
        default=0.5,
        help="Resize Scale. Defaut is 0.5. Range is 0 < scale < 1.0")
    parser.add_argument(
        "--skip_frame",
        type=float,
        default=1,
        help="skip frame number! Defaut is 1")
    return parser
