<script setup>
import IngestForm from "./components/IngestForm.vue"
import ExcelUpload from "./components/ExcelUpload.vue"
import ExternalIngest from "./components/ExternalIngest.vue"
import MonitoringView from "./components/MonitoringView.vue"
import DataViewer from "./components/DataViewer.vue"
</script>

<template>
  <div class="app-container">
    <header class="app-header">
      <h1 class="app-title">
        Sistema de Monitoreo de Datos Financieros
      </h1>
      <p class="app-subtitle">
        Ingesta, monitoreo de información financiera
      </p>
    </header>

    <main class="app-content">
      <section class="app-section">
        <IngestForm />
      </section>

      <section class="app-section">
        <ExcelUpload />
      </section>

      <section class="app-section">
        <ExternalIngest />
      </section>

      <section class="app-section">
        <MonitoringView />
      </section>
    </main>
  </div>
</template>


<style>
body {
  font-family: Arial, sans-serif;
  margin: 30px;
}
hr {
  margin: 30px 0;
}
</style>

