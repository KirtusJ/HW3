"""External comparator only. No Python runs in Wren or in Tailorbird."""
import asyncio, uvicorn
count = 0
async def app(scope, receive, send):
    global count
    count += 1
    client = count
    await send({"type":"http.response.start","status":200,"headers":[(b"content-type",b"text/event-stream")]})
    for i in range(1,7):
        b = f"id: {i}\ndata: connection={client} handled={count}\n\n".encode()
        await send({"type":"http.response.body","body":b,"more_body":True})
        await asyncio.sleep(.25)
    await send({"type":"http.response.body","body":b""})
if __name__ == "__main__":
    print(uvicorn.__version__, flush=True)
    uvicorn.run(app, host="127.0.0.1", port=19300, loop="asyncio", http="h11", lifespan="off", access_log=False)
