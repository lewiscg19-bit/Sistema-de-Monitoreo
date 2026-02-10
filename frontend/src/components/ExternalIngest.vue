<template>
  <div class="api-ingestion-container">
    <h2 class="api-ingestion-title">Ingesta API Externa</h2>

    <div class="api-card">
      <button
        class="api-run-button"
        @click="runIngest"
      >
        Ejecutar ingesta
      </button>

      <p
        v-if="result"
        class="api-result"
      >
        Registros procesados: 
        <span class="api-result-value">
          {{ result.records_processed }}
        </span>
      </p>
    </div>
  </div>
</template>


<script setup>
import { ref } from "vue";
import api from "../services/api";

const result = ref(null);

const runIngest = async () => {
  const response = await api.post("/ingest/external/pull");
  result.value = response.data;
};
</script>

