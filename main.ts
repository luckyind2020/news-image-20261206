import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const LIMIT_BYTES = 1_048_576;
const WANT_WIDTH = 1024;
const WANT_HEIGHT = 1024;

const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function here(): string {
  return dirname(fileURLToPath(import.meta.url));
}

function fail(message: string): never {
  throw new Error(`news-image-20261206: ${message}`);
}

function pngSize(data: Buffer): { width: number; height: number } {
  for (let i = 0; i < PNG_SIG.length; i++) {
    if (data[i] !== PNG_SIG[i]) {
      fail("entry.png does not start with the PNG signature");
    }
  }
  if (data.length < 33) fail("entry.png is too short to hold an IHDR chunk");
  if (data.toString("ascii", 12, 16) !== "IHDR") {
    fail("entry.png has no IHDR chunk where one is expected");
  }
  return { width: data.readUInt32BE(16), height: data.readUInt32BE(20) };
}

function checkEntry(path: string): Buffer {
  if (!existsSync(path)) fail(`missing source image: ${path}`);
  const data = readFileSync(path);
  const { width, height } = pngSize(data);
  if (width !== WANT_WIDTH || height !== WANT_HEIGHT) {
    fail(`entry.png is ${width}x${height}, expected ${WANT_WIDTH}x${WANT_HEIGHT}`);
  }
  if (data.length > LIMIT_BYTES) {
    fail(`entry.png is ${data.length} bytes, over the ${LIMIT_BYTES} byte limit`);
  }
  return data;
}

function bytesMatch(a: Buffer, b: Buffer): boolean {
  if (a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) {
    if (a[i] !== b[i]) return false;
  }
  return true;
}

function run(): void {
  const sourcePath = resolve(join(here(), "entry.png"));
  const data = checkEntry(sourcePath);
  console.log(
    `source: ${basename(sourcePath)} ${WANT_WIDTH}x${WANT_HEIGHT}, ${data.length} bytes`,
  );

  const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
  mkdirSync(outDir, { recursive: true });
  const destPath = join(outDir, "entry.png");
  writeFileSync(destPath, data);

  const roundTrip = readFileSync(destPath);
  if (!bytesMatch(roundTrip, data)) {
    fail("output differs from source after write; refusing to report success");
  }
  console.log(
    `source was ${sourcePath}; wrote ${destPath} (${roundTrip.length} bytes, byte-for-byte verified)`,
  );
}

run();
