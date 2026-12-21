""" 画像群をまとめて回転する
"""
from argparse import ArgumentParser


def add_arguments(parser: ArgumentParser) -> ArgumentParser:
    parser.add_argument("img_dir", type=str, help="img dir")
    parser.add_argument("--out_dir", type=str, default="None", help="default is <img_dir>_rotated")
    parser.add_argument("--rotate", type=str, choices=["r90", "l90", "reverse"], default="l90", 
                        help="Rorate option. Option is right 90 or left 90 or reverse. Default is l90")
    parser.add_argument("--y", action="store_true", help="skip ask process")

    return parser
