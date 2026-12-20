"""Inspect the default scene's mesh primitives and clip names of a local GLB 2.0."""
import json, struct, sys
from pathlib import Path

def inspect(data):
    magic, version, size, length, kind = struct.unpack_from("<4sIII4s",data)
    if (magic,version,size,kind)!=(b"glTF",2,len(data),b"JSON") or length>size-20:
        raise ValueError("Expected GLB 2.0 with a JSON header")
    doc=json.loads(data[20:20+length])
    clips=[a.get("name","") for a in doc.get("animations",[])]
    triangles=0
    def visit(index, parents):
        nonlocal triangles
        if index in parents:
            raise ValueError("Node cycle")
        node=doc["nodes"][index]
        if "mesh" in node:
            for prim in doc["meshes"][node["mesh"]]["primitives"]:
                if prim.get("mode",4)!=4:
                    raise ValueError("Only triangle lists supported")
                a=prim.get("indices",prim["attributes"]["POSITION"])
                triangles+=doc["accessors"][a]["count"]//3
        for child in node.get("children",[]):
            visit(child,parents|{index})
    for index in doc["scenes"][doc.get("scene",0)].get("nodes",[]):
        visit(index,set())
    return {"triangles": triangles,"joints_per_skin":[len(s["joints"]) for s in doc.get("skins",[])],"clips":clips}

if __name__=="__main__":
    if len(sys.argv)<2:
        sys.exit("Usage: python inspect_glb.py model.glb [Idle Walk Attack]")
    result=inspect(Path(sys.argv[1]).read_bytes())
    print(json.dumps(result,indent=2))
    missing=set(sys.argv[2:])-set(result["clips"])
    if missing:
        sys.exit("Missing clips: "+", ".join(sorted(missing)))
