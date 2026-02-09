<script setup>
import { ref } from "vue"

const API = "http://127.0.0.1:8000"

const filters = ref({
  entity_id: "",
  period: "",
  variable_code: ""
})

const results = ref([])

async function search() {
  const params = new URLSearchParams(filters.value)
  const res = await fetch(`${API}/monitoring?${params}`)
  results.value = await res.json()
}
</script>

<template>
  <h2>Monitoreo de datos</h2>

  <input v-model="filters.entity_id" placeholder="CIF" />
  <input v-model="filters.period" placeholder="Periodo" />
  <input v-model="filters.variable_code" placeholder="Código variable (X16)" />

  <button @click="search">Consultar</button>

  <table border="1" cellpadding="5">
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
