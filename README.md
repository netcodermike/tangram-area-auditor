# Tangram Area Auditor

Use the shoelace formula to compare a target polygon's area with the combined area of its pieces.

![Sample run from Tangram Area Auditor](docs/demo.webp)

## Interactive explorer

[Open the browser version](https://surfingcoder.com/apps/tangram-area-auditor/) or open `index.html` directly from a local checkout. The page runs offline without a server. Shift a diagonal cut and slide a second piece to see how gaps and overlaps change total area.

Use **Download input** to save the current example as JSON for the CLI. Open **Inspect results** for the numerical breakdown. The browser controls cover a bounded example. The command-line interface below supports the full input format.

![Area balance](docs/explorer.webp)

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

After building the CLI as described above, run `node --test explorer.test.cjs` with Node.js 22 or newer to check the interactive model, edge case and exported inputs against the original program.
