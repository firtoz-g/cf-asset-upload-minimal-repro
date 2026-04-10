#!/usr/bin/env python3
"""Generate a dummy JS asset file of a given size for testing Cloudflare Workers asset uploads."""

import argparse
import os

def main():
    parser = argparse.ArgumentParser(description="Generate a dummy JS asset of a specified size.")
    parser.add_argument("size_mb", type=float, help="Size of the generated file in megabytes")
    parser.add_argument("-o", "--output", default="public/big-asset.js", help="Output file path (default: public/big-asset.js)")
    args = parser.parse_args()

    size_bytes = int(args.size_mb * 1024 * 1024)
    header = "// padding "
    content = header + "x" * (size_bytes - len(header) - 1) + "\n"

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, "w") as f:
        f.write(content)

    actual_size = os.path.getsize(args.output)
    print(f"Generated {args.output} ({actual_size / (1024*1024):.1f} MB, {actual_size} bytes)")

if __name__ == "__main__":
    main()
