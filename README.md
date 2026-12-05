# Avatar Weight Checker for Blender

Find vertices on a selected skinned mesh that have no positive weight on any deform bone. For example, if part of a hand stays behind as a Roblox avatar walks, the report can identify unweighted vertices to inspect in Blender.

## Run the check

1. Open the rigged model in Blender. Switch to **Object Mode**.
2. Select the mesh objects you want to inspect in the viewport or Outliner. For a split avatar, start with the hand that moves incorrectly.
3. Open the **Scripting** workspace. In the **Text Editor**, choose **Open**, select `check_weights.py`, then click the triangle **Run Script** button.
4. The Text Editor switches to **Avatar Weight Report**. Each selected mesh gets one result. To run again, select the script in the editor’s text dropdown and click **Run Script**.

## Read the result

| Result | What to check |
| --- | --- |
| OK | Each vertex has at least one positive weight in a group named after a deform bone on the target armature. A vertex can still follow the wrong bone or have a poor mix of weights. |
| CHECK | The report gives the affected count and up to 30 vertex indices from the original mesh. Inspect those vertices and their groups in Weight Paint or Edit Mode, correct the assignments you intend to change, and rerun the check. |
| SKIPPED | The report explains which rig setup prevented a reliable check. Rigid, bone-parented accessories often have no Armature modifier and can be skipped as expected. |

The script reads the original mesh before modifiers and writes a new text report inside the open Blender file. It checks one enabled, unmasked Armature modifier using vertex groups. A zero-weight assignment, an unrelated group, or a group named for a non-deforming bone cannot satisfy the check. It does not change the rig, select vertices, upload the model, or repair weights.

## Reproduce a result

On a disposable copy of a weighted mesh that reports OK, enter Edit Mode, select a single vertex and use **Remove from All Groups**. Return to Object Mode and run the script again. Expect one affected vertex. Restore its original bone assignment with a positive weight and rerun to confirm that it passes.

Verified with generated test meshes in Blender 4.3.2. In a 35-vertex hand mesh, vertex 34 had zero wrist weight and a positive weight on a non-deforming control bone. The checker flagged only vertex 34. Giving that vertex a positive wrist weight cleared the warning. If reporting a problem, include your Blender version, expected and actual results, and the type of rig.
