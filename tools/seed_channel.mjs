#!/usr/bin/env node
// Tạo kênh harness-vn trên tracker fl-studio từ data/plan.json + data/sources.json:
// kênh + brief, mỗi ref nguồn thành một mục tab Bài báo (kèm link GitHub ở commit đã review), video với lịch đăng.
// Chạy lại an toàn: kênh/ref được cập nhật, video đã có chỉ cập nhật danh sách ref.
// Dùng: node tools/seed_channel.mjs [--dry-run]
import fs from 'node:fs';
import { loadEnv } from './env.mjs';

loadEnv();
const DRY = process.argv.includes('--dry-run');
const plan = JSON.parse(fs.readFileSync(new URL('../data/plan.json', import.meta.url), 'utf8'));
const src = JSON.parse(fs.readFileSync(new URL('../data/sources.json', import.meta.url), 'utf8'));
const BASE = process.env.STUDIO_API_URL, TOKEN = process.env.STUDIO_API_TOKEN;
if (!DRY && (!BASE || !TOKEN)) { console.error('Thiếu STUDIO_API_URL / STUDIO_API_TOKEN'); process.exit(1); }
const H = { authorization: `Bearer ${TOKEN}`, 'x-actor': 'harness-seed', 'content-type': 'application/json; charset=utf-8' };

async function call(method, p, body, okStatus = []) {
  if (DRY) { console.log('[dry]', method, p); return { status: 404, data: null }; }
  const r = await fetch(BASE.replace(/\/$/, '') + '/api' + p, { method, headers: H, body: body ? JSON.stringify(body) : undefined });
  const t = await r.text();
  if (!r.ok && !okStatus.includes(r.status)) throw new Error(`${method} ${p} -> ${r.status} ${t}`);
  return { status: r.status, data: t ? JSON.parse(t) : null };
}

const ch = plan.channel;
const existing = await call('GET', `/channels/${ch.slug}`, null, [404]);
if (existing.status === 404) {
  await call('POST', '/channels', ch);
  console.log('Tạo kênh', ch.slug);
}
await call('PATCH', `/channels/${ch.slug}`, { name: ch.name, youtube_channel_id: ch.youtube_channel_id || '', brief: ch.brief, description: ch.description, parts: ch.parts, color: ch.color });

// Mỗi ref là một "paper": link GitHub tới đúng commit đã review (pin), để người làm kịch bản và người xem đối chiếu được.
const KIND = { lhe: 'course', site: 'web', dsh: 'docs', installer: 'repo', flow: 'repo', map: 'repo' };
const partsOf = {};
for (const [code, part, , refs] of plan.videos) for (const r of refs) (partsOf[r] ||= new Set()).add(part);
for (const [id, r] of Object.entries(src.refs)) {
  const s = src.sources[r.src];
  const web = s.repo.replace(/\.git$/, '');
  await call('PUT', `/papers/${ch.slug}/${id}`, {
    title: r.title, authors: web.split('/').slice(-2).join('/'), venue: s.note || r.src,
    year: Number((s.pinned_at || '').slice(0, 4)) || undefined,
    url: `${web}/tree/${s.pin}/${r.path}`, source: KIND[r.src] || 'repo',
    note: `pin ${s.pin.slice(0, 10)} (${s.pinned_at})`, parts: [...(partsOf[id] || [])],
  });
}
console.log('Nguồn tham chiếu:', Object.keys(src.refs).length);

const have = DRY ? [] : (await call('GET', `/videos?channel=${ch.slug}`)).data.map((v) => v.code);
const sched = JSON.parse(fs.readFileSync(new URL('../data/schedule.json', import.meta.url), 'utf8')); // python tools/schedule.py
let made = 0;
for (const [i, [code, part, title, refs]] of plan.videos.entries()) {
  if (have.includes(code)) { await call('PATCH', `/videos/${ch.slug}:${code}`, { papers: refs, due: sched[code].slice(0, 10), meta: { schedule: { publish_at: sched[code] } } }); continue; } // cập nhật lịch khi plan.json đổi
  const due = sched[code].slice(0, 10);
  await call('POST', '/videos', { channel: ch.slug, code, part, n: Number(code.split('-')[1]), seq: i + 1, title, due, kind: 'long', papers: refs, meta: { schedule: { publish_at: sched[code] } } });
  made++;
}
console.log(`Video mới: ${made}/${plan.videos.length}. Video cuối công khai`, sched[plan.videos.at(-1)[0]]);
