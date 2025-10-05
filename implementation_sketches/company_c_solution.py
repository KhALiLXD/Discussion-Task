
import asyncio
from http.client import HTTPConnection


class ConnectionManager:
    def __init__(self, pool_size=20):
        self.pool = [HTTPConnection() for _ in range(pool_size)]

    async def handle_multiple_requests(self, req):
        # 1) parse the request
        services = req["services"]  # which microservices to call
        
        # fan-out requests in parallel (async gather)
        results = await asyncio.gather(*[
            self._fetch_service(s, req["payload"]) for s in services
        ])

        # 3) combined JSON responses
        combined_json = self._json_combiner(results)
        return combined_json

    async def _fetch_service(self, service, payload):
        conn = self._get_connection()
        resp = await conn.send(service, payload)
        return resp

    def _json_combiner(self, results):
        final = {}
        for r in results:
            final.update(r)
        return final
