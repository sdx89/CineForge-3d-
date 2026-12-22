import bpy, json, time, os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
p=bpy.context.preferences.addons['cycles'].preferences
devices=[]
for backend in ('OPTIX','CUDA'):
    try:
        p.compute_device_type=backend
        p.refresh_devices()
        devices=[d for d in p.devices if d.type==backend]
        if devices: break
    except Exception: continue
if not devices: raise RuntimeError('No NVIDIA Cycles GPU detected')
for d in p.devices: d.use=d in devices
s.cycles.device='GPU'
s.cycles.samples=32
s.cycles.use_denoising=True
bpy.ops.mesh.primitive_monkey_add(location=(0,0,1))
o=bpy.context.object
bpy.ops.object.shade_smooth()
m=o.modifiers.new('Subdivision','SUBSURF');m.levels=2;m.render_levels=2
bpy.ops.mesh.primitive_plane_add(size=200)
bpy.ops.object.camera_add(location=(4,-6,3))
s.camera=bpy.context.object
s.camera.rotation_euler=(Vector((0,0,1))-s.camera.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='AREA',location=(2,-3,5))
bpy.context.object.data.energy=1000
bpy.context.object.data.shape='DISK'
bpy.context.object.data.size=3
s.render.resolution_x=540
s.render.resolution_y=960
s.render.resolution_percentage=100
s.render.filepath='/kaggle/working/benchmark.png'
t=time.monotonic()
bpy.ops.render.render(write_still=True)
report={'backend':backend,'devices':[d.name for d in devices],'seconds':time.monotonic()-t,'blender':bpy.app.version_string}
with open('/kaggle/working/report.json','w') as f: json.dump(report,f,indent=2)
print(json.dumps(report))
