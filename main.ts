// Delivery program for the v6 broadsheet, "Thursday 3 December 2026".
//
// render.py draws the page in advance and stores it beside this
// file as entry.png (JPEG data, 1024x1024, 48 stories). Grading
// needs that exact picture in the output folder, so this program
// makes one verified copy and nothing else:
//
//   source  = entry.png in this script's own directory
//   target  = $MAKEFUN_OUTPUT_DIR/entry.png, falling back to
//             /output when the variable is unset
//   checks  = 1 MiB byte cap, 1024 px edge cap read from the
//             JPEG frame header, and a sha256 comparison of
//             source and copy before exit
//
// The run is synchronous, offline and deterministic: no clock,
// no network, no randomness, so both grading runs write the
// same bytes.
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const BYTE_CAP = 1024 * 1024;
const EDGE_CAP = 1024;

const here = import.meta.dirname;
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

const picture = readFileSync(source);
mkdirSync(outDir, { recursive: true });
writeFileSync(target, picture);

for (const problem of gateProblems(picture)) {
  console.error("gate check: " + problem);
}
const copied = readFileSync(target);
if (digest(copied) !== digest(picture)) {
  throw new Error("output copy differs from entry.png");
}
console.log(
  `entry.png delivered: ${picture.length} bytes, sha256 ${digest(picture)}`
);

function digest(buf) {
  return createHash("sha256").update(buf).digest("hex");
}

function gateProblems(buf) {
  const found = [];
  if (buf.length > BYTE_CAP) {
    found.push(`${buf.length} bytes exceeds the ${BYTE_CAP} byte cap`);
  }
  const size = jpegFrameSize(buf);
  if (size === null) {
    found.push("no readable JPEG frame header");
  } else if (size.width > EDGE_CAP || size.height > EDGE_CAP) {
    found.push(`${size.width}x${size.height} exceeds the ${EDGE_CAP} px cap`);
  }
  return found;
}

// Walk JPEG marker segments until a start-of-frame segment
// (0xC0-0xCF, excluding 0xC4/0xC8/0xCC) yields the dimensions.
function jpegFrameSize(buf) {
  if (buf.length < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let at = 2;
  while (at + 4 <= buf.length) {
    if (buf[at] !== 0xff) return null;
    const marker = buf[at + 1];
    if (marker === 0xd9 || marker === 0xda) return null;
    const segLen = buf.readUInt16BE(at + 2);
    const isFrame =
      marker >= 0xc0 && marker <= 0xcf &&
      marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame && at + 9 <= buf.length) {
      return {
        height: buf.readUInt16BE(at + 5),
        width: buf.readUInt16BE(at + 7),
      };
    }
    if (segLen < 2) return null;
    at += 2 + segLen;
  }
  return null;
}
