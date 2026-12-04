# SVG Geometry Dump

Python (**>= 3**) script to dump SVG geometries from `<path d="...">` into Avalonia StreamGeometry elements.

### Available Arguments

```text
./avdump.py -h

uasge: avdump.py [-h] [-d] [-o]

extracts geometry from SVG files and dumps as AXML StreamGeometry elements.
SVG filenames are placed in x:Key's without file extension (.svg)

optional arguments:
  -h, --help      show this help message and exit
  -d , --dir      folder to search for SVG files (default: ./)
  -o , --output   output file for the dumped AXML StreamGeometry elements
                  (default: geometries.axml)
```

