"""
argcomplete による Tab 補完の設定

CLI の入口で parse_args() の直前に ``autocomplete(parser)`` を呼ぶ。
補完時はシェルから環境変数 _ARGCOMPLETE 付きでコマンドが起動され、
argparse の定義から候補を動的に返すため、引数を変更しても再生成は不要。
argcomplete が未インストールの場合は何もしない。
"""
from argparse import Action, ArgumentParser, _SubParsersAction

# dest にこれらを含む引数はファイルパスとして補完する
PATH_KEYWORDS = ("out", "file", "src", "img", "mp4", "path")


def _no_candidates(**kwargs):
    # SuppressCompleter はオプション自体を候補から隠してしまうため、空の候補を返す
    return []


def _completer_for(action: Action):
    from argcomplete.completers import DirectoriesCompleter, FilesCompleter

    if action.choices:
        return None  # argcomplete が choices を候補にする
    if action.type in (int, float):
        return _no_candidates  # 数値は候補なし
    dest = action.dest.lower()
    if "dir" in dest or "root" in dest:
        return DirectoriesCompleter()
    if not action.option_strings or any(k in dest for k in PATH_KEYWORDS):
        return FilesCompleter()
    return _no_candidates  # --resolution など自由入力の値は候補なし


def _set_completers(parser: ArgumentParser) -> None:
    for action in parser._actions:
        if isinstance(action, _SubParsersAction):
            for sub_parser in action.choices.values():
                _set_completers(sub_parser)
        elif action.nargs != 0 and not hasattr(action, "completer"):
            completer = _completer_for(action)
            if completer is not None:
                action.completer = completer


def autocomplete(parser: ArgumentParser) -> None:
    try:
        import argcomplete
    except ImportError:
        return
    _set_completers(parser)
    argcomplete.autocomplete(parser)
