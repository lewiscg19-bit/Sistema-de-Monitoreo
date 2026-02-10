<template>
  <div class="excel-ingestion-container">
    <h2 class="excel-ingestion-title">📊 Ingesta desde Excel</h2>

    <div class="excel-card">
      <input
        class="file-input"
        type="file"
        accept=".xlsx"
        @change="onFileChange"
      />

      <button
        class="upload-button"
        @click="uploadExcel"
        :disabled="!file"
      >
        Subir Excel
      </button>

      <p v-if="message" class="upload-message">
        {{ message }}
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue"
import axios from "axios"

const file = ref(null)
const message = ref("")

function onFileChange(event) {
  file.value = event.target.files[0]
}

async function uploadExcel() {
  if (!file.value) return

  const formData = new FormData()
  formData.append("file", file.value)

  try {
    const response = await axios.post(
      "http://127.0.0.1:8000/ingest/excel",
      formData,
      {
        headers: {
          "Content-Type": "multipart/form-data"
        }
      }
    )

    message.value = `✅ Registros procesados: ${response.data.records_processed}`
  } catch (error) {
    message.value = "❌ Error al subir el Excel"
    console.error(error)
  }
}
</script>

<style scoped>
.card {
  border: 1px solid #ccc;
  padding: 1rem;
  margin-bottom: 1rem;
}
</style>

