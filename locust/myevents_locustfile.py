from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)
    host = "http://localhost:8089"   # adjust to your app’s base URL

    @task
    def view_my_events(self):
        # Request the /my-events route
        response = self.client.get("/my-events?user=locust_user")
        
        if response.status_code == 200:
            events = response.json()  # assuming API returns a JSON list
            # Optimized aggregation using sum() instead of manual loop
            total = sum(e[0] for e in events)
            return total
