import asyncio
import json
import websockets

from core.systems.voxel_system import VoxelSystem

voxel_system = VoxelSystem()

async def handler(websocket):
    while True:
        data = {
            "voxels": voxel_system.get_render_voxels()
        }
        await websocket.send(json.dumps(data))
        await asyncio.sleep(0.05)

asyncio.run(websockets.serve(handler, "localhost", 8765))
