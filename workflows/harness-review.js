export const meta = {
  name: 'harness-review',
  description: 'Hội đồng review nhiều agent cho kênh DeepSeek Harness Engineering: đo độ lệch nguồn, rồi 4 reviewer song song + trọng tài cho từng tập',
  whenToUse: 'Chạy định kỳ (hằng tuần) với args rỗng để tự tìm tập có nguồn đổi; hoặc args là danh sách mã, ví dụ ["P0-01","P4-02"], để review lại các tập đó. Không sửa kịch bản, chỉ ra verdict và danh sách việc phải sửa.',
  phases: [
    { title: 'Quét nguồn', detail: 'sources.py watch: fetch, drift, site, ghi chú tracker' },
    { title: 'Review', detail: '4 reviewer song song mỗi tập (nguồn, sự thật, dsh, sư phạm)' },
    { title: 'Trọng tài', detail: 'gộp phát hiện, ghi verdict, cập nhật tracker' },
    { title: 'Báo cáo', detail: 'data/review/<ngày>.md cho Lam' },
  ],
}

const ROOT = 'D:/Project/LearnHarnessVideos'
const SLUG = 'harness-vn'
const COMMON = `Bạn làm việc trong repo ${ROOT} (kênh YouTube "DeepSeek Harness Engineering", tiếng Việt).
Đọc ${ROOT}/REVIEW.md trước; đó là quy trình bắt buộc. Kế hoạch video: data/plan.json; danh mục nguồn: data/sources.json.
KHÔNG dùng learnharness.org làm nguồn. Đọc nguồn ở HEAD qua: python tools/sources.py path <REF>.
Chạy lệnh từ thư mục gốc repo, mỗi lệnh Bash một lệnh riêng, không nối bằng &&.
Không commit, không sửa script.md, templates/, tools/ hay data/sources.json.`

const LIST = {
  type: 'object',
  properties: {
    codes: { type: 'array', items: { type: 'string' }, description: 'mã video cần review, theo thứ tự trong plan.json' },
    folders: { type: 'array', items: { type: 'string' }, description: 'thư mục tập tương ứng' },
    notes: { type: 'string' },
  },
  required: ['codes', 'folders', 'notes'],
}
const DONE = {
  type: 'object',
  properties: { ok: { type: 'boolean' }, notes: { type: 'string' } },
  required: ['ok', 'notes'],
}
const VERDICT = {
  type: 'object',
  properties: {
    ok: { type: 'boolean' },
    verdict: { type: 'string', enum: ['pass', 'fix', 'block'] },
    notes: { type: 'string', description: 'kết luận; nếu fix/block thì liệt kê từng mục phải sửa; nếu video đã đăng thì ghi việc cần đính chính' },
  },
  required: ['ok', 'verdict', 'notes'],
}
const ROLES = [
  ['nguon', 'Độ mới nguồn'],
  ['su-that', 'Sự thật'],
  ['dsh', 'DeepSeek Harness'],
  ['su-pham', 'Sư phạm và nhất quán'],
]

const asked = Array.isArray(args) ? args : []

// 1. Quét nguồn và chọn tập cần review
const scan = await agent(`${COMMON}
NHIỆM VỤ: quét nguồn và chọn tập cần review.
- python tools/sources.py watch
- python tools/review_gate.py status
- ${asked.length ? `Danh sách cần review do điều phối viên chỉ định: ${JSON.stringify(asked)}. Giữ các mã có thư mục episodes/<mã>-*/script.md.` : 'Chọn mọi mã có script.md mà cổng đang chặn vì "chưa review", "nguồn đổi sau review" hoặc "script.md đã sửa sau review". Bỏ qua tập verdict block (đang chờ Lam).'}
- Trả về codes và folders theo thứ tự plan.json; notes tóm tắt drift (số commit mới mỗi nguồn, số file site đã cũ).`,
  { label: 'quét nguồn', phase: 'Quét nguồn', schema: LIST, effort: 'low' })

if (!scan.codes.length) {
  log('Không tập nào cần review. ' + scan.notes)
  return { reviewed: [], notes: scan.notes }
}

// 2-3. Mỗi tập: 4 reviewer song song rồi trọng tài
const verdicts = await pipeline(
  scan.codes.map((c, i) => ({ code: c, folder: scan.folders[i] })),
  async ({ code, folder }) => {
    await Promise.all(ROLES.map(([role, name]) => agent(`${COMMON}
NHIỆM VỤ: bạn là reviewer "${name}" (vai ${role}) của video ${code}, thư mục ${folder}.
Làm đúng mục "${name}" trong REVIEW.md mục 3. Đọc ${folder}/script.md và mọi ref của ${code} trong plan.json ở HEAD.
Ghi kết quả vào ${folder}/review/${role}.json (ghi đè). Không sửa script.md.`,
      { label: `review ${role} ${code}`, phase: 'Review', schema: DONE, effort: role === 'su-pham' ? 'low' : undefined })))
    return { code, folder }
  },
  async ({ code, folder }) => {
    const v = await agent(`${COMMON}
NHIỆM VỤ: bạn là trọng tài review video ${code}, thư mục ${folder}. Làm theo REVIEW.md mục 4.
- Đọc ${folder}/review/{nguon,su-that,dsh,su-pham}.json, gộp trùng, quyết định pass | fix | block.
- python tools/review_gate.py record ${folder} <verdict> "<tóm tắt ngắn>"
- python tools/tracker.py step ${SLUG}:${code} "Review nội dung" <done|doing|blocked> "<tóm tắt>"
- Nếu data/uploads.json có ${code} (video đã lên YouTube) và có phát hiện mức cao: ghi rõ việc cần đính chính trong notes.`,
      { label: `trọng tài ${code}`, phase: 'Trọng tài', schema: VERDICT })
    return { code, folder, verdict: v.verdict, notes: v.notes }
  },
)

// 4. Báo cáo
const rows = verdicts.filter(Boolean)
await agent(`${COMMON}
NHIỆM VỤ: viết báo cáo review cho Lam vào data/review/<ngày hôm nay YYYY-MM-DD>.md (tiếng Việt, ngắn gọn).
- Mở đầu: tình trạng nguồn (${scan.notes}).
- Bảng: mã, verdict, tóm tắt, việc Lam cần làm. Dữ liệu: ${JSON.stringify(rows)}
- Mục riêng "Cần đính chính video đã đăng" nếu có.
- Mục "Có thể dời mốc nguồn": nguồn nào mà mọi video dùng nó đều pass, kèm lệnh python tools/sources.py pin <nguồn> (KHÔNG tự chạy).`,
  { label: 'báo cáo review', phase: 'Báo cáo', schema: DONE, effort: 'low' })

log(`${rows.filter((r) => r.verdict === 'pass').length}/${scan.codes.length} tập pass`)
return rows
