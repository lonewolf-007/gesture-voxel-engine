class ChunkRenderCache:
    def __init__(self):
        # (cx,cy,cz) -> {(x,y,z): color}
        self.cache = {}
        self.dirty_chunks = set()

    def mark_dirty(self, chunk_key):
        self.dirty_chunks.add(chunk_key)

    def update_chunk(self, chunk_key, voxel_dict):
        self.cache[chunk_key] = voxel_dict
        if chunk_key in self.dirty_chunks:
            self.dirty_chunks.remove(chunk_key)

    def get_all_voxels(self):
        result = {}
        for voxels in self.cache.values():
            result.update(voxels)
        return result
