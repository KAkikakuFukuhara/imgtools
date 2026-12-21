# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 概要

Python + OpenCV による画像・動画処理の CLI ツール集。`python -m imgtools <subcommand>` で各処理を実行する。ドキュメント・docstring・コミットメッセージは日本語。

## セットアップと実行

```bash
python -m venv .venv && source .venv/bin/activate
python -m pip install -e .          # Python 3.8〜3.10（.python-version は 3.8.16）
python -m imgtools --help
python -m imgtools resize --help
```

- 互換用の入口として `python tools ...`（リポジトリ直下の `tools/__main__.py`）も残っている。
- `bash scripts/create_bashscripts.sh` は `$HOME/.local/bin/imgtools.sh` を生成する。中身はプロジェクトの `.venv/bin/python -m imgtools` を `PYTHONPATH` 付きで呼ぶランチャー。同時に `.venv/bin/register-python-argcomplete imgtools.sh` で bash 補完スクリプトを `~/.local/share/bash-completion/completions/imgtools.sh` に作る。補完は argcomplete による動的補完で、各 CLI 入口（`imgtools/__main__.py`、`tools/__main__.py`、`imgtools/tools/__main__.py`）が `parse_args()` 直前に `imgtools.completion.autocomplete(parser)` を呼ぶ。引数の completer（ディレクトリ/ファイル/候補なし）は `completion.py` が引数名から推測して設定するので、引数を変えても再生成は不要。
- テストスイート・リンター設定は存在しない。動作確認は実際に CLI を走らせて行う。`playgrounds/` は性能計測用の使い捨てスクリプト、`imgtools/_test/` は実験コード。

## アーキテクチャ

- **ディスパッチ**: `imgtools/__main__.py` と `tools/__main__.py` はどちらも薄いラッパーで、実体は `imgtools/tools/__main__.py` の `add_arguments()` / `main()`。ここで argparse のサブパーサーを登録し、`set_defaults(handler=<module>.main)` で各モジュールの `main` を紐づける。`main()` は `handler` を取り出して残りの引数を `**kwargs` で渡す（サブコマンド未指定ならヘルプ表示）。
- **サブコマンドモジュールの規約**（`imgtools/tools/*.py`）: 各モジュールは
  - モジュール docstring（サブコマンドの help として使われる）
  - `add_arguments(parser) -> parser`
  - `main(*args, **kwargs)`（argparse の値を kwargs で受け取る）
  - 単体実行用の `if __name__ == "__main__":` ブロック
  を持つ。サブコマンド名はモジュール名と一致しないことがある（例: `makeMP4` → `cvt_img2mp4`、`count_resolution` → `count_img_size`、`imshow` → `imshow_addweighted`、`diff` → `rgb_diff`）。
- **新しいサブコマンドを追加する手順**: `imgtools/tools/` にモジュールを作り、`imgtools/tools/__main__.py` に `add_<name>()` 関数を追加して `add_arguments()` から呼ぶ（モジュールの import は関数内で遅延 import するのが既存の流儀）。README のサブコマンド表も更新する。
- **共通ヘルパー**（`imgtools/` 直下）:
  - `path_functions.search_img_paths(dir, suffixes)` — 入力ディレクトリ直下（非再帰）の画像を大文字拡張子も含めて検索しソートして返す。見つからなければ assert で失敗。
  - `utils` — `check_is_valid_dir` などの assert ベースの検証関数と、引数一覧を表示する `show_kwargs`。
  - `info_getter` — `python-magic` を使い画像を読み込まずに解像度を取得。
- **典型的な処理フロー**（`resize.py` 等）: `show_kwargs` → 引数をパース/検証（出力先既定値は `"None"` 文字列で表し、`<img_dir>_<suffix>` を生成）→ 画像検索 → `--y` が無ければ y/n 確認 → 出力ディレクトリ作成 → `tqdm` ループで処理・保存。エラー処理は例外ではなく `assert` が中心。
- `imgtools/tools/_add_path.py` は旧来の sys.path 調整用で、現在のパッケージ形式の import（`from imgtools import ...`）では使われていない。`get_chunk.py` はサブコマンドとして登録されていない。

## リポジトリの注意点

- `.gitignore` で `*.jpg` `*.png` `*.mp4` `poetry.lock` `.python-version` を除外している。`data/` `out/` はローカル作業用。
- ビルドバックエンドは poetry-core（`pyproject.toml`）。
