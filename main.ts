// news-image-20261205 — "The World in One Day", Saturday 5 December 2026.
// Node 22, standard library only. The entry image (entry.png, composed at
// build time from AI-generated hero art plus a deterministic newspaper
// layout) is copied to the grader's output directory. No network, no
// randomness, no timestamps: every run writes the same bytes.
//
// The program deliberately does no drawing, encoding or pixel work:
//   - It reads the pre-composed entry.png sitting next to this file and
//     copies it byte for byte with copyFileSync, so the graded output
//     is exactly the image composed and reviewed at build time.
//   - Before copying, it checks the PNG signature, the IHDR chunk and
//     the bounty limits (at most 1024x1024, at most 1 MiB). A violation
//     aborts with exit code 1 instead of writing anything.
//   - Its only inputs are the entry.png file and the MAKEFUN_OUTPUT_DIR
//     environment variable (default /output). Nothing depends on the
//     clock, locale or environment, so repeated runs are byte-identical.
//   - compose.py (build time only) is what produced entry.png; it is not
//     invoked here, which keeps the graded run free of fonts and Pillow.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST = join(OUT_DIR, 'entry.png');

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function gateProblems(buf: Buffer): string[] {
  if (buf.length < 24 || !PNG_SIG.every((v, i) => buf[i] === v)) {
    return ['entry.png is not a PNG'];
  }
  if (buf.toString('ascii', 12, 16) !== 'IHDR') {
    return ['entry.png has no IHDR chunk'];
  }
  const problems: string[] = [];
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`entry.png is ${width}x${height} (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
  if (buf.length > MAX_BYTES) {
    problems.push(`entry.png is ${buf.length} bytes (max ${MAX_BYTES})`);
  }
  return problems;
}

const bytes = readFileSync(SRC);
const problems = gateProblems(bytes);
if (problems.length > 0) {
  for (const p of problems) console.error(`gate: ${p}`);
  process.exit(1);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);
console.log(`wrote ${DEST} (${bytes.length} bytes, 1024x1024 PNG)`);
