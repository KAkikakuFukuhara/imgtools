""" 画像を合成する
"""
from argparse import ArgumentParser


def add_arguments(parser:ArgumentParser) -> ArgumentParser:
    parser.add_argument("dir1", type=str, help="dir1")
    parser.add_argument("dir2", type=str, help="dir2")
    parser.add_argument("-v", "--vertical", action="store_true", help="concat vertical flag")
    parser.add_argument("-o", "--out", type=str, default="./", help="outdir root path. Default is ./")
    parser.add_argument("-s", "--is_add_space", action="store_true", 
                        help="Flag that add space between img and img when concatenate.")

    return parser
