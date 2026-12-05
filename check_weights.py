"""Report vertices without deform-bone weights on selected Blender meshes."""

import bpy


def check_mesh(mesh):
    modifiers = [modifier for modifier in mesh.modifiers
                 if modifier.type == 'ARMATURE' and modifier.show_viewport]
    if not modifiers:
        return "SKIPPED — no enabled Armature modifier"
    if len(modifiers) > 1:
        return "SKIPPED — multiple enabled Armature modifiers"

    modifier = modifiers[0]
    rig = modifier.object
    if rig is None or rig.type != 'ARMATURE':
        return "SKIPPED — Armature modifier has no armature target"
    if not modifier.use_vertex_groups or modifier.use_bone_envelopes:
        return "SKIPPED — rig does not use vertex groups exclusively"
    if modifier.vertex_group:
        return "SKIPPED — Armature modifier has a vertex group mask"

    vertices = mesh.data.vertices
    if not vertices:
        return "SKIPPED — empty mesh"

    deform_bones = {bone.name for bone in rig.data.bones if bone.use_deform}
    deform_groups = {group.index for group in mesh.vertex_groups
                     if group.name in deform_bones}
    missing = []
    for vertex in vertices:
        if not any(link.weight > 0 and link.group in deform_groups
                   for link in vertex.groups):
            missing.append(vertex.index)

    if not missing:
        return f"OK — all {len(vertices)} vertices have a positive deform-bone weight"

    shown = ", ".join(str(index) for index in missing[:30])
    if len(missing) > 30:
        shown += f" (+{len(missing) - 30} more)"
    return (f"CHECK — {len(missing)} of {len(vertices)} vertices have no positive "
            f"deform-bone weight\n  Vertex indices: {shown}")


def main():
    lines = ["Avatar weight check", ""]
    if bpy.context.mode != 'OBJECT':
        lines.append("Switch to Object Mode, select the skinned meshes, and run again.")
    else:
        meshes = sorted((obj for obj in bpy.context.selected_objects
                         if obj.type == 'MESH'), key=lambda obj: obj.name)
        for mesh in meshes:
            lines.append(f"{mesh.name}: {check_mesh(mesh)}")
        if not meshes:
            lines.append("Select at least one skinned mesh in the viewport and run again.")
    report = bpy.data.texts.new("Avatar Weight Report")
    report.write("\n".join(lines) + "\n")
    report.cursor_set(0)
    if bpy.context.area and bpy.context.area.type == 'TEXT_EDITOR':
        bpy.context.space_data.text = report


if __name__ == "__main__":
    main()
