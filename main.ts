// Grading runner for the v5 broadsheet, "Thursday 3 December 2026".
//
// render.py draws the page ahead of time and leaves it next to this
// file as entry.png (JPEG data, 1024x1024, 55 stories). The grader
// only needs that exact picture inside the output folder, so this
// program performs a single verified copy:
//
//   source   = entry.png beside this script
//   target   = $MAKEFUN_OUTPUT_DIR/entry.png, or beside this script
//              when the variable is not set (local smoke test)
//   checks   = byte count against the 1 MiB gate, JPEG frame size
//              against the 1024 px edge gate, and a final length +
//              checksum comparison between source and copy
//
// Everything is synchronous and offline: no clock, no network, no
// randomness, so repeated runs produce identical bytes.
import { readFileSync, writeFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const BYTE_CAP = 1024 * 1024;
const EDGE_CAP = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || here;
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);
mkdirSync(outDir, { recursive: true });
writeFileSync(target, bytes);

const problems = gateCheck(bytes);
for (const p of problems) console.error("gate: " + p);

const copied = readFileSync(target);
if (copied.length !== bytes.length || checksum(copied) !== checksum(bytes)) {
  throw new Error("output copy differs from entry.png");
}
console.log(
  `entry.png copied: ${bytes.length} bytes, checksum ${checksum(bytes)}, ` +
    `${statSync(target).size} bytes on disk at ${target}`
);

// Cheap FNV-1a checksum, enough to prove the copy is faithful.
function checksum(buf) {
  let h = 0x811c9dc5;
  for (let i = 0; i < buf.length; i++) {
    h ^= buf[i];
    h = Math.imul(h, 0x01000193);
  }
  return (h >>> 0).toString(16).padStart(8, "0");
}

function gateCheck(buf) {
  const found = [];
  if (buf.length > BYTE_CAP) {
    found.push(`${buf.length} bytes is over the ${BYTE_CAP} byte cap`);
  }
  const size = jpegSize(buf);
  if (!size) {
    found.push("JPEG frame header not found");
  } else if (size.w > EDGE_CAP || size.h > EDGE_CAP) {
    found.push(`${size.w}x${size.h} is over the ${EDGE_CAP} px edge cap`);
  }
  return found;
}

// Walk JPEG marker segments looking for a start-of-frame marker
// (0xC0-0xCF except the non-frame 0xC4/0xC8/0xCC) and read the
// height/width pair stored inside it.
function jpegSize(buf) {
  if (buf.length < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let i = 2;
  while (i + 4 <= buf.length) {
    if (buf[i] !== 0xff) return null;
    const marker = buf[i + 1];
    if (marker === 0xd9 || marker === 0xda) return null;
    const len = buf.readUInt16BE(i + 2);
    const frame =
      marker >= 0xc0 && marker <= 0xcf &&
      marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (frame) {
      return { h: buf.readUInt16BE(i + 5), w: buf.readUInt16BE(i + 7) };
    }
    if (len < 2) return null;
    i += 2 + len;
  }
  return null;
}
