<template>
  <div class="manual-ingestion-container">
    <h2 class="manual-ingestion-title">Ingesta Manual</h2>

    <form class="manual-form" @submit.prevent="submitForm">
      <div class="form-group">
        <label class="form-label">CIF</label>
        <input
          class="form-input"
          v-model="form.entity_id"
          required
        />
      </div>

      <div class="form-group">
        <label class="form-label">Periodo</label>
        <input
          class="form-input"
          v-model="form.period"
          required
        />
      </div>

      <div class="form-group">
        <label class="form-label">Variable</label>
        <select
          class="form-select"
          v-model="form.variable_name"
          required
        >
          <option disabled value="">Seleccione una variable</option>
          <option
            v-for="v in variables"
            :key="v"
            :value="v"
          >
            {{ v }}
          </option>
        </select>
      </div>

      <div class="form-group">
        <label class="form-label">Valor</label>
        <input
          class="form-input"
          v-model.number="form.value"
          type="number"
          step="any"
          placeholder="Valor"
          required
        />
      </div>

      <button class="submit-button" type="submit">
        Enviar
      </button>
    </form>

    <p v-if="message" class="form-message">
      {{ message }}
    </p>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "../services/api";

const form = ref({
  entity_id: "",
  period: "",
  variable_name: "",
  value: null,
});

const variables = ref([]);
const message = ref("");

const submitForm = async () => {
  try {
    await api.post("/ingest/form", form.value);
    message.value = "Registro guardado correctamente";

    form.value = {
      entity_id: "",
      period: "",
      variable_name: "",
      value: null,
    };
  } catch (err) {
    message.value = "Error al guardar";
  }
};

onMounted(async () => {
  const res = await api.get("/catalog/variables");
  variables.value = res.data.variables;
});
</script>

