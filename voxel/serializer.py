import json

def save_world(world, path="project.json"):
    with open(path, "w") as f:
        json.dump(
            {str(k): v for k, v in world.voxels.items()},
            f
        )

def load_world(world, path="project.json"):
    with open(path, "r") as f:
        data = json.load(f)
        world.voxels = {
            tuple(map(int, k.strip("()").split(","))): tuple(v)
            for k, v in data.items()
        }
