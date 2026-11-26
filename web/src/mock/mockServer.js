// 无后端时的假数据（npm run dev:mock 或地址带 ?mock）。SSE 以文本字节流形式产生，走与真实接口相同的解析器。
import articles from './articles.json'

const STATUS_DEMO = { 'jieshi1:32': true }

const SUPERSEDES = [
  ['ldhtf:39', 'ldf:25'],
]

function ev(list) {
  return list.map(([id, role, hybrid_rank, extra = {}], i) => ({
    n: i + 1,
    id,
    cite: articles[id]?.cite || id,
    hybrid_rank,
    role,
    layer: extra.layer ?? null,
    relation: extra.relation ?? null,
    seed_id: extra.seed_id ?? null,
    superseded_by: extra.superseded_by ?? null,
  }))
}

// 按码点位置计算句中引用，与后端约定一致：括号整体的 start/end，一个括号多个序号各一项
function sentence(text, evidence) {
  const chars = text
  const citations = []
  for (let i = 0; i < chars.length; i++) {
    if (chars[i] !== '[') continue
    const j = chars.indexOf(']', i)
    if (j < 0) break
    const inner = chars.slice(i + 1, j)
    let nums = []
    const range = inner.match(/^(\d+)-(\d+)$/)
    if (range) for (let k = +range[1]; k <= +range[2]; k++) nums.push(k)
    else nums = (inner.match(/\d+/g) || []).map(Number)
    for (const n of nums) {
      const e = evidence[n - 1]
      if (e) citations.push({ n, id: e.id, start: i, end: j + 1 })
    }
    i = j
  }
  return { text, citations }
}

function articleNodes(evidence) {
  return evidence.map((e) => ({
    id: e.id,
    name: e.cite,
    kind: 'article',
    n: e.n,
    role: e.role,
    hybrid_rank: e.hybrid_rank,
  }))
}

const CONTROL = (candidates, filtered, expanded) => ({
  seeds: 5,
  degree_cap: 20,
  budget: 1,
  candidates,
  filtered_by_degree: filtered,
  expanded_in: expanded,
})

// ---------- 场景 1：违法解除赔偿（含一次 reset） ----------
const evA = ev([
  ['ldhtf:87', 'seed', 1],
  ['ldhtf:48', 'seed', 2],
  ['ldhtf:47', 'seed', 3],
  ['ldhtf:46', 'seed', 4],
  ['ldhtf:39', 'seed', 5],
  ['ldhtf_ssl:25', 'hybrid', 6],
  ['ldhtf:40', 'hybrid', 7],
  ['jieshi1:47', 'expanded', 16, { layer: 2, relation: 'SANCTIONS', seed_id: 'ldhtf:87' }],
  ['ldhtf_ssl:27', 'expanded', 21, { layer: 3, relation: 'ABOUT', seed_id: 'ldhtf:47' }],
  ['ldf:25', 'demoted', 8, { superseded_by: 'ldhtf:39' }],
])
const scenarioA = {
  retrieval: {
    intents: ['consequence', 'calculation'],
    out_of_scope: false,
    evidence: evA,
    control: CONTROL(14, 3, 2),
    seconds: 0.31,
  },
  graph: {
    nodes: [...articleNodes(evA), { id: 'Concept:经济补偿', name: '经济补偿', kind: 'Concept' }],
    edges: [
      { source: 'ldhtf:87', target: 'jieshi1:47', relation: 'SANCTIONS', label: '罚则', style: 'path' },
      { source: 'ldhtf:47', target: 'Concept:经济补偿', relation: 'ABOUT', label: '涉及概念', style: 'path' },
      { source: 'ldhtf_ssl:27', target: 'Concept:经济补偿', relation: 'ABOUT', label: '涉及概念', style: 'path' },
      { source: 'ldhtf:87', target: 'ldhtf:47', relation: 'CITES', label: '引用', style: 'direct' },
      { source: 'ldhtf:48', target: 'ldhtf:87', relation: 'CITES', label: '引用', style: 'direct' },
      { source: 'ldhtf_ssl:25', target: 'ldhtf:87', relation: 'ELABORATES', label: '细化', style: 'direct' },
      { source: 'ldhtf_ssl:27', target: 'ldhtf:47', relation: 'ELABORATES', label: '细化', style: 'direct' },
      { source: 'ldhtf:39', target: 'ldf:25', relation: 'SUPERSEDES', label: '取代', style: 'supersedes' },
    ],
  },
  first: [
    '用人单位违法解除劳动合同的，劳动者可以要求继续履行[2]。',
    '赔偿金按经济补偿标准的三倍支付[11]。',
  ],
  sentences: [
    '用人单位违反劳动合同法规定解除劳动合同，劳动者要求继续履行的，用人单位应当继续履行；劳动者不要求继续履行或者劳动合同已经不能继续履行的，用人单位应当支付赔偿金[2]。',
    '赔偿金按照经济补偿标准的二倍支付[1、6]。',
    '经济补偿按劳动者在本单位工作的年限，每满一年支付一个月工资，六个月以上不满一年的按一年计算，不满六个月的支付半个月工资[3]。',
    '计算经济补偿的月工资按劳动者应得工资计算，包括计时工资或者计件工资以及奖金、津贴和补贴等货币性收入[9]。',
    '用人单位支付了赔偿金的，不再支付经济补偿[6]。',
    '如果用人单位以劳动者严重违纪等理由解除，需要符合法定情形并通知工会[5][8]。',
  ],
  reset: true,
  kind: 'answer',
}

// ---------- 场景 2：仲裁程序（partial，含 NEXT_STEP 双桥接） ----------
const evB = ev([
  ['ldzytjzcf:5', 'seed', 1],
  ['ldzytjzcf:27', 'seed', 2],
  ['ldzytjzcf:48', 'seed', 3],
  ['ldzytjzcf:50', 'seed', 4],
  ['ldzytjzcf:47', 'seed', 5],
  ['ldzytjzcf:28', 'hybrid', 6],
  ['ldzytjzcf:6', 'hybrid', 7],
  ['ldzytjzcf:4', 'expanded', 13, { layer: 3, relation: 'NEXT_STEP', seed_id: 'ldzytjzcf:5' }],
  ['jieshi1:32', 'hybrid', 9],
  ['ldf:79', 'demoted', 8, { superseded_by: 'ldzytjzcf:5' }],
])
const scenarioB = {
  retrieval: {
    intents: ['procedure'],
    out_of_scope: false,
    evidence: evB,
    control: CONTROL(9, 1, 1),
    seconds: 0.27,
  },
  graph: {
    nodes: [
      ...articleNodes(evB),
      { id: 'Procedure:协商', name: '协商', kind: 'Procedure' },
      { id: 'Procedure:调解', name: '调解', kind: 'Procedure' },
    ],
    edges: [
      { source: 'ldzytjzcf:5', target: 'Procedure:协商', relation: 'GOVERNS', label: '程序', style: 'path' },
      { source: 'Procedure:协商', target: 'Procedure:调解', relation: 'NEXT_STEP', label: '下一步', style: 'path' },
      { source: 'ldzytjzcf:4', target: 'Procedure:调解', relation: 'GOVERNS', label: '程序', style: 'path' },
      { source: 'ldzytjzcf:48', target: 'ldzytjzcf:47', relation: 'CITES', label: '引用', style: 'direct' },
      { source: 'ldzytjzcf:50', target: 'ldzytjzcf:47', relation: 'CITES', label: '引用', style: 'direct' },
      { source: 'ldzytjzcf:5', target: 'ldf:79', relation: 'SUPERSEDES', label: '取代', style: 'supersedes' },
    ],
  },
  sentences: [
    '发生劳动争议，当事人不愿协商、协商不成或者达成和解协议后不履行的，可以向调解组织申请调解；不愿调解、调解不成的，可以向劳动争议仲裁委员会申请仲裁[1、8]。',
    '申请仲裁的时效期间为一年，从当事人知道或者应当知道其权利被侵害之日起计算[2]。',
    '对仲裁裁决不服的，除终局裁决外，可以自收到裁决书之日起十五日内向人民法院提起诉讼[3-5]。',
    '至于仲裁委员会受理后多久必须作出裁决，现有法条依据不足。',
  ],
  kind: 'partial',
}

// ---------- 场景 3：证据不足（拒答） ----------
const evC = ev([
  ['ldf:79', 'seed', 1],
  ['ldzytjzcf:5', 'seed', 2],
  ['ldzytjzcf:4', 'seed', 3],
  ['ldhtf:46', 'seed', 4],
  ['ldzytjzcf:6', 'seed', 5],
  ['ldhtf:40', 'hybrid', 6],
  ['ldhtf:47', 'hybrid', 7],
  ['ldhtf:39', 'hybrid', 8],
  ['ldhtf:48', 'hybrid', 9],
  ['ldhtf:87', 'hybrid', 10],
])
const scenarioC = {
  retrieval: { intents: [], out_of_scope: true, evidence: evC, control: CONTROL(6, 0, 0), seconds: 0.25 },
  graph: { nodes: articleNodes(evC), edges: [
    { source: 'ldhtf:87', target: 'ldhtf:47', relation: 'CITES', label: '引用', style: 'direct' },
    { source: 'ldhtf:48', target: 'ldhtf:87', relation: 'CITES', label: '引用', style: 'direct' },
  ] },
  sentences: ['现有法条依据不足以回答这个问题。', '检索到的法条主要涉及劳动合同解除与争议处理，没有涉及该问题所述情形。'],
  kind: 'refusal',
}

// ---------- 场景 4：生成服务不可用 ----------
const scenarioD = { ...scenarioA, error: '离线模式下生成缓存未命中（模拟）', reset: false }

const EXAMPLES = [
  { qid: 'N001', question: '公司违法解除劳动合同，劳动者可以要求多少赔偿？', type: '跨条', title: '违法解除应赔多少钱', group: '跨条推理' },
  { qid: 'N002', question: '和公司发生劳动争议，申请仲裁和起诉的流程是什么？', type: '程序', title: '仲裁和起诉的流程', group: '程序问题' },
  { qid: 'N003', question: '公司年会抽奖承诺的奖品不兑现，可以申请劳动仲裁吗？', type: '证据不足', title: '年会奖品不兑现能否仲裁', group: '证据不足（应拒答）' },
  { qid: 'N004', question: '演示：生成服务不可用时会怎样？', type: '降级演示', title: '生成服务不可用时会怎样', group: '降级演示' },
  { qid: 'N018', question: '每周加班 30 小时是否超过法定上限？', type: '局限示例', title: '每周加班 30 小时是否超限', group: '局限示例', limitation: '模型推理错误：把 30 小时误判为超过 48 小时，引用核对管不了推理正确性。' },
  { qid: 'N023', question: '试用期被辞退有没有经济补偿？', type: '局限示例', title: '试用期被辞退有无经济补偿', group: '局限示例', limitation: '检索前 10 缺少关键法条，回答不完整。' },
]

function pick(question) {
  if (/年会|奖品|不足/.test(question)) return scenarioC
  if (/仲裁|起诉|流程|程序/.test(question)) return scenarioB
  if (/不可用|错误/.test(question)) return scenarioD
  return scenarioA
}

// ---------- 普通接口 ----------
let user = null
const users = new Map([['demo', 'demo123']])
let history = []
let nextId = 1

function fail(message, status) {
  const e = new Error(message)
  e.status = status
  throw e
}

function articleDetail(id) {
  const a = articles[id]
  if (!a) fail('法条不存在', 404)
  const paragraphs = a.paragraphs.map((p) => ({ ...p, status: STATUS_DEMO[id] && p.no === 1 ? 'repealed' : p.status }))
  return {
    ...a,
    paragraphs,
    supersedes: SUPERSEDES.filter(([s]) => s === id).map(([, d]) => ({ id: d, cite: articles[d]?.cite || d })),
    superseded_by: SUPERSEDES.filter(([, d]) => d === id).map(([s]) => ({ id: s, cite: articles[s]?.cite || s })),
  }
}

export async function handle(method, url, body) {
  await new Promise((r) => setTimeout(r, 120))
  const path = url.split('?')[0]
  if (method === 'GET' && path === '/api/examples') return EXAMPLES
  if (method === 'GET' && path.startsWith('/api/articles/')) return articleDetail(decodeURIComponent(path.slice(14)))
  if (method === 'POST' && path === '/api/register') {
    if (users.has(body.username)) fail('用户名已存在', 409)
    users.set(body.username, body.password)
    return { username: body.username }
  }
  if (method === 'POST' && path === '/api/login') {
    if (users.get(body.username) !== body.password) fail('用户名或密码错误', 401)
    user = body.username
    return { username: user }
  }
  if (method === 'POST' && path === '/api/logout') {
    user = null
    return { ok: true }
  }
  if (method === 'GET' && path === '/api/me') {
    if (!user) fail('未登录', 401)
    return { username: user }
  }
  if (!user && path.startsWith('/api/history')) fail('未登录', 401)
  if (method === 'GET' && path === '/api/history') {
    return history.map(({ id, question, kind, created_at }) => ({ id, question, kind, created_at }))
  }
  if (path.startsWith('/api/history/')) {
    const id = Number(path.slice(13))
    const item = history.find((h) => h.id === id)
    if (!item) fail('记录不存在', 404)
    if (method === 'GET') return item
    if (method === 'DELETE') {
      history = history.filter((h) => h.id !== id)
      return { ok: true }
    }
  }
  fail(`mock 未实现：${method} ${url}`, 404)
}

// ---------- SSE ----------
export function askStream(question, signal) {
  const s = pick(question)
  const encoder = new TextEncoder()
  const plan = []
  const t0 = Date.now()
  const at = (ms, event, data) => plan.push({ ms, event, data })
  const sentences = []
  at(300, 'retrieval', s.retrieval)
  at(320, 'graph', s.graph)
  let t = 900
  if (s.error) {
    at(t, 'error', { message: s.error })
  } else {
    if (s.reset) {
      for (const text of s.first) {
        at(t, 'sentence', sentence(text, s.retrieval.evidence))
        t += 450
      }
      at(t, 'reset', { reason: '引用核对未通过', invalid: ['[11]'] })
      t += 900
    }
    for (const text of s.sentences) {
      const sen = sentence(text, s.retrieval.evidence)
      sentences.push(sen)
      at(t, 'sentence', sen)
      t += 380 + text.length * 8
    }
    const done = {
      kind: s.kind,
      final_text: s.sentences.join(''),
      regenerated: !!s.reset,
      failed: false,
      first_sentence_seconds: 0.9,
      total_seconds: +(t / 1000).toFixed(2),
      cache_hit: true,
      history_id: null,
    }
    at(t, 'done', done)
  }
  const owner = user
  const timers = []
  return new ReadableStream({
    start(controller) {
      const abort = () => {
        timers.forEach(clearTimeout)
        controller.error(new DOMException('已中断', 'AbortError'))
      }
      if (signal?.aborted) return abort()
      signal?.addEventListener('abort', abort, { once: true })
      plan.forEach((p, i) => {
        timers.push(
          setTimeout(() => {
            if (p.event === 'done' && owner && user === owner) {
              p.data.history_id = nextId++
              history.unshift({
                id: p.data.history_id,
                question,
                kind: s.kind,
                created_at: new Date().toISOString(),
                result: { retrieval: s.retrieval, graph: s.graph, sentences, done: p.data },
              })
            }
            controller.enqueue(encoder.encode(`event: ${p.event}\ndata: ${JSON.stringify(p.data)}\n\n`))
            if (i === plan.length - 1) {
              signal?.removeEventListener('abort', abort)
              controller.close()
            }
          }, p.ms - (Date.now() - t0)),
        )
      })
    },
  })
}
