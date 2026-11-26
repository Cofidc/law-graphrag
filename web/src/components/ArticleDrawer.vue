<script setup>
import { ref, watch, computed } from 'vue'
import { getArticle } from '../api.js'

const props = defineProps({ articleId: String })
const emit = defineEmits(['update:articleId'])

const article = ref(null)
const loading = ref(false)
const error = ref('')
const cache = new Map()

const visible = computed({
  get: () => !!props.articleId,
  set: (v) => {
    if (!v) emit('update:articleId', null)
  },
})

const STATUS_LABEL = { repealed: '已失效', partially_repealed: '部分失效' }

watch(
  () => props.articleId,
  async (id) => {
    if (!id) return
    error.value = ''
    if (cache.has(id)) {
      article.value = cache.get(id)
      return
    }
    loading.value = true
    article.value = null
    try {
      const a = await getArticle(id)
      cache.set(id, a)
      if (props.articleId === id) article.value = a
    } catch (e) {
      if (props.articleId === id) error.value = e.message
    } finally {
      loading.value = false
    }
  },
)

function go(id) {
  emit('update:articleId', id)
}
</script>

<template>
  <el-drawer v-model="visible" :title="article?.cite || '法条原文'" size="460px" direction="rtl">
    <div v-loading="loading" class="drawer-body">
      <el-alert v-if="error" type="error" :closable="false" :title="`加载失败：${error}`" />
      <template v-if="article">
        <div class="meta">
          <div>{{ article.law }}</div>
          <div v-if="article.chapter" class="chapter">{{ article.chapter }}</div>
        </div>
        <div v-if="article.superseded_by.length" class="rel warn">
          本条已被新法取代：
          <a v-for="s in article.superseded_by" :key="s.id" class="cite-link" @click="go(s.id)">{{ s.cite || s.id }}</a>
        </div>
        <div v-if="article.supersedes.length" class="rel">
          本条取代了：
          <a v-for="s in article.supersedes" :key="s.id" class="cite-link" @click="go(s.id)">{{ s.cite || s.id }}</a>
        </div>
        <div
          v-for="p in article.paragraphs"
          :key="p.no"
          class="para"
          :class="{ invalid: p.status !== 'valid' }"
        >
          <div class="para-head">
            第 {{ p.no }} 款
            <el-tag v-if="p.status !== 'valid'" size="small" type="info">{{ STATUS_LABEL[p.status] || p.status }}</el-tag>
          </div>
          <p>{{ p.text }}</p>
          <p v-for="(it, i) in p.items" :key="i" class="item">{{ it }}</p>
        </div>
      </template>
    </div>
  </el-drawer>
</template>

<style scoped>
.drawer-body {
  min-height: 120px;
}
.meta {
  color: #606266;
  font-size: 13px;
  margin-bottom: 12px;
}
.chapter {
  color: #909399;
  margin-top: 2px;
}
.rel {
  font-size: 13px;
  margin-bottom: 8px;
  padding: 6px 10px;
  background: #f4f4f5;
  border-radius: 4px;
}
.rel.warn {
  background: #fef0f0;
  color: #c45656;
}
.rel .cite-link {
  margin-right: 8px;
}
.para {
  margin-bottom: 14px;
  line-height: 1.8;
  font-size: 14px;
}
.para p {
  margin: 2px 0;
}
.para-head {
  font-size: 12px;
  color: #909399;
  display: flex;
  gap: 6px;
  align-items: center;
}
.item {
  padding-left: 1em;
}
.para.invalid {
  color: #b1b3b8;
}
.para.invalid p {
  text-decoration: line-through;
  text-decoration-color: #d4d7de;
}
</style>
