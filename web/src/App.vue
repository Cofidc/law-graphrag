<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import * as api from './api.js'
import HistoryPanel from './components/HistoryPanel.vue'
import ChatPanel from './components/ChatPanel.vue'
import EvidencePanel from './components/EvidencePanel.vue'
import ArticleDrawer from './components/ArticleDrawer.vue'
import AuthDialog from './components/AuthDialog.vue'

const user = ref(null)
const examples = ref([])
const historyItems = ref([])
const historyLoading = ref(false)
const activeHistoryId = ref(null)
const turns = ref([])
const activeIndex = ref(-1)
const drawerId = ref(null)
const authVisible = ref(false)
const authTab = ref('login')
const chatPanel = ref(null)
let controller = null
let historyRequest = 0

const activeTurn = computed(() => turns.value[activeIndex.value] || null)
const busy = computed(() => {
  const t = turns.value[turns.value.length - 1]
  return !!t && (t.status === 'retrieving' || t.status === 'generating')
})

function newTurn(question) {
  return {
    question,
    status: 'retrieving', // retrieving / generating / done / error / aborted
    retrieval: null,
    graph: null,
    sentences: [],
    resetting: false,
    done: null,
    error: null,
    fromHistory: false,
  }
}

async function refreshHistory() {
  if (!user.value) {
    historyItems.value = []
    return
  }
  historyLoading.value = true
  try {
    historyItems.value = (await api.listHistory()) || []
  } catch (e) {
    ElMessage.error(`历史加载失败：${e.message}`)
  } finally {
    historyLoading.value = false
  }
}

function stop() {
  if (controller) controller.abort()
  controller = null
}

function newConversation() {
  historyRequest++
  if (!turns.value.length) return
  stop()
  turns.value = []
  activeIndex.value = -1
  activeHistoryId.value = null
  drawerId.value = null
  chatPanel.value?.resetComposer()
}

async function ask(question) {
  question = (question || '').trim()
  if (!question) return
  historyRequest++
  stop()
  const ctrl = new AbortController()
  controller = ctrl
  turns.value.push(newTurn(question))
  const idx = turns.value.length - 1
  activeIndex.value = idx
  activeHistoryId.value = null
  const turn = turns.value[idx] // 取响应式代理
  const handlers = {
    retrieval(d) {
      turn.retrieval = d
      turn.status = 'generating'
    },
    graph(d) {
      turn.graph = d
    },
    sentence(d) {
      turn.resetting = false
      turn.sentences.push(d)
    },
    reset() {
      turn.sentences = []
      turn.resetting = true
    },
    done(d) {
      turn.done = d
      turn.resetting = false
      turn.status = 'done'
      if (d.history_id != null && user.value) {
        activeHistoryId.value = d.history_id
        refreshHistory()
      }
    },
    error(d) {
      turn.error = (d && d.message) || String(d || '未知错误')
      turn.resetting = false
      turn.status = 'error'
    },
  }
  try {
    await api.ask(question, (event, data) => {
      if (controller === ctrl) handlers[event]?.(data)
    }, ctrl.signal)
    if (turn.status === 'retrieving' || turn.status === 'generating') {
      turn.status = 'error'
      turn.error = turn.error || '连接意外结束'
    }
  } catch (e) {
    if (e.name === 'AbortError') {
      if (turn.status !== 'done') turn.status = 'aborted'
    } else {
      turn.status = 'error'
      turn.error = e.message
    }
  } finally {
    if (controller === ctrl) controller = null
  }
}

async function openHistory(id) {
  const request = ++historyRequest
  stop()
  try {
    const item = await api.getHistory(id)
    if (request !== historyRequest) return
    const snap = api.adaptSnapshot(item.result || {})
    turns.value = [
      {
        ...newTurn(item.question),
        ...snap,
        status: snap.done ? 'done' : 'error',
        error: snap.done ? null : '该记录没有完整结果',
        fromHistory: true,
        snapshotId: id,
        createdAt: item.created_at,
      },
    ]
    activeIndex.value = 0
    activeHistoryId.value = id
  } catch (e) {
    if (request === historyRequest) ElMessage.error(`读取历史失败：${e.message}`)
  }
}

async function removeHistory(id) {
  try {
    await ElMessageBox.confirm('确定删除这条历史记录吗？', '删除确认', { type: 'warning' })
  } catch {
    return
  }
  try {
    await api.deleteHistory(id)
    if (turns.value.some((turn) => turn.snapshotId === id || turn.done?.history_id === id)) {
      newConversation()
    }
    await refreshHistory()
  } catch (e) {
    ElMessage.error(`删除失败：${e.message}`)
  }
}

function openAuth(tab) {
  authTab.value = tab
  authVisible.value = true
}

async function onLoggedIn(u) {
  user.value = u
  authVisible.value = false
  await refreshHistory()
}

async function doLogout() {
  try {
    await api.logout()
  } catch {
    /* 忽略 */
  }
  user.value = null
  historyItems.value = []
  activeHistoryId.value = null
}

onMounted(async () => {
  try {
    examples.value = (await api.getExamples()) || []
  } catch (e) {
    ElMessage.warning(`示例题加载失败：${e.message}`)
  }
  try {
    user.value = await api.me()
  } catch {
    user.value = null
  }
  await refreshHistory()
})
</script>

<template>
  <div class="layout">
    <header class="topbar">
      <div class="title">
        <span class="seal" aria-hidden="true">劳</span>
        <span class="name">劳动争议法律问答</span>
        <span class="sub">GraphRAG</span>
        <el-tag v-if="api.MOCK" size="small" type="warning" effect="plain">演示数据</el-tag>
      </div>
      <div class="auth">
        <template v-if="user">
          <span class="username">{{ user.username }}</span>
          <el-button size="small" @click="doLogout">退出</el-button>
        </template>
        <template v-else>
          <el-button size="small" type="primary" @click="openAuth('login')">登录</el-button>
          <el-button size="small" @click="openAuth('register')">注册</el-button>
        </template>
      </div>
    </header>
    <main class="main">
      <HistoryPanel
        class="col col-left"
        :user="user"
        :items="historyItems"
        :loading="historyLoading"
        :active-id="activeHistoryId"
        @open="openHistory"
        @remove="removeHistory"
        @login="openAuth('login')"
        @new-conversation="newConversation"
      />
      <ChatPanel
        ref="chatPanel"
        class="col col-center"
        :examples="examples"
        :turns="turns"
        :active-index="activeIndex"
        :busy="busy"
        @ask="ask"
        @stop="stop"
        @select="activeIndex = $event"
        @cite="drawerId = $event"
      />
      <EvidencePanel class="col col-right" :turn="activeTurn" @open="drawerId = $event" />
    </main>
    <ArticleDrawer v-model:article-id="drawerId" />
    <AuthDialog v-model:visible="authVisible" v-model:tab="authTab" @logged-in="onLoggedIn" />
  </div>
</template>

<style scoped>
.layout {
  height: 100vh;
  display: grid;
  grid-template-rows: 56px minmax(0, 1fr);
  background: var(--c-paper);
}
.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  background: var(--c-surface);
  border-bottom: 1px solid var(--c-border);
  box-shadow: inset 0 -3px 0 var(--c-ink);
  color: var(--c-ink);
  min-width: 0;
}
.title {
  display: flex;
  align-items: center;
  gap: 10px;
  white-space: nowrap;
  min-width: 0;
}
.seal {
  flex: none;
  width: 30px;
  height: 30px;
  display: grid;
  place-items: center;
  border-radius: 3px;
  background: var(--c-seal);
  color: #fff;
  font-family: var(--font-serif);
  font-size: 19px;
  font-weight: 700;
  line-height: 1;
  box-shadow: inset 0 0 0 2px var(--c-seal), inset 0 0 0 3px rgba(255, 255, 255, 0.55);
}
.name {
  font-family: var(--font-serif);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: 0.06em;
}
.sub {
  padding-left: 10px;
  border-left: 1px solid var(--c-border);
  font-size: 13px;
  color: var(--c-muted);
  letter-spacing: 0.04em;
}
.auth {
  display: flex;
  align-items: center;
  gap: 8px;
}
.auth .el-button {
  margin: 0;
}
.username {
  font-size: 14px;
  margin-right: 4px;
  color: var(--c-ink);
  font-weight: 600;
}
.main {
  display: grid;
  grid-template-columns: 228px minmax(0, 1fr) minmax(400px, 34%);
  min-height: 0;
  min-width: 0;
}
.col {
  min-width: 0;
  min-height: 0;
  overflow: hidden;
}
.col-left {
  border-right: 1px solid var(--c-border);
  background: var(--c-sunken);
}
.col-right {
  border-left: 1px solid var(--c-border);
  background: var(--c-surface);
}
</style>
