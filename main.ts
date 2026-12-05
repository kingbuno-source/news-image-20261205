// news-image-20261205: write the front page to /output/entry.png.
//
// The image is drawn by build_frontpage.py (Python + Pillow, no network)
// and shipped beside this file as entry.png. This entrypoint checks the
// file is a complete PNG inside the competition's caps, then copies it to
// the output directory byte for byte. It reads nothing else and takes no
// input, so the run is deterministic.
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = "/output";
const OUT = join(OUT_DIR, "entry.png");
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const PNG_IEND = Buffer.from([0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82]);

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

if (!existsSync(SRC)) {
  fail(`missing ${SRC} — run build_frontpage.py first`);
}
const bytes = readFileSync(SRC);
if (bytes.length === 0 || bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, outside the 1 MiB cap`);
}
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  fail("entry.png is not a PNG file");
}
if (bytes.subarray(12, 16).toString("ascii") !== "IHDR") {
  fail("entry.png has no IHDR chunk where a PNG must");
}
if (!bytes.subarray(bytes.length - 8).equals(PNG_IEND)) {
  fail("entry.png is truncated (no IEND trailer)");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width === 0 || height === 0 || width > MAX_SIDE || height > MAX_SIDE) {
  fail(`entry.png is ${width}x${height}, outside the 1024x1024 cap`);
}

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(OUT, bytes);
const written = statSync(OUT);
if (written.size !== bytes.length) {
  fail(`output is ${written.size} bytes, expected ${bytes.length}`);
}
console.log(`wrote ${OUT} (${width}x${height}, ${written.size} bytes)`);
console.log(`headroom: ${MAX_BYTES - written.size} bytes under the 1 MiB cap`);
