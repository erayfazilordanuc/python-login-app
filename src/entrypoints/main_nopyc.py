import sys
sys.dont_write_bytecode = True

from main import main as real_main

def main() -> int | None:
    return real_main()