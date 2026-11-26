// 把句子切成文本段和引用段。优先使用后端给出的 citations 位置（start/end 按码点计，end 不含），
// 缺失时退化为正则匹配方括号并把其中数字映射到证据序号 n。

const FALLBACK = /[[【][^\]】[【]*[\]】]/g

function evidenceByN(evidence) {
  const map = new Map()
  for (const e of evidence || []) map.set(Number(e.n), e)
  return map
}

// 把括号原文拆成 [{text, item?}]，数字部分关联到对应引用项
function splitBracket(raw, items) {
  if (items.length === 1) return [{ text: raw, item: items[0] }]
  const byN = new Map(items.map((it) => [Number(it.n), it]))
  const parts = []
  const re = /\d+/g
  let last = 0
  let m
  while ((m = re.exec(raw))) {
    if (m.index > last) parts.push({ text: raw.slice(last, m.index) })
    const item = byN.get(Number(m[0]))
    parts.push(item ? { text: m[0], item } : { text: m[0] })
    last = m.index + m[0].length
  }
  if (last < raw.length) parts.push({ text: raw.slice(last) })
  if (!parts[0]?.item && parts[1]?.item) {
    const prefix = parts.shift()
    parts[0].text = prefix.text + parts[0].text
  }
  if (!parts.at(-1)?.item && parts.at(-2)?.item) {
    const suffix = parts.pop()
    parts.at(-1).text += suffix.text
  }
  return parts
}

export function sentenceSegments(text, citations, evidence) {
  // The API uses JavaScript string offsets (UTF-16), including for saved answers.
  const str = text || ''
  const segs = []
  if (Array.isArray(citations) && citations.length) {
    const groups = new Map()
    for (const c of citations) {
      if (c.start == null || c.end == null) continue
      const key = `${c.start}:${c.end}`
      if (!groups.has(key)) groups.set(key, { start: c.start, end: c.end, items: [] })
      groups.get(key).items.push({ n: c.n, id: c.id })
    }
    const ordered = [...groups.values()].sort((a, b) => a.start - b.start)
    let pos = 0
    for (const g of ordered) {
      if (g.start < pos) continue
      if (g.start > pos) segs.push({ type: 'text', text: str.slice(pos, g.start) })
      segs.push({ type: 'cite', parts: splitBracket(str.slice(g.start, g.end), g.items) })
      pos = g.end
    }
    if (pos < str.length) segs.push({ type: 'text', text: str.slice(pos) })
    if (segs.some((s) => s.type === 'cite')) return segs
    segs.length = 0
  }
  // 退化：正则
  const byN = evidenceByN(evidence)
  let last = 0
  for (const m of str.matchAll(FALLBACK)) {
    const raw = m[0]
    const nums = (raw.match(/\d+/g) || []).map(Number).filter((n) => byN.has(n))
    if (!nums.length) continue
    if (m.index > last) segs.push({ type: 'text', text: str.slice(last, m.index) })
    const items = nums.map((n) => ({ n, id: byN.get(n).id }))
    segs.push({ type: 'cite', parts: splitBracket(raw, items) })
    last = m.index + raw.length
  }
  if (last < str.length) segs.push({ type: 'text', text: str.slice(last) })
  return segs
}
