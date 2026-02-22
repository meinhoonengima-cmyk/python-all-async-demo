# import asyncio

# async def connect_to_server():
#     reader, writer = await asyncio.open_connection('127.0.0.1', 8888)
#     writer.write(b'Hello, Server!\n')
#     await writer.drain()    

#     data = await reader.readline()
#     print(f"Received response: {data.decode().strip()}")
#     print("Connected to server")
#     print("Disconnected from server")
#     # writer.close()                          

# if __name__ == "__main__":
#     asyncio.run(connect_to_server())    


# convert the above to context manager
import asyncio
import json
import random
import time
def timeprompt(message):
    print(f"[{time.asctime()}]:->{message}")

class TCPClient:
    
    def __init__(self, host='127.0.0.1', port=8888, wait_time=1):
        self.host = host
        self.port = port
        self.wait_time = {"wait": wait_time}
        self.reader = None
        self.writer = None

    async def __aenter__(self):
        self.reader, self.writer = await asyncio.open_connection(self.host, self.port)
        timeprompt(f"Connected to server for the client requested for the watiting time:{self.wait_time['wait']}")
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):   
        # print("Disconnected from server")
        self.writer.close()
        await self.writer.wait_closed()

    async def send_message(self):
        data = json.dumps(self.wait_time)+"\n"
        self.writer.write(data.encode())
        await self.writer.drain()
        data = await self.reader.readline()
        timeprompt(f"Received response: {data.decode().strip()}")

async def client(wait_time):
    async with TCPClient(wait_time=wait_time) as client:
        await client.send_message()

async def run_clients(clients):
    for client in asyncio.as_completed(clients):
        yield await client

async def waiting(time):
    timeprompt(f"Started separate coroutine to wait for {time}s")
    await asyncio.sleep(time)
    timeprompt(f"Separated coroutine Waited for:{time}s")
class AsyncTCPClientIteraor:
    def __init__(self, clients):
        self.clients = clients
    def __aiter__(self):
        return self
    def __anext__(self):
        async fo
async def main():
    asyncio.create_task(waiting(5))

    clients = [client(random.randint(6,7)) for i in range(2)]
    async for i in clients:
        print(i)
    async for _client in run_clients(clients):
        pass
    await asyncio.create_task(waiting(5))

if __name__ == "__main__":    
    asyncio.run(main())       