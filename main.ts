// A make.fun news-image entry (Node 22, standard library only): the image is
// the entry.png beside this file, drawn for Sunday 6 December 2026 by
// draw_poster.py, and this program copies it to /output/entry.png.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const here = fileURLToPath(new URL('.', import.meta.url));
const png = readFileSync(join(here, 'entry.png'));

// The gate's limits: a whole PNG or JPEG of at most 1 MiB and 1024x1024.
// Report on stderr when the picture is past them, but copy it either way.
const maxBytes = 1048576;
if (png.length > maxBytes) {
  console.error(`picture cap: entry.png is ${png.length.toLocaleString('en-US')} bytes (max ${maxBytes.toLocaleString('en-US')})`);
}
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = png.length >= 24 && pngSig.every((v, i) => png[i] === v);
if (isPng) {
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    console.error(`picture cap: entry.png is ${width}x${height} pixels (max 1024x1024)`);
  }
} else {
  console.error('picture: entry.png is not a PNG');
}

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), png);
