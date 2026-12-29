import bpy as b,os
from mathutils import Vector
assert b.app.background, "Use standalone Blender background mode only"
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_percentage=100;s.render.resolution_x=520;s.render.resolution_y=520
b.ops.object.camera_add(location=(4,-9,6));cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=3.5
def aim(o):o.rotation_euler=(Vector((0,0,1.42))-o.location).to_track_quat('-Z','Y').to_euler()
aim(cam)
for x,y,z,p,c in [(-4,-3,6,660,(.6,.85,1)),(2,2,5,940,(.5,.78,1)),(4,-3,3,280,(1,.8,.6))]:
 b.ops.object.light_add(type='AREA',location=(x,y,z));l=b.context.object;l.data.energy=p;l.data.color=c;l.data.size=3;aim(l)

root=os.path.abspath('book-render')+os.sep;os.makedirs(root,exist_ok=False)
s.render.fps=25
def cube(x,y,z,w,d,h,c):
 b.ops.mesh.primitive_cube_add(location=(x,y,z));o=b.context.object;o.scale=(w,d,h);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 a=o.modifiers.new('Round','BEVEL');a.width=min(.042,h*.65);a.segments=5
 m=b.data.materials.new('finish');m.use_nodes=True;q=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');q.inputs['Base Color'].default_value=(*c,1);q.inputs['Metallic'].default_value=.46;q.inputs['Roughness'].default_value=.29;o.data.materials.append(m);o.parent=p
b.ops.object.empty_add(location=(0,0,0));p=b.context.object
blue=(.015,.16,.56);gold=(1,.56,.125)
cube(0,0,1.42,1.16,.77,.155,(.93,.82,.62))
for z in [1.24,1.6]:cube(0,0,z,1.22,.82,.042,blue)
cube(0,-.79,1.42,1.22,.058,.213,blue)
for x in [-1,-.88,.88,1]:cube(x,-.85,1.42,.022,.012,.2,gold)
cube(0,0,1.65,.57,.24,.011,gold)
for i,r in [(1,-.62),(12,.18),(21,.0)]:p.rotation_euler.z=r;p.keyframe_insert(data_path='rotation_euler',frame=i)
for i in range(1,22):
 s.frame_set(i);s.render.filepath=root+'book%d.png'%i;b.ops.render.render(write_still=True)
