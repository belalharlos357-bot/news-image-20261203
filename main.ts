// Entry runner for "Thursday 3 December 2026" (v3 broadsheet).
//
// The artwork is produced ahead of time by render.py and committed
// next to this file as entry.png. At grading time this program only
// has to place an identical copy into the output folder, so the run
// is deterministic: same bytes in, same bytes out, no clock, no
// network, nothing random. Before finishing it sanity-checks the
// picture against the competition gate (at most 1 MiB, at most
// 1024x1024) and complains on stderr if anything looks off.
import { readFile, writeFile, mkdir, chmod } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;
const MAX_EDGE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const sourceFile = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outFile = join(outDir, "entry.png");

const picture = await readFile(sourceFile);
await mkdir(outDir, { recursive: true });
await writeFile(outFile, picture);
await chmod(outFile, 0o644);

const complaints = inspect(picture);
for (const note of complaints) {
  console.error(`gate check: ${note}`);
}
console.log(`entry.png delivered: ${picture.byteLength} bytes -> ${outFile}`);

function inspect(buf) {
  const found = [];
  if (buf.byteLength > MAX_BYTES) {
    found.push(`${buf.byteLength} bytes exceeds the ${MAX_BYTES} byte cap`);
  }
  const size = readJpegSize(buf);
  if (size === null) {
    found.push("header is not a readable JPEG");
  } else if (size.width > MAX_EDGE || size.height > MAX_EDGE) {
    found.push(`${size.width}x${size.height} exceeds the ${MAX_EDGE} edge cap`);
  }
  return found;
}

// Walk JPEG marker segments until a start-of-frame segment yields
// the pixel dimensions; returns null for anything that is not a
// well-formed JPEG stream.
function readJpegSize(buf) {
  if (buf.byteLength < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let offset = 2;
  while (offset + 4 <= buf.byteLength) {
    if (buf[offset] !== 0xff) return null;
    const marker = buf[offset + 1];
    if (marker === 0xd9 || marker === 0xda) return null;
    const segmentLength = buf.readUInt16BE(offset + 2);
    const isFrame =
      marker >= 0xc0 && marker <= 0xcf &&
      marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame && offset + 9 <= buf.byteLength) {
      return {
        height: buf.readUInt16BE(offset + 5),
        width: buf.readUInt16BE(offset + 7),
      };
    }
    if (segmentLength < 2) return null;
    offset += 2 + segmentLength;
  }
  return null;
}
