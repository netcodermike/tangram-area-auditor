# Tangram Area Auditor

Use the shoelace formula to compare a target polygon's area with the combined area of its pieces.

![Sample run from Tangram Area Auditor](docs/demo.webp)

## Run

Install Node.js 22 or newer. Run these commands from the repository root.

```sh
node app.mjs sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Give simple polygon vertices in boundary order. Winding direction is optional. The report checks area only. Check topology, gaps and overlaps separately if you need to prove a valid tiling.

Set `includeGeometry` to `true` to report each polygon's centroid and the minimum and maximum coordinates of its bounding box.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and exercises the additional inputs and edge cases.
