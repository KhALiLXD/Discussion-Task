# Performance Analysis 

## Company A – Real-time Chat (Single-threaded)

**Throughput:**  
- The system has around 10,000 connected users. Each user sends about 1–2 messages per minute.  
- That means around **250 messages per second on average**, and maybe **700–800 msg/s at peak**.  
- A Node.js single-threaded model can handle this easily with 8 workers (one per CPU core).  

**Latency:**  
- Most operations are I/O (database or socket).  
- Expected response time is about **20–40 ms**, and it stays under 50 ms even during peak load.  

**Resource Usage:**  
- Each connection takes about 50 KB of memory.  
- For 10,000 users, that’s ~500 MB plus around 300 MB for the app itself.  
CPU usage stays moderate since most work is waiting for I/O.  

**Scalability:**  
- If users increase, we can add more workers or servers and use a message broker (like Redis) to sync messages between them.  

---

## Company B – Image Processing (Multi-threaded)

**Throughput:**  
- Each image takes around 2–10 seconds to process, and the server can work on several images at the same time.  
- With 16 CPU cores and 2 GB per image, around **16 images can be processed in parallel**, giving about **3–6 images per second** depending on GPU speed.  

**Latency:**  
- Each image takes 2–10 seconds, and if more than 16 are uploaded, the rest wait in queue.  
- So under heavy load, total wait time can reach up to **20 seconds**.  

**Resource Usage:**  
- CPU runs near 100% during processing.  
- Memory use is high (~2 GB per image).  
- No database usage, so I/O is minimal.  

**Scalability:**  
- Can scale up by adding more RAM or GPUs, or scale out by running multiple worker machines.  

---

## Company C – API Gateway (Multiplexing)

**Throughput:**  
- Handles around **1000 requests per second** normally, and must survive spikes up to **5000 req/s**.  
Each request calls 20+ microservices in parallel using HTTP/2.  
- This design lets each process handle hundreds of requests at once without blocking.  

**Latency:**  
- Most delay comes from waiting for other services (100–500 ms).  
- The gateway itself adds only a small delay for merging JSON.  
- Overall latency is about **0.3–0.5 seconds per request**.  

**Resource Usage:**  
- CPU use is moderate (30–70%) for JSON parsing.  
Memory stays under 1 GB since connections are reused and requests are short-lived.  

**Scalability:**  
- More instances can be added to handle extra load.  
Using connection pools and caching helps reduce pressure on microservices.