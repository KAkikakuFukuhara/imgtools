""" rgb値の差分画像を表示する
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("-d", "--debug", action="store_true", help="debug mode")
    parser.add_argument("--imgdir", type=str, default="NONE", help="imgdir")
    return parser
