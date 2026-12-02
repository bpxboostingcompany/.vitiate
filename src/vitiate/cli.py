from __future__ import annotations

import argparse

from .factory import build_master


def main() -> None:
    parser = argparse.ArgumentParser(prog="vitiate")
    parser.add_argument("command", choices=["status"])
    args = parser.parse_args()
    if args.command == "status":
        master = build_master()
        print("VITIATE foundation ready")
        print("Agents: " + ", ".join(master.registry.names()))


if __name__ == "__main__":
    main()
