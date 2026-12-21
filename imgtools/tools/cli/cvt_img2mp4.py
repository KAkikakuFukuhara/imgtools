""" 画像セットから動画を作成する
"""
from argparse import ArgumentParser


def add_arguments(parser:ArgumentParser) -> ArgumentParser:
    parser.add_argument("img_dir", type=str, help="dir has imgs")
    parser.add_argument("--fps", type=float, default=30, help="frame per seconds. default is 30")
    parser.add_argument("--out_file", type=str, default="./out.mp4", 
                        help="output file (mp4). default is './out.mp4'")
    parser.add_argument("--num_img", type=int, default=-1, help="limit num that img will be used")

    return parser
