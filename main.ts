// news-image-20261207 — "The Monday World", Monday 7 December 2026.
// Entry program: ships the page rendered in code (render.py, PIL + DejaVu)
// and copies it to the grader output directory. Node 22 stdlib only,
// deterministic: no network, no clock, no randomness.
import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(outDir, { recursive: true });

const source = join(here, 'entry.png');
const target = join(outDir, 'entry.png');
copyFileSync(source, target);

const srcBytes = readFileSync(source);
const dstBytes = readFileSync(target);
if (!srcBytes.equals(dstBytes)) {
  throw new Error('entry.png copy mismatch: output bytes differ from source');
}
if (statSync(target).size > 1048576) {
  throw new Error('entry.png over the 1 MiB gate');
}
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!dstBytes.subarray(0, 8).equals(pngMagic)) {
  throw new Error('entry.png is not a valid PNG: bad magic bytes');
}
if (dstBytes.subarray(12, 16).toString('ascii') !== 'IHDR') {
  throw new Error('entry.png is not a valid PNG: first chunk is not IHDR');
}
const width = dstBytes.readUInt32BE(16);
const height = dstBytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png must be 1024x1024, got ${width}x${height}`);
}
