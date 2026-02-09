<template>
  <div class="viewer">
    <h2>Visualización de datos monitoreados</h2>

    <!-- Filtros -->
    <div class="filters">
      <input
        type="text"
        placeholder="CIF"
        v-model="filters.entity_id"
      />

      <input
        type="text"
        placeholder="Periodo (ej: 2025)"
        v-model="filters.period"
      />

      <select v-model="filters.variable_code">
        <option value="">Seleccione variable</option>
        <option
          v-for="v in variables"
          :key="v.code"
          :value="v.code"
        >
          {{ v.name }}
        </option>
      </select>

      <button @click="fetchRecords" :disabled="loading">
        {{ loading ? "Consultando..." : "Consultar" }}
      </button>
    </div>

    <!-- Resultados -->
    <table v-if="records.length">
      <thead>
        <tr>
          <th>CIF</th>
          <th>Periodo</th>
          <th>Variable</th>
          <th>Valor</th>
          <th>Fuente</th>
          <th>Fecha</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="r in records" :key="r._id">
          <td>{{ r.entity_id }}</td>
          <td>{{ r.period }}</td>
          <td>{{ r.variable_name }}</td>
          <td>{{ r.value }}</td>
          <td>{{ r.source }}</td>
          <td>{{ formatDate(r.created_at) }}</td>
        </tr>
      </tbody>
    </table>

    <p v-else-if="!loading">No hay registros para los filtros seleccionados</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue"
import axios from "axios"

const filters = ref({
  entity_id: "",
  period: "",
  variable_code: ""
})

const records = ref([])
const variables = ref([])
const loading = ref(false)

/* 🔹 Cargar catálogo de variables */
const loadVariables = async () => {
  try {
    const response = await axios.get(
      "http://127.0.0.1:8000/catalog/variables"
    )
    variables.value = response.data.data
  } catch (error) {
    console.error("Error cargando variables", error)
  }
}

/* 🔹 Consultar datos */
const fetchRecords = async () => {
  loading.value = true
  try {
    const response = await axios.get(
      "http://127.0.0.1:8000/data/records",
      {
        params: {
          entity_id: filters.value.entity_id,
          period: filters.value.period,
          variable_code: filters.value.variable_code
        }
      }
    )

    records.value = response.data.data
  } catch (error) {
    console.error("Error consultando registros", error)
  } finally {
    loading.value = false
  }
}

/* 🔹 Formato de fecha */
const formatDate = (date) => {
  if (!date) return ""
  return new Date(date).toLocaleString()
}

onMounted(() => {
  loadVariables()
})
</script>

<style scoped>
.viewer {
  max-width: 1000px;
  margin: auto;
}

.filters {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

input,
select,
button {
  padding: 6px 10px;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  border: 1px solid #ccc;
  padding: 8px;
  text-align: center;
}

th {
  background: #f2f2f2;
}
</style>
