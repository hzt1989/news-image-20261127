// News-image entry for 27 November 2026 (Node 22, standard library only).
// The program writes this repository's entry.png into the output directory
// the grader provides, then checks the written file is byte-identical.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, 'entry.png');
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const targetPath = join(outputDir, 'entry.png');

// A PNG file starts with this 8-byte signature; anything else is not our image.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

const bytes = readFileSync(sourcePath);
if (bytes.length === 0) {
  throw new Error('entry.png is empty');
}
if (!bytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error('entry.png is not a PNG file');
}

mkdirSync(outputDir, { recursive: true });
writeFileSync(targetPath, bytes);

const written = readFileSync(targetPath);
const same = (a: Buffer, b: Buffer): boolean =>
  a.length === b.length && createHash('sha256').update(a).digest('hex') ===
    createHash('sha256').update(b).digest('hex');
if (!same(bytes, written)) {
  throw new Error(
    `entry.png copy mismatch: wrote ${written.length} bytes, expected ${bytes.length}`,
  );
}
console.log(`entry.png (${statSync(targetPath).size} bytes, PNG) -> ${outputDir}`);
