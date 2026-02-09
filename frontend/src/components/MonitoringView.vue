<script setup>
import { ref, onMounted } from "vue"
import axios from "axios"

const API = "http://127.0.0.1:8000"

const filters = ref({
  entity_id: "",
  period: "",
  variable_name: ""
})

const variables = ref([])
const results = ref([])
const loading = ref(false)

onMounted(async () => {
  const res = await axios.get(`${API}/catalog/variables`)
  variables.value = res.data.variables
  
console.log(variables.value);
})


async function search() {
  loading.value = true
  try {
    const res = await axios.get(`${API}/data/records`, {
      params: filters.value
    })
    results.value = res.data.data
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <h2>Monitoreo de datos</h2>

  <input v-model="filters.entity_id" placeholder="CIF" />
  <input v-model="filters.period" placeholder="Periodo" />

  <select v-model="filters.variable_name">
    <option value="">-- Selecciona variable --</option>
    <option
      v-for="v in variables"
      :key="v"
      :value="v"
    >
      {{ v }}
    </option>
  </select>

  <button @click="search">Consultar</button>

  <p v-if="loading">Cargando...</p>

  <table v-if="results.length" border="1" cellpadding="5">
    <tr>
      <th>CIF</th>
      <th>Periodo</th>
      <th>Variable</th>
      <th>Valor</th>
      <th>Fuente</th>
    </tr>
    <tr v-for="row in results" :key="row.entity_id + row.variable_code">
      <td>{{ row.entity_id }}</td>
      <td>{{ row.period }}</td>
      <td>{{ row.variable_name }}</td>
      <td>{{ row.value }}</td>
      <td>{{ row.source }}</td>
    </tr>
  </table>
</template>
