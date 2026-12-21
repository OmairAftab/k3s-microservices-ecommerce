from locust import HttpUser, task, between


class EcommerceUser(HttpUser):
    wait_time = between(0.05, 0.2)

    @task(2)
    def view_homepage(self):
        self.client.get("/", name="GET / (frontend)")

    @task(3)
    def list_products(self):
        self.client.get("/products/api/products", name="GET /products/api/products")

    @task(6)
    def get_cart(self):
        self.client.get("/cart/api/cart", name="GET /cart/api/cart")

    @task(2)
    def get_inventory_health(self):
        self.client.get("/inventory/health", name="GET /inventory/health")
