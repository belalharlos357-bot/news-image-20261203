// Delivery runner for news-image-20261203 (v9 outcomes refresh).
//
// The competition image is produced ahead of time by render.py and
// checked in next to this file as entry.png. At run time we only
// have to hand that file to the judge: validate it, copy it into
// the output directory, and prove the copy is byte-identical.

import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const MAX_BYTES = 1024 * 1024; // competition cap: 1 MiB
const SIDE = 1024; // competition canvas: 1024 x 1024

function fail(message) {
  throw new Error(`entry.png rejected: ${message} (v9 outcomes refresh)`);
}

// Read width/height out of the IHDR chunk (bytes 16..24 of a PNG).
function pngSize(buf) {
  if (buf.length < 24) fail("file too short to hold a PNG header");
  for (let i = 0; i < PNG_SIGNATURE.length; i++) {
    if (buf[i] !== PNG_SIGNATURE[i]) fail("missing PNG signature");
  }
  const ihdrTag = buf.toString("ascii", 12, 16);
  if (ihdrTag !== "IHDR") fail(`first chunk is ${ihdrTag}, expected IHDR`);
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function sha256(buf) {
  return createHash("sha256").update(buf).digest("hex");
}

const here = dirname(fileURLToPath(import.meta.url));
const botDir = resolve(process.env.MAKEFUN_BOT_DIR ?? here);
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const sourcePath = join(botDir, "entry.png");
const targetPath = join(outDir, "entry.png");

if (!existsSync(sourcePath)) fail(`no entry.png under ${botDir}`);

const image = readFileSync(sourcePath);
const size = pngSize(image);
if (size.width !== SIDE || size.height !== SIDE) {
  fail(`expected ${SIDE}x${SIDE}, got ${size.width}x${size.height}`);
}
if (image.length > MAX_BYTES) {
  fail(`${image.length} bytes exceeds the 1 MiB cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(sourcePath, targetPath);

const delivered = readFileSync(targetPath);
if (sha256(delivered) !== sha256(image)) {
  fail("delivered copy does not match the checked-in image");
}
console.log(
  `entry.png delivered: ${delivered.length} bytes, ` +
    `${size.width}x${size.height} PNG, sha256 ${sha256(delivered)}`,
);
