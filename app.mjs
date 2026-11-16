import { readFileSync } from 'node:fs'

function area(points) {
  if (!Array.isArray(points) || points.length < 3 || points.length > 1000 ||
      points.some(point => !Array.isArray(point) || point.length !== 2 ||
        point.some(value => !Number.isFinite(value) || Math.abs(value) > 1e7)))
    throw new Error('Provide 3 to 1,000 finite [x,y] vertices with magnitude at most 1e7');
  return Math.abs(points.reduce((sum, [x,y], index) => {
    const [nextX,nextY] = points[(index+1) % points.length];
    return sum + x * nextY - y * nextX;
  }, 0)) / 2;
}

function analyze(data) {
  const targetArea = area(data.target);
  const {pieces, tolerance = 1e-6} = data;
  if (!targetArea || !Array.isArray(pieces) || !pieces.length || pieces.length > 1000 ||
      !Number.isFinite(tolerance) || tolerance < 0) throw new Error('Provide a nondegenerate target and one to 1,000 pieces');
  const breakdown = pieces.map(piece => {
    if (typeof piece.name !== 'string' || !piece.name.trim()) throw new Error('Each piece needs a name');
    const pieceArea = area(piece.points);
    if (!pieceArea) throw new Error('Piece has zero area');
    return {name: piece.name, area: pieceArea, percentOfTarget: Number((100 * pieceArea / targetArea).toFixed(3))};
  });
  const combinedArea = breakdown.reduce((sum, piece) => sum + piece.area, 0);
  const difference = combinedArea - targetArea;
  return {targetArea, combinedArea, difference, matches: Math.abs(difference) <= tolerance, breakdown};
}

try {
  if (process.argv.length !== 3) throw new Error('Usage: node app.mjs input.json')
  console.log(JSON.stringify(analyze(JSON.parse(readFileSync(process.argv[2], 'utf8')))))
} catch (error) {
  console.error(error.message)
  process.exitCode = 2
}
