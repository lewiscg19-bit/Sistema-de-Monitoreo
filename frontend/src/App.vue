<script setup>
import IngestForm from "./components/IngestForm.vue"
import ExcelUpload from "./components/ExcelUpload.vue"
import ExternalIngest from "./components/ExternalIngest.vue"
import MonitoringView from "./components/MonitoringView.vue"
import DataViewer from "./components/DataViewer.vue"
</script>

<template>
  <h1>Sistema de Monitoreo de Datos Financieros</h1>

  <IngestForm />
  <hr />

  <ExcelUpload />
  <hr />

  <ExternalIngest />
  <hr />

  <MonitoringView />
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

