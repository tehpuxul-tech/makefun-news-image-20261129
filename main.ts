// news-image-20261129 entrypoint (Node 22, standard library only).
//
// The entry image lives beside this file as entry.png: a 1024x1024 picture
// summing up Sunday 29 November 2026 in 35 dated stories. This program
// validates it against the gate limits, prints the story manifest, then
// copies it to the output directory (MAKEFUN_OUTPUT_DIR, or ./out locally).
// It draws nothing at runtime — the image is the entry.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? join(HERE, "out");
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

// The 35 stories in the image, in reading order (left column, then right).
// Tags group them by region or beat; CLAIM headlines are marked in the image.
const STORIES: ReadonlyArray<readonly [string, string]> = [
  ["SPAIN", "PP wins Spain snap election"],
  ["SPAIN", "Sánchez concedes after 8 years"],
  ["SPAIN", "Spain turnout hits 79.5%"],
  ["TAIWAN", "Beijing: reunification 'unstoppable'"],
  ["TAIWAN", "Taipei urges pragmatic dialogue"],
  ["EUROPE", "Swiss ease arms-export rules"],
  ["EUROPE", "Swiss back fireworks ban"],
  ["UKRAINE", "Guided bombs hit Zaporizhzhia"],
  ["UKRAINE", "Russia launches 140 drones overnight"],
  ["UKRAINE", "Russia claims 1,000+ drones downed"],
  ["UKRAINE", "Kyiv curbs strike-damage reporting"],
  ["HORMUZ", "US destroys IRGC mine drone"],
  ["HORMUZ", "IRGC claims 3 tankers hit mines"],
  ["MIDDLE EAST", "Pakistan sends troops to Saudi"],
  ["MIDDLE EAST", "3 Houthi missiles downed Sunday"],
  ["MIDDLE EAST", "Houthis claim 5 attacks in 48 hours"],
  ["MYANMAR", "Myanmar weekend toll rises to ~50"],
  ["ISRAEL", "Netanyahu–Eisenkot talks collapse"],
  ["GAZA", "Israel approves Gaza force pilot"],
  ["AFRICA", "Ebola deaths pass 6,000"],
  ["AMERICAS", "LA aftershocks top 100"],
  ["AMERICAS", "Beach Boys' Mike Love dies at 85"],
  ["SPORT", "Arsenal 2–2 Man City in VAR storm"],
  ["HORMUZ", "Iran claims US drone hit fishing boat"],
  ["MARKETS", "Brent $95.44 ahead of OPEC+"],
  ["MIDDLE EAST", "Sanaa strike wounds 13"],
  ["INDIA", "Congress races over delimitation bill"],
  ["RUSSIA", "Kremlin seizes firms to fund war"],
  ["AUSTRALIA", "Victoria: Wilson gets to work"],
  ["UK", "England: digital skills from age five"],
  ["UK", "BBC licence fee may hit streamers"],
  ["UK", "London: man charged over girl's murder"],
  ["AMERICAS", "Utah: suspect held after club shooting"],
  ["AMERICAS", "Congress faces Dec 11 shutdown clock"],
  ["AMERICAS", "Thanksgiving travel peaks"],
];

function pngDimensions(buf: Buffer): [number, number] {
  const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (!buf.subarray(0, 8).equals(pngMagic)) {
    throw new Error("entry.png is not a PNG (bad magic bytes)");
  }
  // IHDR: width at bytes 16-19, height at 20-23, big-endian.
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}

function checkPicture(): void {
  const bytes = statSync(SRC).size;
  if (bytes > MAX_BYTES) {
    throw new Error(`entry.png is ${bytes} bytes, over the ${MAX_BYTES} cap`);
  }
  const [w, h] = pngDimensions(readFileSync(SRC));
  if (w > MAX_SIDE || h > MAX_SIDE) {
    throw new Error(`entry.png is ${w}x${h}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
  }
  console.log(`entry.png OK: ${w}x${h}, ${bytes} bytes`);
}

function main(): void {
  checkPicture();
  console.log(`Sunday 29 November 2026 — ${STORIES.length} stories:`);
  for (const [tag, headline] of STORIES) {
    console.log(`  [${tag}] ${headline}`);
  }
  mkdirSync(OUT_DIR, { recursive: true });
  copyFileSync(SRC, join(OUT_DIR, "entry.png"));
  console.log(`copied entry.png -> ${join(OUT_DIR, "entry.png")}`);
}

main();
