// news-image-20261203 v10 entrypoint.
//
// Copies the pre-rendered entry.png (Thursday 3 December 2026,
// 43 stories / 11 regions / 13 drawn scenes) into MAKEFUN_OUTPUT_DIR
// after proving the bytes are exactly the verified v10 image:
// PNG signature, IHDR 1024x1024, size <= 1 MiB, and a pinned
// sha256 that must match both the source and the written copy.
// Any mismatch fails loudly instead of shipping a wrong image.
//
// Run: MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const PINNED_SHA256 =
  "7fa5856726dd385e84a355ca1cc0a68594f225e324a432ba154e6f0c81b04460";
const MAX_BYTES = 1024 * 1024;
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function sha256(data: Buffer): string {
  return createHash("sha256").update(data).digest("hex");
}

function verify(data: Buffer, label: string): void {
  if (data.length === 0 || data.length > MAX_BYTES) {
    throw new Error(`${label}: size ${data.length} outside 1..${MAX_BYTES}`);
  }
  if (!data.subarray(0, 8).equals(PNG_SIGNATURE)) {
    throw new Error(`${label}: missing PNG signature`);
  }
  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    throw new Error(`${label}: IHDR is ${width}x${height}, expected 1024x1024`);
  }
  const digest = sha256(data);
  if (digest !== PINNED_SHA256) {
    throw new Error(`${label}: sha256 ${digest} != pinned ${PINNED_SHA256}`);
  }
}

function main(): void {
  const botDir = process.env.MAKEFUN_BOT_DIR ?? ".";
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? ".";
  const source = readFileSync(join(botDir, "entry.png"));
  verify(source, "source entry.png");

  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  writeFileSync(target, source);

  const written = readFileSync(target);
  verify(written, "written entry.png");
  if (!written.equals(source)) {
    throw new Error("written copy differs from source bytes");
  }
  console.log(`entry.png ${written.length} bytes sha256 ${sha256(written)}`);
}

main();
