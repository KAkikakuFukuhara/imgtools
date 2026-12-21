"""png画像群をjpg画像群に変換するプログラム
"""
from argparse import ArgumentParser


def add_arguments(parser :ArgumentParser) -> ArgumentParser:
    parser.add_argument("png_dir", type=str, help="png dir")
    parser.add_argument("--out_dir", type=str, default="None", help="default is <PNG_DIR>_jpg")
    parser.add_argument("-q", "--quality", type=int, default=100, help="compression ratio. default is 100")

    return parser
