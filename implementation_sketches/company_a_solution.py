import mysql
from asyncio import create_task, sleep
rooms = {}         
inproc_queue = []   

async def handle_request(req, ws):
    # parse + lightweight validation (CPU-light)
    u = req["user_id"]; r = req["room_id"]; c = req["content"]
    if not c or len(c) > 1024:
        return {"error": "invalid_message"}

    # broadcast directly to sockets in the same room (non-blocking sends)
    for conn in rooms.get(r, []):
        if not conn.closed:
            await conn.send(c)  

    # enqueue persistence outside the hot path to keep latency low
    inproc_queue.append((u, r, c))
    return {"ok": True}

async def db_writer():
    # background task in the same process: batch inserts to MySQL
    batch = []
    while True:
        # drain small batches quickly to avoid memory growth
        while inproc_queue and len(batch) < 200:
            batch.append(inproc_queue.pop())
        if batch:
            rows = [{"user_id":u, "room_id":r, "content":c} for (u,r,c) in batch]
            await mysql.insert_many("messages", rows)  
            batch.clear()
        await sleep(0.01)  

async def main():
    await mysql.connect_pool(size=20)  
    create_task(db_writer())          
    while True:
        req, ws = await ws_queue.get()
        await handle_request(req, ws)
