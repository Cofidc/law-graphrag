<script setup>
import { reactive, ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { login, register, me } from '../api.js'

const props = defineProps({ visible: Boolean, tab: { type: String, default: 'login' } })
const emit = defineEmits(['update:visible', 'update:tab', 'logged-in'])

const form = reactive({ username: '', password: '' })
const submitting = ref(false)
const show = computed({ get: () => props.visible, set: (v) => emit('update:visible', v) })
const active = computed({ get: () => props.tab, set: (v) => emit('update:tab', v) })

async function submit() {
  const username = form.username.trim()
  if (!username || !form.password) {
    ElMessage.warning('请输入用户名和密码')
    return
  }
  submitting.value = true
  try {
    if (active.value === 'register') {
      await register(username, form.password)
      ElMessage.success('注册成功')
    }
    const res = await login(username, form.password)
    const u = (await me()) || (res && res.username ? res : { username })
    form.password = ''
    emit('logged-in', u)
  } catch (e) {
    ElMessage.error(e.message)
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <el-dialog v-model="show" width="400px" :close-on-click-modal="false" append-to-body class="auth-dialog">
    <el-tabs v-model="active" stretch>
      <el-tab-pane label="登录" name="login" />
      <el-tab-pane label="注册" name="register" />
    </el-tabs>
    <el-form label-width="64px" @submit.prevent="submit">
      <el-form-item label="用户名">
        <el-input v-model="form.username" autocomplete="username" maxlength="32" />
      </el-form-item>
      <el-form-item label="密码">
        <el-input
          v-model="form.password"
          type="password"
          show-password
          :autocomplete="active === 'register' ? 'new-password' : 'current-password'"
          @keyup.enter="submit"
        />
      </el-form-item>
    </el-form>
    <div class="tip">演示账号：demo / demo123</div>
    <template #footer>
      <el-button @click="show = false">取消</el-button>
      <el-button type="primary" :loading="submitting" @click="submit">
        {{ active === 'register' ? '注册并登录' : '登录' }}
      </el-button>
    </template>
  </el-dialog>
</template>

<style scoped>
.tip {
  font-size: 12.5px;
  color: var(--c-muted);
  padding-left: 64px;
}
</style>

<style>
.auth-dialog {
  border-top: 3px solid var(--c-ink);
  border-radius: 4px;
}
.auth-dialog .el-dialog__body {
  padding-top: 0;
}
.auth-dialog .el-tabs__item {
  font-size: 15px;
}
.auth-dialog .el-tabs__header {
  margin-bottom: 20px;
}
</style>
