<script setup>
import { ref, computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { use, init } from 'echarts/core'
import { GraphChart } from 'echarts/charts'
import { TooltipComponent, LegendComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'
import { ROLE_LABEL } from '../api.js'

use([GraphChart, TooltipComponent, LegendComponent, CanvasRenderer])

const props = defineProps({ graph: { type: Object, required: true } })
const emit = defineEmits(['open'])

const el = ref(null)
let chart = null
let observer = null

// 颜色与 style.css 中的角色色变量保持一致
const CATS = [
  { key: 'seed', name: '种子', color: '#1f4e8c' },
  { key: 'hybrid', name: '混合命中', color: '#2f7d62' },
  { key: 'expanded', name: '图扩展拉入', color: '#b86e12' },
  { key: 'demoted', name: '新法取代降位', color: '#98a2b0' },
  { key: 'bridge', name: '桥接节点', color: '#6a55a3' },
]
const INK = '#26313f'
const MUTED = '#5e6b7d'
const SEAL = '#a8322d'
const FONT = "'Microsoft YaHei', 'PingFang SC', 'Noto Sans SC', sans-serif"
const CAT_INDEX = Object.fromEntries(CATS.map((c, i) => [c.key, i]))
const KIND_LABEL = { Concept: '概念', Situation: '情形', Consequence: '后果', Procedure: '程序' }

function shortCite(name) {
  // 《劳动合同法》第四十六条 → 劳动合同法\n第四十六条
  const m = /^《(.+?)》(.*)$/.exec(name || '')
  return m ? `${m[1]}\n${m[2]}` : name
}

// 确定性分层：左列种子，中列桥接节点（NEXT_STEP 第二个桥接再右移），右列其余证据
const MARGIN = { top: 40, bottom: 40, left: 76, right: 76 }
const ROW = 70
const isArticle = (n) => n.kind === 'article'
const isSeed = (n) => n.hybrid_rank == null ? n.role === 'seed' : n.hybrid_rank <= 5

function layout(graph, width = 400) {
  const nodes = graph.nodes
  const seeds = nodes.filter((n) => isArticle(n) && isSeed(n))
  const others = nodes.filter((n) => isArticle(n) && !isSeed(n))
  const bridges = nodes.filter((n) => !isArticle(n))
  const seedIds = new Set(seeds.map((n) => n.id))
  const bridgeIds = new Set(bridges.map((n) => n.id))
  const adj = new Map()
  for (const e of graph.edges) {
    for (const [a, b] of [[e.source, e.target], [e.target, e.source]]) {
      if (!adj.has(a)) adj.set(a, new Set())
      adj.get(a).add(b)
    }
  }
  const depth = new Map()
  for (const b of bridges) {
    const nb = adj.get(b.id) || new Set()
    if ([...nb].some((x) => seedIds.has(x))) depth.set(b.id, 1)
  }
  for (const b of bridges) {
    if (depth.has(b.id)) continue
    const nb = adj.get(b.id) || new Set()
    depth.set(b.id, [...nb].some((x) => bridgeIds.has(x) && depth.get(x) === 1) ? 2 : 1)
  }
  const twoLevels = [...depth.values()].some((d) => d === 2)
  const byN = (a, b) => (a.n ?? 99) - (b.n ?? 99)
  seeds.sort(byN)
  others.sort(byN)
  const columns = [
    { x: 0, list: seeds },
    ...(twoLevels
      ? [
          { x: 0.75, list: bridges.filter((b) => depth.get(b.id) === 1) },
          { x: 1.25, list: bridges.filter((b) => depth.get(b.id) === 2) },
        ]
      : [{ x: 1, list: bridges }]),
    { x: 2, list: others },
  ]
  // 坐标直接按像素给出，使横纵缩放一致（避免节点被拉成椭圆）
  const maxCount = Math.max(1, ...columns.map((c) => c.list.length))
  const w = Math.max(100, width - MARGIN.left - MARGIN.right)
  const pos = new Map()
  for (const col of columns) {
    const offset = ((maxCount - col.list.length) / 2) * ROW
    col.list.forEach((n, i) => pos.set(n.id, { x: (col.x / 2) * w, y: offset + i * ROW }))
  }
  return { pos, maxCount, width: w }
}

const height = computed(() => {
  const { maxCount } = layout(props.graph)
  return Math.max(260, (maxCount - 1) * ROW + MARGIN.top + MARGIN.bottom)
})

function crossColumnCurve(source, target, bridges, lane, maxY) {
  const dx = target.x - source.x
  const dy = target.y - source.y
  // ECharts offsets the Bézier control point perpendicular to the straight edge.
  const direction = Math.sign(dx)
  const minBend = 0.22 + Math.min(lane, 2) * 0.08
  let best = 0
  let bestCost = Infinity
  for (const magnitude of [minBend, minBend + 0.14, minBend + 0.28, minBend + 0.42]) {
    for (const side of [1, -1]) {
      const curve = magnitude * direction * side
      let cost = magnitude
      for (let step = 1; step < 20; step++) {
        const t = step / 20
        const offset = 2 * t * (1 - t) * curve
        const x = source.x + dx * t + dy * offset
        const y = source.y + dy * t - dx * offset
        if (y < -18 || y > maxY + 24) cost += 3
        for (const bridge of bridges) {
          if (Math.abs(x - bridge.x) < 30 && y > bridge.y - 14 && y < bridge.y + 25) cost += 10
        }
      }
      if (cost < bestCost) {
        best = curve
        bestCost = cost
      }
    }
  }
  return best
}

function option() {
  const g = props.graph
  const { pos, maxCount, width } = layout(g, el.value?.clientWidth || 400)
  const nodeIds = new Set(g.nodes.map((n) => n.id))
  const bridgePositions = g.nodes.filter((n) => !isArticle(n)).map((n) => pos.get(n.id))
  const data = g.nodes.map((n) => {
    const p = pos.get(n.id) || { x: 0, y: 0 }
    const article = n.kind === 'article'
    const cat = article ? (CAT_INDEX[n.role] ?? CAT_INDEX.hybrid) : CAT_INDEX.bridge
    return {
      id: n.id,
      name: n.id,
      x: p.x,
      y: p.y,
      category: cat,
      symbol: article ? 'circle' : 'diamond',
      symbolSize: article ? (isSeed(n) ? 22 : 18) : 16,
      itemStyle: { borderColor: '#fff', borderWidth: 2 },
      raw: n,
      label: {
        show: true,
        position: 'bottom',
        distance: 4,
        // 左右两列的标签略向外侧偏移，给同列弧线让出位置
        offset: article ? [p.x === 0 ? -12 : p.x >= width ? 12 : 0, 0] : [0, 0],
        fontSize: 11,
        lineHeight: 13,
        fontFamily: FONT,
        color: n.role === 'demoted' ? '#8a95a5' : article ? INK : CATS[CAT_INDEX.bridge].color,
        formatter: article ? `[${n.n ?? '?'}] ${shortCite(n.name)}` : n.name,
      },
    }
  })
  const pairCount = new Map()
  const links = g.edges
    .filter((e) => nodeIds.has(e.source) && nodeIds.has(e.target))
    .map((e) => {
      const key = [e.source, e.target].sort().join('|')
      const k = pairCount.get(key) || 0
      pairCount.set(key, k + 1)
      const source = pos.get(e.source)
      const target = pos.get(e.target)
      const sameCol = source.x === target.x
      const across = Math.abs(source.x - target.x) === width
      // 同列边向列间弯出；跨过中间节点时弯得更大，避开中间节点的标签
      const span = Math.abs(target.y - source.y)
      const bend = Math.min(width - 40, (span > ROW * 1.5 ? 185 : 100) + Math.min(k, 3) * 18)
      const curveness = sameCol
        ? Math.sign(target.y - source.y) * (source.x <= width / 2 ? 1 : -1)
          * (e.style === 'supersedes' ? Math.max(120, bend) : bend)
          / Math.max(1, span)
        : across && e.style !== 'path'
          ? crossColumnCurve(source, target, bridgePositions, k, (maxCount - 1) * ROW)
          : k * 0.16
      const style =
        e.style === 'supersedes'
          ? { color: SEAL, width: 2.6, type: 'solid' }
          : e.style === 'path'
            ? { color: '#4a5668', width: 1.6, type: 'solid' }
            : { color: '#a3adbb', width: 1.2, type: 'dashed' }
      return {
        source: e.source,
        target: e.target,
        raw: e,
        lineStyle: { ...style, curveness, opacity: 0.9 },
        label: {
          show: e.style !== 'direct',
          formatter: e.label || e.relation,
          fontSize: 11,
          fontFamily: FONT,
          color: e.style === 'supersedes' ? SEAL : MUTED,
          backgroundColor: 'rgba(255,255,255,0.9)',
          padding: [1, 3],
          borderRadius: 2,
        },
      }
    })
  return {
    animation: false,
    color: CATS.map((c) => c.color),
    legend: {
      top: 0,
      left: 'center',
      itemWidth: 10,
      itemHeight: 10,
      itemGap: 14,
      textStyle: { fontSize: 12, color: INK, fontFamily: FONT },
      data: CATS.map((c) => c.name),
      selectedMode: false,
    },
    tooltip: {
      confine: true,
      borderColor: '#d8dee7',
      textStyle: { fontSize: 12, color: INK, fontFamily: FONT },
      formatter(p) {
        if (p.dataType === 'node') {
          const n = p.data.raw
          if (n.kind === 'article') {
            const rank = n.hybrid_rank != null ? `<br/>混合检索第 ${n.hybrid_rank} 名` : ''
            return `[${n.n ?? '?'}] ${n.name}<br/>${ROLE_LABEL[n.role] || ''}${rank}<br/><span style="color:#8a95a5">点击查看原文</span>`
          }
          return `${KIND_LABEL[n.kind] || n.kind}：${n.name}`
        }
        const e = p.data.raw
        return `${e.label || e.relation}（${e.relation}）`
      },
    },
    series: [
      {
        type: 'graph',
        layout: 'none',
        ...MARGIN,
        roam: true,
        nodeScaleRatio: 0,
        categories: CATS.map((c) => ({ name: c.name, itemStyle: { color: c.color } })),
        data,
        links,
        edgeSymbol: ['none', 'arrow'],
        edgeSymbolSize: 7,
        emphasis: { focus: 'adjacency', lineStyle: { width: 3 } },
      },
    ],
  }
}

function render() {
  if (!chart) return
  chart.setOption(option(), true)
  chart.resize()
}

onMounted(() => {
  chart = init(el.value)
  chart.on('click', (p) => {
    if (p.dataType === 'node' && p.data.raw.kind === 'article') emit('open', p.data.raw.id)
  })
  let lastWidth = 0
  observer = new ResizeObserver(() => {
    if (!chart || el.value.clientWidth === lastWidth) return
    lastWidth = el.value.clientWidth
    render()
  })
  observer.observe(el.value)
  render()
})

watch(() => props.graph, render, { deep: true })
watch(height, () => setTimeout(() => chart && chart.resize()))

onBeforeUnmount(() => {
  observer?.disconnect()
  chart?.dispose()
  chart = null
})
</script>

<template>
  <div class="subgraph">
    <div ref="el" class="chart" :style="{ height: height + 'px' }"></div>
    <div class="line-legend">
      <span><i class="line path"></i>扩展路径</span>
      <span><i class="line direct"></i>证据间直接关系</span>
      <span><i class="line supersedes"></i>新法取代</span>
      <span class="tip">左列种子 · 中列桥接节点 · 右列其余证据；点击法条查看原文</span>
    </div>
  </div>
</template>

<style scoped>
.subgraph {
  border: 1px solid var(--c-border);
  border-radius: 4px;
  padding: 10px 4px 10px;
  background: var(--c-surface);
}
.chart {
  width: 100%;
}
.line-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 4px 16px;
  margin: 4px 10px 0;
  padding-top: 8px;
  border-top: 1px solid var(--c-rule);
  font-size: 12px;
  color: var(--c-text);
}
.line {
  display: inline-block;
  width: 26px;
  margin-right: 5px;
  vertical-align: middle;
}
.line.path {
  border-top: 2px solid #4a5668;
}
.line.direct {
  border-top: 2px dashed #a3adbb;
}
.line.supersedes {
  border-top: 3px solid var(--c-seal);
}
.tip {
  flex-basis: 100%;
  color: var(--c-muted);
}
</style>
