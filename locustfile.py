from locust import HttpUser, task, between


class SistemaMonitoreoUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def ingest_form_data(self):

        data = {
            "entity_id": "B12345678",
            "period": "2025",
            "variable_name": "Antigüedad",
            "value": 12
        }

        self.client.post("/ingest/form", json=data)