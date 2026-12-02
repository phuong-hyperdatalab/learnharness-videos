export const meta = {
  name: 'harness-pipeline',
  description: 'Sản xuất video kênh DeepSeek Harness Engineering: chọn flow → kịch bản → lint chống lặp → hội đồng review nhiều agent → lồng tiếng → hoạt hình (Fable) → ghép → QA, đưa bản dựng lên R2 (không đăng YouTube)',
  whenToUse: 'Chạy với args là danh sách mã video theo thứ tự đăng, ví dụ ["P0-01","P0-02","P4-01"]. Mỗi video qua 8 trạm (dừng ở video hoàn chỉnh trên R2); {codes, until: "Review"} chỉ chạy tới Review; {codes, rewrite: true} viết lại kịch bản cũ theo flow mới; trạm Review là 4 reviewer song song + trọng tài; video không qua cổng review thì dừng.',
  phases: [
    { title: 'Chọn flow', detail: 'data/flows.json: flow F1–F12, kiểu mở H1–H7, kiểu kết E1–E6 theo FLOWS.md' },
    { title: 'Kịch bản', detail: 'đọc nguồn ở HEAD (sources.py), viết script.md theo flow' },
    { title: 'Lint', detail: 'tools/script_lint.py: độ dài, cụm lặp, mở/kết giống tập trước, hình' },
    { title: 'Review', detail: '4 reviewer song song (nguồn, sự thật, dsh, sư phạm) + trọng tài, tối đa 1 vòng sửa' },
    { title: 'Lồng tiếng', detail: 'cổng review_gate, ElevenLabs giọng kênh, durations.json' },
    { title: 'Hoạt hình', detail: 'Manim theo templates/bbg.py, render 1080p30 qua hàng đợi chung', model: 'fable' },
    { title: 'Ghép', detail: 'phụ đề, ghép video, thumbnail, SEO' },
    { title: 'QA', detail: 'kiểm tra khung hình, thời lượng; tải bản dựng lên R2 kèm version; cập nhật kanban' },
  ],
}

const ROOT = 'D:/Project/LearnHarnessVideos'
const SLUG = 'harness-vn'
const COMMON = `Bạn làm việc trong repo ${ROOT} (kênh YouTube "DeepSeek Harness Engineering", tiếng Việt, sơ đồ động kiểu ByteByteGo: video nền than tối, thumbnail nền bạc hà; dùng chung hệ thống với kênh Kiến trúc phần mềm hiện đại ở ../SWD-Videos).
Đọc ${ROOT}/PRODUCTION.md, ${ROOT}/STYLE_GUIDE.md và ${ROOT}/REVIEW.md trước. Template hình: ${ROOT}/templates/harness.py (bổ sung trên templates/bbg.py dùng chung với SWD).
Thông tin video (tiêu đề, phần, ref nguồn, thứ tự đăng) ở ${ROOT}/data/plan.json; danh mục nguồn ở ${ROOT}/data/sources.json.
KHÔNG dùng learnharness.org làm nguồn (bản sao cũ). Đọc nguồn ở HEAD qua: python tools/sources.py path <REF>.
Chạy lệnh từ thư mục gốc repo, mỗi lệnh Bash một lệnh riêng, không nối bằng && (quyền được cấp theo từng lệnh).
Chỉ làm đúng nhiệm vụ của trạm mình; không commit, không sửa templates/, tools/, data/sources.json hay tập khác.
Máy dùng chung RAM/Docker với SWD-Videos và fl-pilot (đọc D:/Project/RENDERING.md): KHÔNG gọi docker trực tiếp, KHÔNG render song song; mọi render Manim chỉ qua bash tools/render_all.sh (tự xếp hàng ở D:/Project/.studio-queue, có thể phải chờ). KHÔNG BAO GIỜ dừng/khởi động lại Docker hay container khác; Docker treo thì trả ok=false và ghi rõ.`

const RESULT = {
  type: 'object',
  properties: {
    ok: { type: 'boolean' },
    folder: { type: 'string', description: 'đường dẫn thư mục tập, ví dụ episodes/p0-01-vi-sao-can-harness' },
    notes: { type: 'string', description: 'tóm tắt 1-3 câu: đã làm gì, số liệu chính, vấn đề còn tồn' },
  },
  required: ['ok', 'folder', 'notes'],
}
const VERDICT = {
  type: 'object',
  properties: {
    ok: { type: 'boolean', description: 'true khi verdict là pass' },
    verdict: { type: 'string', enum: ['pass', 'fix', 'block'] },
    folder: { type: 'string' },
    notes: { type: 'string', description: 'tóm tắt kết luận và các mục phải sửa (nếu fix)' },
  },
  required: ['ok', 'verdict', 'folder', 'notes'],
}
const ROLES = [
  ['nguon', 'Độ mới nguồn'],
  ['su-that', 'Sự thật'],
  ['dsh', 'DeepSeek Harness'],
  ['su-pham', 'Sư phạm và nhất quán'],
]

// args: ["P0-03", ...] chạy đủ 6 trạm; hoặc {codes: [...], until: "Review"} chỉ chạy Kịch bản + Review (khi chưa lồng tiếng được).
const codes = Array.isArray(args) ? args : (args && Array.isArray(args.codes) ? args.codes : [])
const UNTIL = (!Array.isArray(args) && args && args.until) || ''
const REWRITE = !Array.isArray(args) && args && args.rewrite === true
if (!codes.length) throw new Error('args phải là danh sách mã video, ví dụ ["P0-01"]')

const stop = (r, code, stage) => {
  if (!r || !r.ok) throw new Error(`${code} dừng ở trạm ${stage}: ${r ? r.notes : 'agent lỗi'}`)
  return r
}

// Hội đồng: 4 reviewer song song, rồi trọng tài ghi verdict qua review_gate.
async function council(code, folder, round) {
  await Promise.all(ROLES.map(([role, name]) => agent(`${COMMON}
NHIỆM VỤ: bạn là reviewer "${name}" (vai ${role}) của video ${code}, thư mục ${folder}, vòng ${round}.
Làm đúng mục "${name}" trong REVIEW.md mục 3. Đọc ${folder}/script.md và mọi ref của ${code} trong plan.json ở HEAD.
Ghi kết quả vào ${folder}/review/${role}.json đúng định dạng REVIEW.md (ghi đè nếu đã có). Không sửa script.md.`,
    { label: `review ${role} ${code}`, phase: 'Review', schema: RESULT, effort: role === 'su-pham' ? 'low' : undefined })))
  return agent(`${COMMON}
NHIỆM VỤ: bạn là trọng tài review video ${code}, thư mục ${folder}, vòng ${round}. Làm theo REVIEW.md mục 4.
- Đọc 4 file ${folder}/review/{nguon,su-that,dsh,su-pham}.json, gộp trùng, quyết định pass | fix | block.
- Ghi: python tools/review_gate.py record ${folder} <verdict> "<tóm tắt ngắn>"
- Tracker: python tools/tracker.py step ${SLUG}:${code} "Review nội dung" <done|doing|blocked> "<tóm tắt>"
- Nếu fix: trong notes liệt kê chính xác từng mục phải sửa (đoạn sNN, câu cũ, câu mới đề xuất, bằng chứng).`,
    { label: `trọng tài ${code}`, phase: 'Review', schema: VERDICT })
}

const results = await pipeline(
  codes,
  // 0. Chọn flow (kho flow: FLOWS.md, flows/)
  async (code) => stop(await agent(`${COMMON}
NHIỆM VỤ: chọn flow kịch bản cho video ${code}.
- Đọc FLOWS.md (luật + bảng chọn), flows/*.md, data/flows.json, data/schedule.json, data/plan.json (ref và tiêu đề của ${code}).
- Nếu data/flows.json đã có mục cho ${code} hợp lệ (flow F1–F12, hook H1–H7, ending E1–E6, không trùng flow với 2 tập đăng liền trước, không trùng hook/ending với tập liền trước theo schedule.json) thì giữ nguyên.
- Nếu chưa có hoặc vi phạm luật: chọn lại theo nội dung lõi của tập, sửa đúng mục của ${code} trong data/flows.json (giữ nguyên mục khác), và cập nhật dòng tương ứng trong bảng ở FLOWS.md.
- Trả về ok=true, folder là thư mục tập nếu đã có (hoặc chuỗi rỗng), notes: "<flow> <hook> <ending>: lý do ngắn".`,
    { label: `chọn flow ${code}`, phase: 'Chọn flow', schema: RESULT, effort: 'low' }), code, 'Chọn flow'),

  // 1. Kịch bản theo flow
  async (prev, code) => stop(await agent(`${COMMON}
NHIỆM VỤ: viết kịch bản cho video ${code} theo flow đã chọn: ${prev.notes}
- Trước tiên: python tools/sources.py fetch ; rồi python tools/sources.py drift --video ${code}
- Đọc FLOWS.md, file flow của tập trong flows/ (mục của ${code} trong data/flows.json), flows/hooks.md, flows/endings.md.
- Nếu đã có episodes/${code.toLowerCase()}-*/script.md, review/verdict.json còn hợp lệ (python tools/review_gate.py check <thư mục> trả OK) VÀ python tools/script_lint.py ${code} trả exit 0${REWRITE ? ' (chế độ rewrite: bỏ qua điều kiện này, luôn viết lại)' : ''}: chỉ trả về.
- Nếu đã có script.md theo khuôn cũ: VIẾT LẠI toàn bộ theo flow, giữ thư mục và tên file. Giữ lại mọi sự thật đã qua review (số liệu, trích dẫn, tên, lệnh, kèm nguồn) và các sửa chữa ghi trong review/*.json và review/verdict.json; không thêm sự thật mới nếu chưa kiểm ở nguồn HEAD. Xoá thư mục audio/ và scenes/durations.json cũ nếu có (lời đã đổi).
- Nếu chưa có: tạo episodes/${code.toLowerCase()}-<slug-không-dấu>/script.md theo PRODUCTION.md bước 1.
- Cấu trúc theo flow: 5–12 đoạn ## sNN-<slug theo nội dung tập, không dùng tên chung như hook, do-it-now, tradeoff>, dòng '>' mô tả hình theo "hình chủ đạo" của flow; mở theo kiểu mở đã chọn (≤ 15 giây), kết theo kiểu kết đã chọn; nhắc tập đăng kế tiếp (data/schedule.json) bằng nội dung trong một câu, không dùng khuôn "Việc bạn làm được ngay… Video tiếp theo…".
- Nguồn: chỉ các ref của ${code} trong plan.json, đọc ở HEAD. Diễn đạt lại bằng lời mình, không dịch nguyên văn. Mọi con số/ngày/trích dẫn phải có trong nguồn; số nguồn ghi là minh họa thì nói là minh họa.
- Hạn mức (FLOWS.md): 750–1.000 từ đọc, mỗi đoạn 40–90 từ; mỗi cụm "không phải… mà…", "đánh đổi", "hãy xem từng bước", "quay lại", "theo bài giảng" tối đa 1; tối đa 3 cảnh terminal, 4 chip; "Bạn giao cho agent…" chỉ khi 4 tập trước không mở như vậy.
- Lời đọc là câu trơn (không markdown, không ký hiệu khó đọc; lệnh và tên file đọc thành lời, đặt dạng chữ trên hình).
- Tracker: python tools/tracker.py step ${SLUG}:${code} "Kịch bản" done "<flow>, <số từ>, <số đoạn>"`,
    { label: `kịch bản ${code}`, phase: 'Kịch bản', schema: RESULT }), code, 'Kịch bản'),

  // 1b. Lint chống lặp khuôn
  async (prev, code) => stop(await agent(`${COMMON}
NHIỆM VỤ: chạy lint chống lặp khuôn cho video ${code}, thư mục ${prev.folder}.
- python tools/script_lint.py ${code} ; đọc data/review/${code}-lint.json.
- Nếu exit 0: trả về ok=true, notes tóm tắt số từ, số đoạn, cảnh báo còn lại.
- Nếu lỗi: sửa ${prev.folder}/script.md đúng chỗ lint báo (độ dài đoạn, cụm vượt hạn mức, câu mở/kết giống tập trước, số cảnh terminal/chip) mà KHÔNG đổi sự thật và không bỏ nguồn; chạy lại, tối đa 3 lần. Vẫn lỗi thì trả ok=false kèm danh sách lỗi.`,
    { label: `lint ${code}`, phase: 'Lint', schema: RESULT, effort: 'low' }), code, 'Lint'),

  // 2. Review nhiều agent, tối đa một vòng sửa
  async (prev, code) => {
    let v = await council(code, prev.folder, 1)
    if (v && v.verdict === 'fix') {
      stop(await agent(`${COMMON}
NHIỆM VỤ: sửa kịch bản video ${code}, thư mục ${prev.folder}, theo kết luận review dưới đây. Chỉ sửa đúng các mục được nêu, giữ nguyên id các đoạn ## sNN; nếu bỏ hẳn một đoạn thì đánh lại số cho liền.
Kết luận trọng tài: ${v.notes}
Chi tiết ở ${prev.folder}/review/*.json.
Sau khi sửa: python tools/script_lint.py ${code} phải exit 0 (sửa tiếp nếu lỗi, không đổi sự thật).`,
        { label: `sửa kịch bản ${code}`, phase: 'Review', schema: RESULT }), code, 'Review (sửa)')
      v = await council(code, prev.folder, 2)
    }
    if (!v || v.verdict !== 'pass') throw new Error(`${code} dừng ở trạm Review (${v ? v.verdict : 'lỗi'}): ${v ? v.notes : ''}`)
    return { ok: true, folder: prev.folder, notes: v.notes }
  },

  ...(UNTIL === 'Review' ? [] : [
  // 3. Lồng tiếng (sau cổng review)
  async (prev, code) => stop(await agent(`${COMMON}
NHIỆM VỤ: lồng tiếng video ${code}, thư mục ${prev.folder}.
- Bắt buộc trước tiên: python tools/review_gate.py check ${prev.folder}. Nếu không phải OK thì DỪNG, trả ok=false với lý do (không gọi ElevenLabs).
- Nếu audio/ đã có đủ file sNN-*.mp3 cho mọi đoạn ## trong script.md và script.md không đổi sau lần lồng tiếng thì KHÔNG gọi lại ElevenLabs (tốn credit).
- Nếu chưa: python tools/tts.py --script ${prev.folder}/script.md
- Sau đó: python tools/episode.py durations ${prev.folder}
- Kiểm tra mỗi file mp3 dài hợp lý (không 0 giây). Báo tổng thời lượng.`,
    { label: `lồng tiếng ${code}`, phase: 'Lồng tiếng', schema: RESULT, effort: 'low' }), code, 'Lồng tiếng'),

  // 4. Hoạt hình + render (Fable)
  async (prev, code) => stop(await agent(`${COMMON}
NHIỆM VỤ: làm hoạt hình Manim cho video ${code}, thư mục ${prev.folder} (bước 4 trong PRODUCTION.md).
- Viết ${prev.folder}/scenes/<mã_gạch_dưới>.py (ví dụ p0_01.py), from harness import * (templates/harness.py, trên nền bbg.py), theo STYLE_GUIDE.md: mọi cảnh có header(tên video, tên phần) cố định; nền tối; icon nét + khối node solid/tint + group viền đứt + arrow/elbow trắng có nhãn; dựng dần khớp lời đọc. Mỗi đoạn script là một class S<NN>...(Scene) dài đúng durations.json[key]. Thêm class Thumbnail theo mục 7.
- Lệnh, đường dẫn file và đoạn code trên hình dùng khối terminal theo STYLE_GUIDE.md mục 9, chép đúng từng ký tự từ script.md.
- Font mono trong image là "Noto Sans Mono" (đã đặt trong templates/harness.py); tránh ký tự ngoài font. Import _tint thì từ bbg, không phải harness.
- Render nháp: bash tools/render_all.sh <file> -ql ; trích khung cuối mỗi cảnh trong media/videos/<tên file>/480p15 bằng ffmpeg vào thư mục tạm, ghép thành ảnh lưới và XEM ảnh. Sửa mọi chữ chồng chữ, đường nối cắt qua hộp, phần tử tràn khung.
- Khi sạch: bash tools/render_all.sh <file> -qh (ra media/videos/<tên file>/1080p30). Có thể render lại riêng vài cảnh nháp: bash tools/render_all.sh <file> -ql S03Ten S05Ten
- Trả về folder và trong notes ghi tên module Manim (tên file không đuôi).`,
    { label: `hoạt hình ${code}`, phase: 'Hoạt hình', schema: RESULT, model: 'fable' }), code, 'Hoạt hình'),

  // 5. Ghép
  async (prev, code) => stop(await agent(`${COMMON}
NHIỆM VỤ: ghép video ${code}, thư mục ${prev.folder}. Ghi chú trạm trước: ${prev.notes}
- python tools/episode.py srt ${prev.folder}
- python tools/episode.py assemble ${prev.folder} <module Manim>
- Chép media/images/<module>/Thumbnail_ManimCE_v0.22.1.png thành ${prev.folder}/thumbnail.png
- Viết ${prev.folder}/seo.md theo PRODUCTION.md bước 7, theo đúng mẫu episodes/p0-01-vi-sao-can-harness/seo.md (mốc thời gian cộng dồn durations.json, mục Tham khảo ghi link GitHub của từng ref kèm commit đã review trong review/verdict.json, thẻ, 2 gợi ý Shorts).`,
    { label: `ghép ${code}`, phase: 'Ghép', schema: RESULT, effort: 'low' }), code, 'Ghép'),

  // 6. QA + kanban
  async (prev, code) => stop(await agent(`${COMMON}
NHIỆM VỤ: kiểm tra chất lượng và cập nhật kanban cho video ${code}, thư mục ${prev.folder}.
- python tools/review_gate.py check ${prev.folder} phải vẫn OK (nguồn có thể đổi trong lúc dựng). Nếu chặn: ok=false.
- Kiểm tra: file <mã>-final.mp4 có cả hình và tiếng (ffprobe), thời lượng khớp tổng durations.json (±1 giây), độ phân giải 1920x1080; trích 6 khung rải đều và xem: không lỗi chữ tiếng Việt, không chồng chữ, lệnh trên hình đúng với script.md; phụ đề vi.srt hợp lệ; seo.md đủ mục.
- Nếu có lỗi nhỏ ở seo/phụ đề thì tự sửa. Lỗi hình ảnh thì KHÔNG sửa, ghi rõ vào notes và trả ok=false.
- Nếu đạt: python tools/tracker.py stage ${SLUG}:${code} "Thumbnail và SEO" "<tóm tắt>".
- Đưa bản dựng lên R2 có version: python tools/tracker.py upload ${SLUG}:${code} <thư mục>/<mã>-final.mp4 render "<tóm tắt QA>" new ; đọc "version" N trong kết quả, rồi tải cùng version N: subs/vi.srt (subtitle), thumbnail.png (thumbnail), script.md (script), review/verdict.json (review), seo.md (other). Kiểm tra lại bằng python tools/tracker.py versions ${SLUG}:${code}. Ghi N và các r2_key vào notes.
- Pipeline dừng ở video hoàn chỉnh trên R2: KHÔNG tải lên YouTube, không chạy tools/youtube.py, không chuyển "Đã đăng".`,
    { label: `QA ${code}`, phase: 'QA', schema: RESULT }), code, 'QA'),
  ]),
)

const done = results.filter(Boolean)
log(`${done.length}/${codes.length} video qua đủ ${UNTIL === "Review" ? "trạm Chọn flow → Review" : "8 trạm, bản dựng trên R2"}`)
return codes.map((c, i) => ({ code: c, ok: !!results[i], notes: results[i] ? results[i].notes : 'dừng giữa chừng, xem log' }))
