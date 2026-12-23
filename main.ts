// cat-did-not: one square picture — a calm cat, a tipped mug, total innocence, zero remorse.
// The artwork (cat.png, 1024x1024) is drawn by generate-cat.py with Pillow;
// this entrypoint hands it in as /output/entry.png.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outputDir, { recursive: true });
copyFileSync(join(here, 'cat.png'), join(outputDir, 'entry.png'));
console.log('cat-did-not: entry.png written (1024x1024)');
