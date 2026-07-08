from locust import HttpUser, task, between
import random

class UsuarioSoporte(HttpUser):
    # Espera aleatoria entre 1 y 2 segundos entre peticiones de cada usuario simulado
    wait_time = between(1, 2)

    @task(1)
    def ver_formulario(self):
        self.client.get("/")

    @task(2)
    def enviar_formulario(self):
        self.client.post("/enviar", data={
            "usuario": f"User_{random.randint(1, 1000)}",
            "equipo": f"EQ-{random.randint(100, 999)}",
            "descripcion": "Prueba de estres automatizada con Locust"
        }) 