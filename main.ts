// Deliverable runner for the 3 December news broadsheet (v2).
//
// render.py draws the poster offline; the finished picture ships beside
// this file as entry.png (JPEG data under a .png name). Running this
// program places a byte-identical copy where the grader collects output,
// then reports on stderr if the picture would breach the gate limits
// (1 MiB, 1024x1024). Nothing here touches the network or the clock.
import { readFileSync, writeFileSync, mkdirSync, chmodSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const LIMIT_BYTES = 1048576;
const LIMIT_EDGE = 1024;

const bundleDir = dirname(fileURLToPath(import.meta.url));
const posterPath = join(bundleDir, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const targetPath = join(targetDir, "entry.png");

const poster = readFileSync(posterPath);
mkdirSync(targetDir, { recursive: true });
writeFileSync(targetPath, poster);
chmodSync(targetPath, 0o644);

const problems = gateProblems(poster);
for (const problem of problems) {
  console.error("gate warning: " + problem);
}
console.log("delivered entry.png (" + poster.length + " bytes) to " + targetPath);

function gateProblems(buf) {
  const found = [];
  if (buf.length > LIMIT_BYTES) {
    found.push("picture is " + buf.length + " bytes, over the " + LIMIT_BYTES + " cap");
  }
  const dims = jpegDimensions(buf);
  if (dims === null) {
    found.push("picture header is not a readable JPEG");
  } else if (dims.w > LIMIT_EDGE || dims.h > LIMIT_EDGE) {
    found.push("picture is " + dims.w + "x" + dims.h + ", over the " + LIMIT_EDGE + " edge cap");
  }
  return found;
}

function jpegDimensions(buf) {
  if (buf.length < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let pos = 2;
  while (pos + 4 <= buf.length) {
    if (buf[pos] !== 0xff) return null;
    const marker = buf[pos + 1];
    if (marker === 0xd9 || marker === 0xda) return null;
    const segLen = (buf[pos + 2] << 8) + buf[pos + 3];
    const isFrame = marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame && pos + 9 <= buf.length) {
      const h = (buf[pos + 5] << 8) + buf[pos + 6];
      const w = (buf[pos + 7] << 8) + buf[pos + 8];
      return { w, h };
    }
    if (segLen < 2) return null;
    pos += 2 + segLen;
  }
  return null;
}
