import { createHash } from "node:crypto";
import { copyFile, readFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const botDir = resolve(process.env.MAKEFUN_BOT_DIR ?? here);
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const src = join(botDir, "entry.png");
const dst = join(outDir, "entry.png");

function isJpeg(buf) {
  return buf.length > 3 && buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff;
}

function jpegSize(buf) {
  let i = 2;
  while (i + 9 < buf.length) {
    if (buf[i] !== 0xff) break;
    const marker = buf[i + 1];
    const len = buf.readUInt16BE(i + 2);
    if (marker >= 0xc0 && marker <= 0xc3) {
      return { height: buf.readUInt16BE(i + 5), width: buf.readUInt16BE(i + 7) };
    }
    i += 2 + len;
  }
  return null;
}

const bytes = await readFile(src);
if (!isJpeg(bytes)) throw new Error("entry.png is not JPEG data");
const size = jpegSize(bytes);
if (!size || size.width !== 1024 || size.height !== 1024) {
  throw new Error(`entry.png must be 1024x1024, got ${JSON.stringify(size)}`);
}
if (bytes.length > 1024 * 1024) throw new Error("entry.png exceeds 1 MiB");

await copyFile(src, dst);
const check = await readFile(dst);
const sha = createHash("sha256").update(check).digest("hex");
console.log(`wrote ${dst} (${check.length} bytes, sha256 ${sha})`);
