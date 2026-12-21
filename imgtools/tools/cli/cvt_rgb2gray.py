""" RGB画像をGRAY画像に変換
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("img", type=str, help="img path")
    return parser
