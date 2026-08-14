<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'

type DictationWord = { id: string; word: string; phoneticUk?: string; phoneticUs?: string }
type DictationSession = { mode: 'today' | 'review'; words: DictationWord[] }

const router = useRouter()
const storedSession = localStorage.getItem('wordkiller-dictation-session')
const session = ref<DictationSession | null>(storedSession ? JSON.parse(storedSession) : null)
const currentIndex = ref(0)
const answer = ref('')
const feedback = ref<'correct' | 'incorrect' | null>(null)
const showAnswer = ref(false)

const currentWord = computed(() => session.value?.words[currentIndex.value] ?? null)
const isLastWord = computed(() => !session.value || currentIndex.value === session.value.words.length - 1)

function normalize(value: string) {
  return value.trim().toLowerCase().replace(/\s+/g, ' ')
}

function playWord() {
  if (!currentWord.value || !('speechSynthesis' in window)) return
  window.speechSynthesis.cancel()
  const utterance = new SpeechSynthesisUtterance(currentWord.value.word)
  utterance.lang = currentWord.value.phoneticUs ? 'en-US' : 'en-GB'
  utterance.rate = 0.72
  const voice = window.speechSynthesis.getVoices().find((item) => item.lang.toLowerCase().startsWith(utterance.lang.toLowerCase()))
  if (voice) utterance.voice = voice
  window.speechSynthesis.speak(utterance)
}

function checkAnswer() {
  if (!currentWord.value || !answer.value.trim()) return
  feedback.value = normalize(answer.value) === normalize(currentWord.value.word) ? 'correct' : 'incorrect'
  showAnswer.value = true
}

function nextQuestion() {
  if (isLastWord.value) {
    router.push({ name: 'home' })
    return
  }
  currentIndex.value += 1
  answer.value = ''
  feedback.value = null
  showAnswer.value = false
}
</script>

<template>
  <main class="dictation-page">
    <header class="dictation-header"><button @click="router.push({ name: 'home' })">← 返回学习</button><p v-if="session">{{ session.mode === 'review' ? '复习听写' : '今日听写' }}</p></header>
    <section v-if="currentWord" class="dictation-card">
      <p class="eyebrow">DICTATION</p>
      <div class="dictation-progress"><span>第 {{ currentIndex + 1 }} 题</span><b>{{ currentIndex + 1 }} / {{ session?.words.length }}</b></div>
      <button class="play-word" aria-label="播放单词发音" @click="playWord">▶</button>
      <p class="listen-label">听音拼写</p>
      <input v-model="answer" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="输入你听到的单词" @keyup.enter="feedback ? nextQuestion() : checkAnswer()" />
      <p v-if="feedback" class="feedback" :class="feedback">{{ feedback === 'correct' ? '拼写正确' : '再看一眼正确拼写' }}</p>
      <div v-if="showAnswer" class="answer"><span>正确答案</span><strong>{{ currentWord.word }}</strong><small>{{ currentWord.phoneticUk || currentWord.phoneticUs }}</small></div>
      <div class="dictation-actions"><button v-if="!feedback" :disabled="!answer.trim()" @click="checkAnswer">检查拼写</button><button v-else @click="nextQuestion">{{ isLastWord ? '完成听写' : '下一题 →' }}</button></div>
    </section>
    <section v-else class="empty-session"><h1>没有可听写的词条</h1><button @click="router.push({ name: 'home' })">返回学习</button></section>
  </main>
</template>

<style scoped>
.dictation-page { min-height: 100vh; padding: 28px 24px 60px; background: #f5f6f0; color: #213429; }
.dictation-header { width: min(700px, 100%); display: flex; justify-content: space-between; align-items: center; margin: 0 auto; }.dictation-header button { padding: 7px 0; border: 0; color: #436247; background: transparent; font-size: 12px; font-weight: 700; }.dictation-header p { margin: 0; color: #7a887b; font: 11px 'Noto Sans SC', sans-serif; }
.dictation-card, .empty-session { width: min(540px, 100%); margin: 42px auto 0; padding: 30px clamp(22px, 5vw, 44px); border: 1px solid #d8ddd2; border-radius: 7px; background: #fff; text-align: center; }.eyebrow { margin: 0; color: #879188; font: 500 10px 'Noto Sans SC', sans-serif; letter-spacing: .8px; }.dictation-progress { display: flex; justify-content: space-between; margin-top: 14px; color: #68766a; font-size: 12px; }.dictation-progress b { color: #31563c; font-weight: 700; }.play-word { display: grid; place-items: center; width: 78px; height: 78px; margin: 35px auto 12px; padding-left: 4px; border: 1px solid #83a682; border-radius: 50%; color: #fff; background: #527c56; font-size: 24px; box-shadow: 0 8px 18px rgba(52, 90, 57, .18); }.listen-label { margin: 0; color: #657568; font-size: 13px; }.dictation-card input { width: 100%; margin-top: 30px; padding: 12px 13px; border: 1px solid #c9d4c7; border-radius: 5px; outline-color: #6d976d; color: #203528; background: #fbfcf8; font-size: 15px; text-align: center; }.feedback { margin: 13px 0 0; font-size: 12px; }.feedback.correct { color: #35713e; }.feedback.incorrect { color: #9a6a28; }.answer { display: grid; gap: 5px; margin-top: 18px; padding: 13px; border-radius: 5px; background: #f3f6ef; }.answer span { color: #809080; font-size: 10px; }.answer strong { color: #263d2b; font: 600 26px 'Noto Sans SC', sans-serif; }.answer small { color: #7e8a80; font-size: 11px; }.dictation-actions { margin-top: 24px; }.dictation-actions button, .empty-session button { padding: 9px 16px; border: 1px solid #426e4a; border-radius: 4px; color: #fff; background: #426e4a; font-size: 12px; font-weight: 700; }.dictation-actions button:disabled { border-color: #d5ddd2; color: #9aa49b; background: #e9ede7; }.empty-session h1 { margin: 0; font: 600 22px 'Noto Sans SC', sans-serif; }.empty-session button { margin-top: 20px; }
@media (max-width: 620px) { .dictation-page { padding: 18px 16px 40px; }.dictation-card { margin-top: 28px; }.play-word { width: 70px; height: 70px; } }
</style>
