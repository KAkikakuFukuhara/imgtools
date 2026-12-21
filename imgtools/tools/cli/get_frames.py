""" mp4 ファイルから画像データを抜き出して保存する
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("mp4", type=str, help="mp4 file")
    parser.add_argument("--dst_root", type=str, default="None", help="dst root dir. Default is mp4 file dir.")
    parser.add_argument("--debug", action="store_true", help="debug-mode")
    return parser
