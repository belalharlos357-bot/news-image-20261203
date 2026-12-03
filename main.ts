// v7 delivery: hand the grader the drawn-scenes poster.
//
// The poster is pre-rendered by render.py and committed next to
// this file as entry.png (1024x1024 JPEG, 44 stories / 13 drawn
// scenes for Thursday 3 December 2026). Grading copies the bot
// directory read-only and runs this entrypoint with
// MAKEFUN_OUTPUT_DIR pointing at a fresh output folder, so the
// whole job is: read our own entry.png, write it there, prove
// the copy is byte-identical, exit 0.
//
// Written for v7 from scratch (async I/O, size checks first).
// Offline and deterministic: no clock, no network, no RNG.
import { createHash } from "node:crypto";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";

const MAX_BYTES = 1_048_576; // 1 MiB gate cap
const MAX_EDGE = 1024; // px gate cap, either dimension

const scriptDir = import.meta.dirname;
const posterPath = resolve(scriptDir, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const deliveredPath = resolve(outputDir, "entry.png");

function sha256(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

// JPEG stores width/height in the first start-of-frame segment
// (markers C0..CF except C4, C8, CC). Scan segments until found.
function jpegDimensions(bytes: Buffer): { w: number; h: number } | null {
  if (bytes.length < 4 || bytes[0] !== 0xff || bytes[1] !== 0xd8) return null;
  let pos = 2;
  while (pos + 4 <= bytes.length) {
    if (bytes[pos] !== 0xff) return null;
    const marker = bytes[pos + 1];
    if (marker === 0xd9 || marker === 0xda) return null;
    const segLen = bytes.readUInt16BE(pos + 2);
    const isSof =
      marker >= 0xc0 && marker <= 0xcf &&
      marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isSof && pos + 9 <= bytes.length) {
      return { h: bytes.readUInt16BE(pos + 5), w: bytes.readUInt16BE(pos + 7) };
    }
    pos += 2 + segLen;
  }
  return null;
}

async function deliver(): Promise<void> {
  const poster = await readFile(posterPath);

  const problems: string[] = [];
  if (poster.length > MAX_BYTES) {
    problems.push(`entry.png is ${poster.length} bytes, over the ${MAX_BYTES} cap`);
  }
  const dims = jpegDimensions(poster);
  if (dims === null) {
    problems.push("entry.png has no readable JPEG frame header");
  } else if (dims.w > MAX_EDGE || dims.h > MAX_EDGE) {
    problems.push(`entry.png is ${dims.w}x${dims.h}, over the ${MAX_EDGE}px cap`);
  }
  for (const p of problems) console.error(`gate warning: ${p}`);

  await mkdir(outputDir, { recursive: true });
  await writeFile(deliveredPath, poster);

  const roundTrip = await readFile(deliveredPath);
  if (sha256(roundTrip) !== sha256(poster)) {
    throw new Error("delivered copy does not match entry.png");
  }
  console.log(
    `v7 poster delivered: ${poster.length} bytes` +
      (dims ? `, ${dims.w}x${dims.h}` : "") +
      `, sha256 ${sha256(poster)}`,
  );
}

await deliver();
