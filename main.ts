// Today's News in One Image — Sunday 6 December 2026.
// Entry for the make.fun contest sponsored by nenkmaulana98.
//
// render.py draws the page (entry.png): a newspaper front page for the
// day, from the Fort Hood firing-squad execution to the Fujian tunnel
// fire, and — the point of this contest — every story on the page names
// its news source and the date 6 December 2026 in print. This file only
// ships the picture: it copies entry.png into the grader's output
// directory, then measures the shipped bytes against the gate's caps
// (1 MiB, 1024 by 1024) and complains on stderr if it is past any cap.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");
copyFileSync(SRC, DEST);

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

const shipped = readFileSync(SRC);
const shippedBytes = statSync(SRC).size;
const faults: string[] = [];
if (shippedBytes > MAX_BYTES) {
  faults.push(`entry.png is ${shippedBytes} bytes, past the ${MAX_BYTES}-byte cap`);
}

// Width and height from the PNG IHDR chunk (bytes 16..24), or from the
// first start-of-frame segment of a JPEG; null when it is neither.
function pngSize(buf: Buffer): { w: number; h: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24 || !magic.every((v, i) => buf[i] === v)) return null;
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
}

function jpegSize(buf: Buffer): { w: number; h: number } | null {
  if (buf.length < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  let at = 2;
  while (at + 9 < buf.length && buf[at] === 0xff) {
    const marker = buf[at + 1]!;
    if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker)) {
      return { w: buf.readUInt16BE(at + 7), h: buf.readUInt16BE(at + 5) };
    }
    if (marker === 0xd9 || marker === 0xda) return null;
    at += marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)
      ? 2
      : 2 + buf.readUInt16BE(at + 2);
  }
  return null;
}

const size = pngSize(shipped) ?? jpegSize(shipped);
if (size === null) {
  faults.push("entry.png is neither a readable PNG nor a readable JPEG");
} else if (size.w > MAX_SIDE || size.h > MAX_SIDE) {
  faults.push(`entry.png is ${size.w}x${size.h} pixels, past the ${MAX_SIDE}x${MAX_SIDE} cap`);
}
for (const fault of faults) console.error(`picture refusal: ${fault}`);
if (faults.length === 0 && size !== null) {
  console.log(`entry.png delivered: ${size.w}x${size.h} pixels, ${shippedBytes} bytes (within the gate's caps)`);
}
