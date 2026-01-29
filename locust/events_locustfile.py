from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def view_events(self):
        # Request events from your backend
        response = self.client.get("/events?user=locust_user")
        
        if response.status_code == 200:
            events = response.json()  # assuming your API returns JSON list of events
            # Optimized aggregation: use sum() with a generator expression
            total = sum(e[0] for e in events)
            return total
