"""各サブコマンドの引数定義

補完（argcomplete）時はここだけが import されるため、argparse 以外の重いモジュール
（cv2, numpy, tqdm, PIL, magic など）を import しないこと。
"""
