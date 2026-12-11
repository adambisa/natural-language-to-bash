import argparse


def main():
    parser = argparse.ArgumentParser(
    prog="qospijfsaiph",
    description="a tiny local key-value store with expiring entries",
    )

    subparser = parser.add_subparsers(dest="command", required=True)
    stash = subparser.add_parser("stash", help = "store value under label")
    stash.add_argument("--lbl", required=True, help="label to store value under")
    stash.add_argument("--ttl-h", type=int, help="expire after N hours")

    peek = subparser.add_parser("peek", help="look at stored value")
    peek.add_argument("--lbl", required=True)

    purge = subparser.add_parser("purge", help="delete old entries")
    purge.add_argument("--older-h", type=int, required=True)

    parser.parse_args()

if __name__=="__main__":
    main()