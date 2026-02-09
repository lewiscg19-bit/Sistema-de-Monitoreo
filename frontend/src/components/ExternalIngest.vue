<template>
  <div>
    <h2>Ingesta API Externa</h2>
    <button @click="runIngest">Ejecutar ingesta</button>

    <p v-if="result">
      Registros procesados: {{ result.records_processed }}
    </p>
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

