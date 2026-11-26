// 前后端接口集中在本文件：请求封装、SSE 解析、字段适配（后端字段有出入时只改这里）。
// mock 开关：构建/开发时 VITE_MOCK=1（npm run dev:mock），或页面地址带 ?mock

export const MOCK =
  import.meta.env.VITE_MOCK === '1' ||
  (typeof location !== 'undefined' && new URLSearchParams(location.search).has('mock'))

let mockModule = null
async function backend() {
  if (!MOCK) return null
  if (!mockModule) mockModule = await import('./mock/mockServer.js')
  return mockModule
}

export class ApiError extends Error {
  constructor(message, status) {
    super(message)
    this.status = status
  }
}

async function request(method, url, body) {
  const mock = await backend()
  if (mock) return mock.handle(method, url, body)
  const res = await fetch(url, {
    method,
    credentials: 'same-origin',
    headers: body !== undefined ? { 'Content-Type': 'application/json' } : undefined,
    body: body !== undefined ? JSON.stringify(body) : undefined,
  })
  let data = null
  const text = await res.text()
  try {
    data = text ? JSON.parse(text) : null
  } catch {
    data = text
  }
  if (!res.ok) {
    const detail = data && typeof data === 'object' ? data.detail || data.message : data
    throw new ApiError(typeof detail === 'string' && detail ? detail : `请求失败（${res.status}）`, res.status)
  }
  return data
}

// ---------- 字段适配 ----------

export const ROLE_LABEL = {
  seed: '种子',
  hybrid: '混合命中',
  expanded: '图扩展拉入',
  demoted: '新法取代降位',
}

export const INTENT_LABEL = {
  consequence: '后果',
  condition: '条件',
  procedure: '程序',
  calculation: '计算',
  definition: '定义',
}

export const RELATION_LABEL = {
  CITES: '引用',
  ELABORATES: '细化',
  SANCTIONS: '罚则',
  SUPERSEDES: '取代',
  PROVIDES: '规定后果',
  APPLIES_WHEN: '适用情形',
  GOVERNS: '程序',
  ABOUT: '涉及概念',
  NEXT_STEP: '下一步',
}

export function adaptRetrieval(d = {}) {
  return {
    intents: Array.isArray(d.intents) ? d.intents : [],
    out_of_scope: !!d.out_of_scope,
    seconds: d.seconds ?? null,
    control: d.control || null,
    evidence: (d.evidence || []).map((e, i) => ({
      n: e.n ?? i + 1,
      id: e.id,
      cite: e.cite || e.id,
      hybrid_rank: e.hybrid_rank ?? null,
      role: e.role || 'hybrid',
      layer: e.layer ?? null,
      relation: e.relation ?? null,
      seed_id: e.seed_id ?? null,
      superseded_by: [].concat(e.superseded_by ?? []),
    })),
  }
}

export function adaptGraph(d = {}) {
  return {
    nodes: (d.nodes || []).map((n) => ({
      id: n.id,
      name: n.name || n.cite || n.id,
      kind: n.kind || (n.n != null ? 'article' : 'Concept'),
      n: n.n ?? null,
      role: n.role ?? null,
      hybrid_rank: n.hybrid_rank ?? null,
    })),
    edges: (d.edges || []).map((e) => ({
      source: e.source ?? e.src,
      target: e.target ?? e.dst,
      relation: e.relation || e.type || '',
      label: e.label || RELATION_LABEL[e.relation || e.type] || e.relation || '',
      style: e.style || 'direct',
    })),
  }
}

export function adaptSentence(d = {}) {
  return {
    text: d.text || '',
    // 缺失时为 null，渲染时退化为正则匹配
    citations: Array.isArray(d.citations) ? d.citations : null,
  }
}

export function adaptDone(d = {}) {
  return {
    kind: d.kind || 'answer',
    final_text: d.final_text || '',
    regenerated: !!d.regenerated,
    failed: !!d.failed,
    first_sentence_seconds: d.first_sentence_seconds ?? null,
    total_seconds: d.total_seconds ?? null,
    cache_hit: d.cache_hit ?? null,
    history_id: d.history_id ?? null,
  }
}

export function adaptArticle(d = {}) {
  return {
    id: d.id,
    cite: d.cite || d.id,
    law: d.law || '',
    chapter: d.chapter || '',
    paragraphs: (d.paragraphs || []).map((p, i) => ({
      no: p.no ?? i + 1,
      text: p.text || '',
      items: p.items || [],
      status: p.status || 'valid',
    })),
    supersedes: d.supersedes || [],
    superseded_by: d.superseded_by || [],
  }
}

// ---------- 普通接口 ----------

export const getExamples = () => request('GET', '/api/examples')
export const getArticle = async (id) => adaptArticle(await request('GET', `/api/articles/${encodeURIComponent(id)}`))
export const register = (username, password) => request('POST', '/api/register', { username, password })
export const login = (username, password) => request('POST', '/api/login', { username, password })
export const logout = () => request('POST', '/api/logout', {})
export async function me() {
  try {
    return await request('GET', '/api/me')
  } catch (e) {
    if (e.status === 401) return null
    throw e
  }
}
export const listHistory = () => request('GET', '/api/history')
export const getHistory = (id) => request('GET', `/api/history/${encodeURIComponent(id)}`)
export const deleteHistory = (id) => request('DELETE', `/api/history/${encodeURIComponent(id)}`)

// ---------- SSE ----------

function parseBlock(block) {
  let event = 'message'
  const data = []
  for (const line of block.split('\n')) {
    if (!line || line.startsWith(':')) continue
    const idx = line.indexOf(':')
    const field = idx < 0 ? line : line.slice(0, idx)
    let value = idx < 0 ? '' : line.slice(idx + 1)
    if (value.startsWith(' ')) value = value.slice(1)
    if (field === 'event') event = value
    else if (field === 'data') data.push(value)
  }
  if (!data.length) return null
  const raw = data.join('\n')
  try {
    return { event, data: JSON.parse(raw) }
  } catch {
    return { event, data: raw }
  }
}

// 解析 “event: xxx\ndata: {json}\n\n” 形式的字节流
export async function readSSE(stream, onEvent) {
  const reader = stream.getReader()
  const decoder = new TextDecoder('utf-8')
  let buffer = ''
  try {
    for (;;) {
      const { value, done } = await reader.read()
      if (done) break
      buffer += decoder.decode(value, { stream: true }).replace(/\r\n?/g, '\n')
      let idx
      while ((idx = buffer.indexOf('\n\n')) >= 0) {
        const parsed = parseBlock(buffer.slice(0, idx))
        buffer = buffer.slice(idx + 2)
        if (parsed) onEvent(parsed.event, parsed.data)
      }
    }
    buffer += decoder.decode()
    const parsed = buffer.trim() ? parseBlock(buffer.trim()) : null
    if (parsed) onEvent(parsed.event, parsed.data)
  } finally {
    reader.releaseLock()
  }
}

const ADAPTERS = {
  retrieval: adaptRetrieval,
  graph: adaptGraph,
  sentence: adaptSentence,
  done: adaptDone,
}

// 提问：onEvent(name, data) 收到的是已适配的数据；signal 用于中断
export async function ask(question, onEvent, signal) {
  const mock = await backend()
  let body
  if (mock) {
    body = mock.askStream(question, signal)
  } else {
    const res = await fetch('/api/ask', {
      method: 'POST',
      credentials: 'same-origin',
      headers: { 'Content-Type': 'application/json', Accept: 'text/event-stream' },
      body: JSON.stringify({ question }),
      signal,
    })
    if (!res.ok || !res.body) {
      let msg = `请求失败（${res.status}）`
      try {
        const d = await res.json()
        if (d && (d.detail || d.message)) msg = d.detail || d.message
      } catch {
        /* 忽略 */
      }
      throw new ApiError(typeof msg === 'string' ? msg : JSON.stringify(msg), res.status)
    }
    body = res.body
  }
  await readSSE(body, (event, data) => {
    const adapt = ADAPTERS[event]
    onEvent(event, adapt ? adapt(data || {}) : data)
  })
}

// 历史快照 {retrieval, graph, sentences, done} 适配
export function adaptSnapshot(result = {}) {
  return {
    retrieval: result.retrieval ? adaptRetrieval(result.retrieval) : null,
    graph: result.graph ? adaptGraph(result.graph) : null,
    sentences: (result.sentences || []).map(adaptSentence),
    done: result.done ? adaptDone(result.done) : null,
  }
}
