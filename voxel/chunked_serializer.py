import json


def save_chunked_world(voxel_system, path="project_chunked.json"):
    """
    Saves chunked voxel world to JSON
    """
    data = {
        "chunk_size": voxel_system.world.CHUNK_SIZE,
        "chunks": {}
    }

    for (cx, cy, cz), chunk in voxel_system.world.chunks.items():
        chunk_key = f"{cx},{cy},{cz}"
        data["chunks"][chunk_key] = {
            "voxels": {
                f"{lx},{ly},{lz}": list(color)
                for (lx, ly, lz), color in chunk.voxels.items()
            }
        }

    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def load_chunked_world(voxel_system, path="project_chunked.json"):
    """
    Loads chunked voxel world from JSON
    """
    with open(path, "r") as f:
        data = json.load(f)

    voxel_system.world.chunks.clear()

    for chunk_key, chunk_data in data["chunks"].items():
        cx, cy, cz = map(int, chunk_key.split(","))
        for voxel_key, color in chunk_data["voxels"].items():
            lx, ly, lz = map(int, voxel_key.split(","))
            gx = cx * voxel_system.world.CHUNK_SIZE + lx
            gy = cy * voxel_system.world.CHUNK_SIZE + ly
            gz = cz * voxel_system.world.CHUNK_SIZE + lz
            voxel_system.world.add_voxel((gx, gy, gz), tuple(color))
