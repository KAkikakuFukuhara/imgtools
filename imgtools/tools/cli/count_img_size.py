"""ディレクトリに含まれる画像の解像度を調べるプログラム
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("img_dir", type=str, help="target dir include imgs")
    return parser
