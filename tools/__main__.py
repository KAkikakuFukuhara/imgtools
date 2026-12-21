"""Compatibility entry point for the former ``python tools`` command."""

from argparse import ArgumentParser, RawTextHelpFormatter

from imgtools.completion import autocomplete
from imgtools.tools.__main__ import add_arguments, main


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__, formatter_class=RawTextHelpFormatter)
    parser = add_arguments(parser)
    autocomplete(parser)
    main(**vars(parser.parse_args()))
