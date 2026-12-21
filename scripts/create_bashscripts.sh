#!/bin/bash

# ディレクトリの作成
TARGETDIR=$HOME/.local/bin
mkdir $TARGETDIR -p && \
    echo "ディレクトリ作成：$TARGETDIR"

# 実行ファイルの作成
FILENAME="imgtools.sh"
FILEPATH=$TARGETDIR/$FILENAME
PROJDIR=$(cd $(dirname $0);cd ../;pwd)
echo "#!/bin/bash" > $FILEPATH && \
    echo "PROJDIR=$PROJDIR" >> $FILEPATH && \
    echo "PYTHONPATH=\"\$PROJDIR\${PYTHONPATH:+:\$PYTHONPATH}\" \"\$PROJDIR/.venv/bin/python\" -m imgtools \"\$@\"" >> $FILEPATH && \
    echo "以下の実行ファイルを作成しました。" && \
    echo "$FILEPATH" && \
    echo "以下を実行して確認してください。" && \
    echo "$FILENAME --help"

# パーミッションの変更
chmod 775 $FILEPATH

# Tab 補完スクリプトの作成（argcomplete）
# 補完候補は実行時に argparse の定義から動的に作られるため、引数を変更しても再作成は不要
# bash-completion はコマンド名と同名のファイルを以下のディレクトリから自動で読み込む
COMPDIR=${BASH_COMPLETION_USER_DIR:-${XDG_DATA_HOME:-$HOME/.local/share}/bash-completion}/completions
COMPPATH=$COMPDIR/$FILENAME
mkdir $COMPDIR -p && \
    "$PROJDIR/.venv/bin/register-python-argcomplete" $FILENAME > $COMPPATH && \
    echo "以下の補完スクリプトを作成しました。新しいシェルで有効になります。" && \
    echo "$COMPPATH"
