import asyncio
import json
async def handle_client(reader, writer):
    client_address = writer.get_extra_info('peername')
    data = await reader.readline()
    data =json.loads(data.decode().strip("\r\n"))
    
    await asyncio.sleep(data["wait"])  # Simulate processing time
    response = "Server resonded after waiting for {} seconds\n".format(data["wait"])
    writer.write(response.encode())
    await writer.drain()

    print(f"Client connected: {client_address}")
    print("Client connected")
    print("Client disconnected")
    writer.close()

async def main():
    server = await asyncio.start_server(handle_client, '127.0.0.1', 8888)
    print("Server started on 127.0.0.1:8888")
    async with server:
        await server.serve_forever()
if __name__ == "__main__":
    asyncio.run(main())