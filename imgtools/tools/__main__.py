"""
画像関連の編集等のプログラムのコマンドラインパーサー
"""
from argparse import ArgumentParser, _SubParsersAction, RawTextHelpFormatter

def add_arguments(parser:ArgumentParser) -> ArgumentParser:
    subparsers:_SubParsersAction = parser.add_subparsers()

    add_makeMP4(subparsers)
    add_count_resolution(subparsers)
    add_resize(subparsers)
    add_rotate(subparsers)
    add_concat(subparsers)
    add_png2jpg(subparsers)
    add_rgb2gray(subparsers)
    add_imshow(subparsers)
    add_diff(subparsers)
    add_mp4_to_gif(subparsers)
    add_get_frames(subparsers)

    return parser


def main(*args, **kwargs):
    if "handler" in kwargs:
        handler = kwargs.pop('handler')
        handler(**kwargs)
    else:
        parser = ArgumentParser(description=__doc__, formatter_class=RawTextHelpFormatter)
        parser: ArgumentParser = add_arguments(parser)
        parser.print_help()


def _add_subcommand(subparser:_SubParsersAction, name:str, cli_module, module_name:str):
    """サブコマンドを登録する

    引数定義（cli_module）だけを import し、処理モジュールは実行時に import する。
    これにより Tab 補完時に cv2 などの重いモジュールを読み込まずに済む。
    """
    parser: ArgumentParser = subparser.add_parser(
        name, help=cli_module.__doc__, formatter_class=RawTextHelpFormatter)
    parser = cli_module.add_arguments(parser)
    parser.set_defaults(handler=_lazy_main(module_name))


def _lazy_main(module_name:str):
    def handler(*args, **kwargs):
        from importlib import import_module
        module = import_module(f"{__package__}.{module_name}")
        return module.main(*args, **kwargs)
    return handler


def add_makeMP4(subparser:_SubParsersAction):
    from .cli import cvt_img2mp4 as cli
    _add_subcommand(subparser, "makeMP4", cli, "cvt_img2mp4")


def add_count_resolution(subparser:_SubParsersAction):
    from .cli import count_img_size as cli
    _add_subcommand(subparser, "count_resolution", cli, "count_img_size")


def add_resize(subparser:_SubParsersAction):
    from .cli import resize as cli
    _add_subcommand(subparser, "resize", cli, "resize")


def add_rotate(subparser:_SubParsersAction):
    from .cli import rotate as cli
    _add_subcommand(subparser, "rotate", cli, "rotate")


def add_concat(subparser:_SubParsersAction):
    from .cli import concat as cli
    _add_subcommand(subparser, "concat", cli, "concat")


def add_png2jpg(subparser:_SubParsersAction):
    from .cli import png2jpg as cli
    _add_subcommand(subparser, "png2jpg", cli, "png2jpg")


def add_rgb2gray(subparser:_SubParsersAction):
    from .cli import cvt_rgb2gray as cli
    _add_subcommand(subparser, "rgb2gray", cli, "cvt_rgb2gray")


def add_imshow(subparser:_SubParsersAction):
    from .cli import imshow_addweighted as cli
    _add_subcommand(subparser, "imshow", cli, "imshow_addweighted")


def add_diff(subparser:_SubParsersAction):
    from .cli import rgb_diff as cli
    _add_subcommand(subparser, "diff", cli, "rgb_diff")


def add_mp4_to_gif(subparser:_SubParsersAction):
    from .cli import mp4_to_gif as cli
    _add_subcommand(subparser, "mp4_to_gif", cli, "mp4_to_gif")


def add_get_frames(subparser:_SubParsersAction):
    from .cli import get_frames as cli
    _add_subcommand(subparser, "get_frames", cli, "get_frames")


if __name__ == "__main__":
    parser:ArgumentParser = ArgumentParser(
        description=__doc__, 
        formatter_class=RawTextHelpFormatter)
    parser = add_arguments(parser)
    from imgtools.completion import autocomplete
    autocomplete(parser)
    main(**vars(parser.parse_args()))
