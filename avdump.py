#!/usr/bin/env python3

import xml.etree.ElementTree as ET
from argparse import ArgumentParser
from dataclasses import dataclass
from pathlib import Path

SVG_SUFFIX = ".svg"


@dataclass
class DumpedGeometry:
    key: str
    vector: str


def extract_vector(file):
    try:
        tree = ET.parse(file)
    except ET.ParseError:
        print(f"failed to parse {file.name}")
        return

    svg = tree.getroot()
    if len(svg) == 0:
        return

    path = svg[0]
    if not path.tag.endswith("path"):
        return

    d = path.get("d")
    if not d:
        return

    return d


def sanitize_key(svg):
    return svg.name[: -len(SVG_SUFFIX)]


def extract_geometries(folder):
    geometries = []
    svgs = (svg for svg in Path(folder).glob(f"*{SVG_SUFFIX}") if svg.is_file())

    for svg in svgs:
        try:
            with open(svg, mode="r") as f:
                vector = extract_vector(f)
        except OSError:
            print(f"failed to read {svg.name}")
            continue

        if not vector:
            print(f"could not find geometry in {svg.name}")
            continue

        key = sanitize_key(svg)
        geometries.append(DumpedGeometry(key, vector))

    return geometries


def dump_geometries(geometries, output):
    if not geometries:
        print(f"without geometries to dump, nothing was written to {output}")
        return

    lines = (
        f'<StreamGeometry x:Key="{geometry.key}">{geometry.vector}</StreamGeometry>\n'
        for geometry in geometries
    )

    try:
        with open(output, mode="w") as f:
            f.writelines(lines)
    except OSError:
        print(f"failed to write dumped geometries to {output}")
    else:
        ngeometries = len(geometries)
        print(f"dumped {len(geometries)} geometr{'y' if ngeometries == 1 else 'ies'}")


def main():
    parser = ArgumentParser(
        description="extracts geometry from SVG files and dumps as AXML "
        "StreamGeometry elements. SVG filenames are placed in x:Key's "
        f"without file extension ({SVG_SUFFIX})."
    )
    parser.add_argument(
        "-d",
        "--dir",
        default="./",
        help="folder to search for SVG files (default: %(default)s)",
        metavar="",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="geometries.axml",
        help="output file for the dumped AXML StreamGeometry elements (default: %(default)s)",
        metavar="",
    )
    args = parser.parse_args()

    folder = args.dir
    output = args.output

    geometries = extract_geometries(folder)
    dump_geometries(geometries, output)


if __name__ == "__main__":
    main()
