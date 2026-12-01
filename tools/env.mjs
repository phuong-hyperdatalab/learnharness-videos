// Đọc biến môi trường: .env của repo này trước, rồi dùng chung .env của fl-pilot / fl-studio (cùng giọng, cùng tracker).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const ENV_FILES = [path.join(ROOT, '.env'), path.join(ROOT, '..', 'fl-pilot', '.env'), path.join(ROOT, '..', 'fl-studio', '.env')];

export function loadEnv() {
  for (const f of ENV_FILES) {
    if (!fs.existsSync(f)) continue;
    for (const l of fs.readFileSync(f, 'utf8').split(/\r?\n/)) {
      const m = l.match(/^(\w+)=(.*)$/);
      if (m && !process.env[m[1]]) process.env[m[1]] = m[2];
    }
  }
}
