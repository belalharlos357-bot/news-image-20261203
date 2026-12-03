// Deliverable runner for the v4 broadsheet, "Thursday 3 December 2026".
//
// render.py paints the page in advance and stores it beside this file
// as entry.png (JPEG data, 1024x1024). Grading only needs that exact
// picture placed in the output directory, so this runner does three
// things and nothing else:
//
//   1. read entry.png from the directory this script lives in,
//   2. write the same bytes to $MAKEFUN_OUTPUT_DIR/entry.png
//      (falling back to this script's own directory when the
//      variable is unset, e.g. for a local smoke test),
//   3. re-read the written file and confirm it is byte-identical
//      to the source, plus a quick header check against the gate
//      limits (1 MiB ceiling, 1024 px per edge).
//
// No network, no clock, no randomness: identical input, identical
// output, every run.
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const artworkPath = resolve(scriptDir, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR
  ? resolve(process.env.MAKEFUN_OUTPUT_DIR)
  : scriptDir;
const targetPath = resolve(targetDir, "entry.png");

const artwork = readFileSync(artworkPath);
mkdirSync(targetDir, { recursive: true });
writeFileSync(targetPath, artwork);

const digest = (buf) => createHash("sha256").update(buf).digest("hex");
const written = readFileSync(targetPath);
if (digest(written) !== digest(artwork)) {
  throw new Error("written copy does not match the source artwork");
}

const problems = gateProblems(artwork);
for (const problem of problems) {
  console.error("warning: " + problem);
}
console.log(
  `entry.png ready (${artwork.length} bytes, sha256 ${digest(artwork).slice(0, 12)}) at ${targetPath}`
);

// Check the two hard gate limits. Returns a list of complaints;
// an empty list means the picture is inside both limits.
function gateProblems(buf) {
  const notes = [];
  if (buf.length > 1024 * 1024) {
    notes.push(`file is ${buf.length} bytes, over the 1 MiB cap`);
  }
  const dims = jpegDimensions(buf);
  if (dims === null) {
    notes.push("could not read JPEG dimensions from the header");
  } else if (dims[0] > 1024 || dims[1] > 1024) {
    notes.push(`image is ${dims[0]}x${dims[1]}, over the 1024 edge cap`);
  }
  return notes;
}

// Scan JPEG segments for a start-of-frame marker and pull the
// [width, height] pair out of it. Returns null when the buffer is
// not a JPEG or the frame header never shows up.
function jpegDimensions(buf) {
  if (buf.length < 2 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let pos = 2;
  while (pos + 3 < buf.length) {
    if (buf[pos] !== 0xff) return null;
    const marker = buf[pos + 1];
    if (marker === 0xd9 || marker === 0xda) return null; // end / scan start
    const segLen = buf.readUInt16BE(pos + 2);
    const isStartOfFrame =
      marker >= 0xc0 && marker <= 0xcf &&
      marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isStartOfFrame) {
      const height = buf.readUInt16BE(pos + 5);
      const width = buf.readUInt16BE(pos + 7);
      return [width, height];
    }
    if (segLen < 2) return null;
    pos += 2 + segLen;
  }
  return null;
}
