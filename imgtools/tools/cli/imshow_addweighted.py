""" ２つの画像群ディレクトリから同様の名称の画像を合成した画像を表示するツール
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("--debug", action="store_true", help="debug mode")
    parser.add_argument("--img_dir1", type=str, default='NONE', help="img dir1")
    parser.add_argument("--img_dir2", type=str, default="NONE", help="img_dir2")
    parser.add_argument("-e", "--embedding", action="store_true",
        help="Embedding Flag. "
        + "Embedding mean that if img dir2 background is black, use img dir1 img use backgounrd")
    return parser
