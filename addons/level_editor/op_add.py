import bpy
import mathutils
from .utils import VectorUtility


class MYADDON_OT_add_ico_sphere(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_ico_sphere"
    bl_label = "ICO球追加"
    bl_description = "ICO球のEmptyを追加します"

    def execute(self, context):
        empty = bpy.data.objects.new("ICO球", None)
        context.collection.objects.link(empty)

        empty.empty_display_type = 'SPHERE'
        empty.empty_display_size = 1.0
        empty.location = context.scene.cursor.location

        return {'FINISHED'}


class MYADDON_OT_add_cube(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_cube"
    bl_label = "Cube追加"
    bl_description = "Cubeを追加します"

    def execute(self, context):
        bpy.ops.mesh.primitive_cube_add(
            size=1.0,
            location=context.scene.cursor.location
        )

        cube = context.object
        cube.name = "Cube"

        return {'FINISHED'}


class MYADDON_OT_add_filename(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_filename"
    bl_label = "FileName追加"
    bl_description = "選択中のオブジェクトにfile_nameを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["file_name"] = ""

        return {'FINISHED'}


class MYADDON_OT_add_collider(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_collider"
    bl_label = "Collider追加"
    bl_description = "選択中のオブジェクトにColliderを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["collider"] = "BOX"
        context.object["collider_center"] = mathutils.Vector((0.0, 0.0, 0.0))
        context.object["collider_size"] = mathutils.Vector((2.0, 2.0, 2.0))

        return {'FINISHED'}


class MYADDON_OT_add_trigger_box(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_trigger_box"
    bl_label = "TriggerBox追加"
    bl_description = "選択中のオブジェクトにTriggerBoxを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["trigger"] = "BOX"
        context.object["trigger_name"] = "Trigger"
        context.object["trigger_center"] = mathutils.Vector((0.0, 0.0, 0.0))
        context.object["trigger_size"] = mathutils.Vector((2.0, 2.0, 2.0))

        return {'FINISHED'}


class MYADDON_OT_add_enemy_spawn_point(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_enemy_spawn_point"
    bl_label = "EnemySpawnPoint追加"
    bl_description = "選択中のオブジェクトにEnemySpawnPointを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["enemy_spawn"] = True
        context.object["enemy_type"] = "NormalEnemy"
        context.object["enemy_spawn_id"] = "EnemySpawn"
        context.object["enemy_spawn_delay"] = 0.0

        return {'FINISHED'}


class MYADDON_OT_add_camera_point(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_camera_point"
    bl_label = "CameraPoint追加"
    bl_description = "選択中のオブジェクトにCameraPointを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["camera_point"] = True
        context.object["camera_point_name"] = "CameraPoint"
        context.object["camera_target"] = mathutils.Vector((0.0, 0.0, 0.0))
        context.object["camera_move_time"] = 1.0

        return {'FINISHED'}


class MYADDON_OT_add_camera_fov_point(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_camera_fov_point"
    bl_label = "CameraFovPoint追加"
    bl_description = "選択中のオブジェクトにCameraFovPointを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["camera_fov_point"] = True
        context.object["camera_fov"] = 45.0
        context.object["camera_fov_time"] = 1.0

        return {'FINISHED'}


class MYADDON_OT_add_gimmick(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_gimmick"
    bl_label = "Gimmick追加"
    bl_description = "選択中のオブジェクトにGimmickを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["gimmick"] = "ROTATION"
        context.object["gimmick_speed"] = 1.0
        context.object["gimmick_range"] = mathutils.Vector((0.0, 0.0, 0.0))

        return {'FINISHED'}


class MYADDON_OT_add_patrol_route(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_patrol_route"
    bl_label = "PatrolRoute追加"
    bl_description = "選択中のオブジェクトに巡回ルートを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["patrol_route"] = True

        return {'FINISHED'}


class MYADDON_OT_add_patrol_waypoint(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_patrol_waypoint"
    bl_label = "巡回ポイントの作成"
    bl_description = "選択中のオブジェクトの子として巡回用のEmptyを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        parent_obj = context.object
        if parent_obj is None:
            self.report({'WARNING'}, "親となるオブジェクトが選択されていません")
            return {'CANCELLED'}

        # 新しいEmptyオブジェクトを作成
        waypoint = bpy.data.objects.new("Waypoint", None)
        context.collection.objects.link(waypoint)
        waypoint.parent = parent_obj
        
        # 3Dカーソル位置に配置
        waypoint.location = context.scene.cursor.location
        waypoint["waypoint"] = True

        # 作成したEmptyを選択・アクティブにする
        bpy.ops.object.select_all(action='DESELECT')
        waypoint.select_set(True)
        context.view_layer.objects.active = waypoint

        return {'FINISHED'}


class MYADDON_OT_add_terrain(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_terrain"
    bl_label = "Terrain追加"
    bl_description = "選択中のオブジェクトにTerrainを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["terrain"] = True
        context.object["terrain_file"] = "heightmap.png"
        context.object["terrain_width"] = 100.0
        context.object["terrain_height"] = 10.0

        return {'FINISHED'}


class MYADDON_OT_add_mesh_sync(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_mesh_sync"
    bl_label = "MeshSync追加"
    bl_description = "選択中のオブジェクトにMeshSyncを追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is None:
            self.report({'WARNING'}, "オブジェクトが選択されていません")
            return {'CANCELLED'}

        context.object["mesh_sync"] = True

        return {'FINISHED'}


class MYADDON_OT_create_terrain_mesh(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_create_terrain_mesh"
    bl_label = "地形（Terrain）オブジェクトの作成"
    bl_description = "スカルプト可能な細分化グリッドを作成し、Terrainプロパティを設定します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        cursor_loc = context.scene.cursor.location

        try:
            bpy.ops.mesh.primitive_grid_add(
                x_subdivisions=100,
                y_subdivisions=100,
                size=100.0,
                location=cursor_loc
            )
        except Exception as e:
            self.report({'ERROR'}, f"グリッド生成に失敗しました: {str(e)}")
            return {'CANCELLED'}

        grid_obj = context.view_layer.objects.active
        if grid_obj is None:
            self.report({'ERROR'}, "生成されたオブジェクトのアクティブ化に失敗しました")
            return {'CANCELLED'}

        grid_obj.name = "Terrain"

        grid_obj["terrain"] = True
        grid_obj["terrain_file"] = "Terrain_Stage.obj"
        grid_obj["terrain_width"] = 100.0
        grid_obj["terrain_height"] = 10.0

        try:
            grid_obj.vertex_groups.new(name="GrassGroup")
        except Exception as e:
            self.report({'WARNING'}, f"頂点グループの作成に失敗しました: {str(e)}")

        try:
            bpy.ops.object.mode_set(mode='SCULPT')
            self.report({'INFO'}, "Terrainオブジェクトを作成しました。スカルプトモードを開始します。")
        except Exception as e:
            self.report({'WARNING'}, f"スカルプトモードへの切り替えに失敗しました: {str(e)}")

        return {'FINISHED'}


class MYADDON_OT_add_uv_sphere(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_add_uv_sphere"
    bl_label = "UV球追加"
    bl_description = "UV球（Sphere）を追加します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        try:
            bpy.ops.mesh.primitive_uv_sphere_add()
            self.report({'INFO'}, "UV球を追加しました。")
        except Exception as e:
            self.report({'ERROR'}, f"UV球の追加に失敗しました: {str(e)}")
            return {'CANCELLED'}
        return {'FINISHED'}


class MYADDON_OT_start_grass_paint(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_start_grass_paint"
    bl_label = "草をマウスで植える（ペイント開始）"
    bl_description = "ウェイトペイントモードを開始し、草を植えたい場所をマウスで塗ります"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, "メッシュオブジェクトが選択されていません")
            return {'CANCELLED'}

        group_name = "GrassGroup"
        vg = obj.vertex_groups.get(group_name)
        if vg is None:
            vg = obj.vertex_groups.new(name=group_name)

        obj.vertex_groups.active = vg

        try:
            bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
            self.report({'INFO'}, "草ペイントを開始します。マウスで草を生やす場所を塗ってください（赤＝草が密になる）")
        except Exception as e:
            self.report({'ERROR'}, f"ウェイトペイントモードへの切り替えに失敗しました: {str(e)}")
            return {'CANCELLED'}

        return {'FINISHED'}


def get_or_create_grass_mesh():
    mesh_name = "GrassPreviewMesh"
    mesh = bpy.data.meshes.get(mesh_name)
    if mesh is not None:
        return mesh

    # 十字に交差した2枚の細長い板（ゲーム用草モデルの定番）
    verts = [
        (-0.2, 0.0, 0.0), (0.2, 0.0, 0.0), (-0.2, 0.0, 1.2), (0.2, 0.0, 1.2),
        (0.0, -0.2, 0.0), (0.0, 0.2, 0.0), (0.0, -0.2, 1.2), (0.0, 0.2, 1.2)
    ]
    faces = [
        (0, 1, 3, 2),
        (4, 5, 7, 6)
    ]

    mesh = bpy.data.meshes.new(mesh_name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    return mesh


class MYADDON_OT_generate_grass_preview(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_generate_grass_preview"
    bl_label = "草のプレビューを表示"
    bl_description = "塗られたウェイト位置に十字クロスの簡易草オブジェクトを生成して配置します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, "地形オブジェクトが選択されていません")
            return {'CANCELLED'}

        vg = obj.vertex_groups.get("GrassGroup")
        if vg is None:
            self.report({'WARNING'}, "草のペイントデータ（GrassGroup）が見つかりません。まずペイントしてください。")
            return {'CANCELLED'}

        original_mode = obj.mode
        if original_mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')

        col_name = "GrassPreview"
        preview_col = context.scene.collection.children.get(col_name)
        
        if preview_col is not None:
            for p_obj in list(preview_col.objects):
                bpy.data.objects.remove(p_obj, do_unlink=True)
        else:
            preview_col = bpy.data.collections.new(col_name)
            context.scene.collection.children.link(preview_col)

        mat_name = "GrassPreviewMaterial"
        mat = bpy.data.materials.get(mat_name)
        if mat is None:
            mat = bpy.data.materials.new(name=mat_name)
            mat.use_nodes = True
            bsdf = mat.node_tree.nodes.get("Principled BSDF")
            if bsdf is not None:
                bsdf.inputs['Base Color'].default_value = (0.1, 0.8, 0.1, 1.0)

        # 草メッシュを取得
        grass_mesh = get_or_create_grass_mesh()

        matrix_world = obj.matrix_world
        mesh = obj.data
        step = 3
        import random
        random.seed(42)
        
        created_count = 0
        for i in range(0, len(mesh.vertices), step):
            v = mesh.vertices[i]
            
            in_group = False
            weight = 0.0
            for g in v.groups:
                if g.group == vg.index:
                    in_group = True
                    weight = g.weight
            
            if in_group:
                if weight >= 0.1:
                    if random.random() < weight:
                        world_pos = matrix_world @ v.co
                        
                        # 十字草オブジェクトを作成
                        grass_obj = bpy.data.objects.new("GrassCone", grass_mesh)
                        grass_obj.location = world_pos
                        
                        # ランダムにZ軸（上向き軸）まわりを回転させてばらつきを表現
                        grass_obj.rotation_euler.z = random.uniform(0.0, 6.28)
                        
                        # ランダムにスケール（高さ）をばらつかせる
                        scale_factor = random.uniform(0.8, 1.3)
                        grass_obj.scale = (scale_factor, scale_factor, scale_factor)
                        
                        # マテリアル適用
                        grass_obj.data.materials.append(mat)
                        
                        # 簡易変形モディファイア（曲げ）を追加して風揺れを表現
                        try:
                            mod = grass_obj.modifiers.new(name="WindSway", type='SIMPLE_DEFORM')
                            mod.deform_method = 'BEND'
                            mod.deform_axis = 'X'
                            
                            # 角度（angle）にサイン波ドライバを追加
                            driver_fcurve = mod.driver_add("angle")
                            driver = driver_fcurve.driver
                            driver.type = 'SCRIPTED'
                            
                            # 各々の草にランダムな揺れの速さ、揺れのズレ（位相）、揺れの強さを適用
                            speed = random.uniform(0.05, 0.08)
                            offset = random.uniform(0.0, 6.28)
                            amplitude = random.uniform(0.1, 0.18)
                            
                            driver.expression = f"sin(frame * {speed:.4f} + {offset:.4f}) * {amplitude:.4f}"
                        except Exception as e:
                            pass

                        # コレクションに追加（マスターコレクションへは自動追加されないためunlink不要）
                        preview_col.objects.link(grass_obj)
                        created_count += 1

        context.view_layer.objects.active = obj
        if original_mode != 'OBJECT':
            bpy.ops.object.mode_set(mode=original_mode)

        self.report({'INFO'}, f"草プレビューを {created_count} 本生成しました")
        return {'FINISHED'}


class MYADDON_OT_clear_grass_preview(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_clear_grass_preview"
    bl_label = "プレビュー消去"
    bl_description = "草のプレビューオブジェクトとコレクションを一括削除します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        col_name = "GrassPreview"
        preview_col = context.scene.collection.children.get(col_name)
        
        if preview_col is None:
            self.report({'INFO'}, "消去するプレビューが見つかりません")
            return {'FINISHED'}

        original_obj = context.active_object
        original_mode = None
        if original_obj is not None:
            original_mode = original_obj.mode
            if original_mode != 'OBJECT':
                bpy.ops.object.mode_set(mode='OBJECT')

        for p_obj in list(preview_col.objects):
            bpy.data.objects.remove(p_obj, do_unlink=True)

        bpy.data.collections.remove(preview_col)

        if original_obj is not None and original_mode is not None:
            context.view_layer.objects.active = original_obj
            if original_mode != 'OBJECT':
                bpy.ops.object.mode_set(mode=original_mode)

        self.report({'INFO'}, "草プレビューを消去しました")
        return {'FINISHED'}


class MYADDON_OT_create_animated_character(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_create_animated_character"
    bl_label = "走るキャラクターの追加"
    bl_description = "画像そっくりのTポーズSDキャラを自動モデリングし、ボーンを入れて走るアニメーションを適用します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        active_obj = context.active_object
        if active_obj is not None:
            if active_obj.mode != 'OBJECT':
                bpy.ops.object.mode_set(mode='OBJECT')

        cursor_loc = context.scene.cursor.location

        try:
            # --- 1. 頭部 (Head) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 1.45))
            head_obj = context.active_object
            head_obj.name = "Char_Head"
            
            bev = head_obj.modifiers.new(name="Bevel", type='BEVEL')
            bev.width = 0.12
            bev.segments = 2
            
            tap = head_obj.modifiers.new(name="Taper", type='SIMPLE_DEFORM')
            tap.deform_method = 'TAPER'
            tap.deform_axis = 'Z'
            tap.factor = -0.3
            
            head_obj.scale = (0.75, 0.7, 0.65)
            bpy.ops.object.modifier_apply(modifier="Bevel")
            bpy.ops.object.modifier_apply(modifier="Taper")
            bpy.ops.object.transform_apply(scale=True)
            
            # --- 2. 胴体 (Torso) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.85))
            body_obj = context.active_object
            body_obj.name = "Char_Body"
            
            bev = body_obj.modifiers.new(name="Bevel", type='BEVEL')
            bev.width = 0.06
            
            tap = body_obj.modifiers.new(name="Taper", type='SIMPLE_DEFORM')
            tap.deform_method = 'TAPER'
            tap.deform_axis = 'Z'
            tap.factor = -0.2
            
            body_obj.scale = (0.35, 0.3, 0.5)
            bpy.ops.object.modifier_apply(modifier="Bevel")
            bpy.ops.object.modifier_apply(modifier="Taper")
            bpy.ops.object.transform_apply(scale=True)
            
            # --- 3. 左腕 (Arm L) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.28, 0, 1.1))
            arm_l_1 = context.active_object
            arm_l_1.name = "Char_Arm_L1"
            arm_l_1.scale = (0.2, 0.13, 0.13)
            bpy.ops.object.transform_apply(scale=True)
            
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.52, 0, 1.1))
            arm_l_2 = context.active_object
            arm_l_2.name = "Char_Arm_L2"
            tap = arm_l_2.modifiers.new(name="Taper", type='SIMPLE_DEFORM')
            tap.deform_method = 'TAPER'
            tap.deform_axis = 'X'
            tap.factor = -0.2
            arm_l_2.scale = (0.28, 0.11, 0.11)
            bpy.ops.object.modifier_apply(modifier="Taper")
            bpy.ops.object.transform_apply(scale=True)
            
            # --- 4. 右腕 (Arm R) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.28, 0, 1.1))
            arm_r_1 = context.active_object
            arm_r_1.name = "Char_Arm_R1"
            arm_r_1.scale = (0.2, 0.13, 0.13)
            bpy.ops.object.transform_apply(scale=True)
            
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.52, 0, 1.1))
            arm_r_2 = context.active_object
            arm_r_2.name = "Char_Arm_R2"
            tap = arm_r_2.modifiers.new(name="Taper", type='SIMPLE_DEFORM')
            tap.deform_method = 'TAPER'
            tap.deform_axis = 'X'
            tap.factor = 0.2
            arm_r_2.scale = (0.28, 0.11, 0.11)
            bpy.ops.object.modifier_apply(modifier="Taper")
            bpy.ops.object.transform_apply(scale=True)
            
            # --- 5. 左脚 (Leg L) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.15, 0, 0.45))
            leg_l_1 = context.active_object
            leg_l_1.name = "Char_Leg_L1"
            leg_l_1.scale = (0.13, 0.13, 0.28)
            bpy.ops.object.transform_apply(scale=True)
            
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.15, 0, 0.18))
            leg_l_2 = context.active_object
            leg_l_2.name = "Char_Leg_L2"
            leg_l_2.scale = (0.11, 0.11, 0.25)
            bpy.ops.object.transform_apply(scale=True)
            
            # --- 6. 右脚 (Leg R) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.15, 0, 0.45))
            leg_r_1 = context.active_object
            leg_r_1.name = "Char_Leg_R1"
            leg_r_1.scale = (0.13, 0.13, 0.28)
            bpy.ops.object.transform_apply(scale=True)
            
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.15, 0, 0.18))
            leg_r_2 = context.active_object
            leg_r_2.name = "Char_Leg_R2"
            leg_r_2.scale = (0.11, 0.11, 0.25)
            bpy.ops.object.transform_apply(scale=True)
            
            # --- 7. 足先 (Feet) ---
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.15, -0.05, 0.05))
            foot_l = context.active_object
            foot_l.name = "Char_Foot_L"
            foot_l.scale = (0.13, 0.22, 0.1)
            bpy.ops.object.transform_apply(scale=True)
            
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.15, -0.05, 0.05))
            foot_r = context.active_object
            foot_r.name = "Char_Foot_R"
            foot_r.scale = (0.13, 0.22, 0.1)
            bpy.ops.object.transform_apply(scale=True)

            bpy.ops.object.select_all(action='DESELECT')
            
            head_obj.select_set(True)
            body_obj.select_set(True)
            arm_l_1.select_set(True)
            arm_l_2.select_set(True)
            arm_r_1.select_set(True)
            arm_r_2.select_set(True)
            leg_l_1.select_set(True)
            leg_l_2.select_set(True)
            leg_r_1.select_set(True)
            leg_r_2.select_set(True)
            foot_l.select_set(True)
            foot_r.select_set(True)
            
            context.view_layer.objects.active = body_obj
            bpy.ops.object.join()
            
            char_mesh = body_obj
            char_mesh.name = "PlayerModel"
            
            char_mesh.location = cursor_loc
            bpy.ops.object.transform_apply(location=True)

            arm_data = bpy.data.armatures.new("ChibiArmatureData")
            rig_obj = bpy.data.objects.new("PlayerRig", arm_data)
            context.scene.collection.objects.link(rig_obj)
            
            context.view_layer.objects.active = rig_obj
            bpy.ops.object.mode_set(mode='EDIT')
            
            spine = arm_data.edit_bones.new("Spine")
            spine.head = (0.0, 0.0, 0.6)
            spine.tail = (0.0, 0.0, 1.2)
            
            head = arm_data.edit_bones.new("Head")
            head.head = (0.0, 0.0, 1.2)
            head.tail = (0.0, 0.0, 1.8)
            head.parent = spine
            
            arm_l_bone = arm_data.edit_bones.new("Arm_L")
            arm_l_bone.head = (0.1, 0.0, 1.1)
            arm_l_bone.tail = (0.7, 0.0, 1.1)
            arm_l_bone.parent = spine
            
            arm_r_bone = arm_data.edit_bones.new("Arm_R")
            arm_r_bone.head = (-0.1, 0.0, 1.1)
            arm_r_bone.tail = (-0.7, 0.0, 1.1)
            arm_r_bone.parent = spine
            
            leg_l_bone = arm_data.edit_bones.new("Leg_L")
            leg_l_bone.head = (0.15, 0.0, 0.6)
            leg_l_bone.tail = (0.15, 0.0, 0.0)
            
            leg_r_bone = arm_data.edit_bones.new("Leg_R")
            leg_r_bone.head = (-0.15, 0.0, 0.6)
            leg_r_bone.tail = (-0.15, 0.0, 0.0)
            
            bpy.ops.object.mode_set(mode='OBJECT')
            
            rig_obj.location = cursor_loc
            bpy.ops.object.transform_apply(location=True)

            bpy.ops.object.select_all(action='DESELECT')
            char_mesh.select_set(True)
            rig_obj.select_set(True)
            context.view_layer.objects.active = rig_obj
            
            bpy.ops.object.parent_set(type='ARMATURE_AUTO')

            if rig_obj.animation_data is None:
                rig_obj.animation_data_create()
                
            action = bpy.data.actions.new("Player_Run")
            rig_obj.animation_data.action = action
            
            for pb in rig_obj.pose.bones:
                pb.rotation_mode = 'XYZ'
                
            import math
            rad30 = math.radians(30)
            rad45 = math.radians(45)
            
            keyframes = [
                ("Leg_L", 'X', 0, -rad30),
                ("Leg_R", 'X', 0, rad30),
                ("Arm_L", 'X', 0, rad45),
                ("Arm_R", 'X', 0, -rad30),
                ("Spine", 'X', 0, math.radians(10)),
                
                ("Leg_L", 'X', 6, 0.0),
                ("Leg_R", 'X', 6, 0.0),
                ("Arm_L", 'X', 6, 0.0),
                ("Arm_R", 'X', 6, 0.0),
                
                ("Leg_L", 'X', 12, rad30),
                ("Leg_R", 'X', 12, -rad30),
                ("Arm_L", 'X', 12, -rad30),
                ("Arm_R", 'X', 12, rad45),
                ("Spine", 'X', 12, math.radians(10)),
                
                ("Leg_L", 'X', 18, 0.0),
                ("Leg_R", 'X', 18, 0.0),
                ("Arm_L", 'X', 18, 0.0),
                ("Arm_R", 'X', 18, 0.0),
                
                ("Leg_L", 'X', 24, -rad30),
                ("Leg_R", 'X', 24, rad30),
                ("Arm_L", 'X', 24, rad45),
                ("Arm_R", 'X', 24, -rad30),
                ("Spine", 'X', 24, math.radians(10))
            ]
            
            for bone_name, axis, frame, val in keyframes:
                pb = rig_obj.pose.bones.get(bone_name)
                if pb is not None:
                    axis_idx = 0
                    if axis == 'Y':
                        axis_idx = 1
                    elif axis == 'Z':
                        axis_idx = 2
                    
                    pb.rotation_euler[axis_idx] = val
                    pb.keyframe_insert(data_path="rotation_euler", index=axis_idx, frame=frame)
            
            for frame, val in [(0, 0.85), (6, 0.95), (12, 0.85), (18, 0.95), (24, 0.85)]:
                pb = rig_obj.pose.bones.get("Spine")
                if pb is not None:
                    pb.location[2] = val - 0.85
                    pb.keyframe_insert(data_path="location", index=2, frame=frame)
            
            context.scene.frame_end = 24
            
            bpy.ops.object.select_all(action='DESELECT')
            rig_obj.select_set(True)
            context.view_layer.objects.active = rig_obj
            
            self.report({'INFO'}, "走るアニメーション付きローポリキャラクターを追加しました！スペースキーで走ります。")
            
        except Exception as e:
            self.report({'ERROR'}, f"キャラクターの追加に失敗しました: {str(e)}")
            return {'CANCELLED'}

        return {'FINISHED'}


class MYADDON_OT_control_character(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_control_character"
    bl_label = "キャラクターをキーボードで動かす"
    bl_description = "WASDキーや矢印キーでキャラクターを動かします。ESCキーで終了します。"
    
    _timer = None
    
    forward = False
    backward = False
    left = False
    right = False

    def modal(self, context, event):
        rig = context.active_object
        if rig is None or rig.type != 'ARMATURE' or "Spine" not in rig.data.bones:
            self.report({'WARNING'}, "操作対象のアーマチュア（Spineボーンを保持）が選択されていません")
            return self.cancel(context)

        if event.type == 'W' or event.type == 'UP_ARROW':
            if event.value == 'PRESS':
                self.forward = True
            elif event.value == 'RELEASE':
                self.forward = False
        elif event.type == 'S' or event.type == 'DOWN_ARROW':
            if event.value == 'PRESS':
                self.backward = True
            elif event.value == 'RELEASE':
                self.backward = False
        elif event.type == 'A' or event.type == 'LEFT_ARROW':
            if event.value == 'PRESS':
                self.left = True
            elif event.value == 'RELEASE':
                self.left = False
        elif event.type == 'D' or event.type == 'RIGHT_ARROW':
            if event.value == 'PRESS':
                self.right = True
            elif event.value == 'RELEASE':
                self.right = False
        elif event.type == 'ESC':
            return self.cancel(context)

        if event.type == 'TIMER':
            is_moving = False
            if self.forward:
                is_moving = True
            elif self.backward:
                is_moving = True
            elif self.left:
                is_moving = True
            elif self.right:
                is_moving = True

            if is_moving:
                if not context.screen.is_animation_playing:
                    bpy.ops.screen.animation_play()

                if self.left:
                    rig.rotation_euler[2] += 0.05
                if self.right:
                    rig.rotation_euler[2] -= 0.05

                import math
                angle = rig.rotation_euler[2]
                dx = -math.sin(angle) * 0.08
                dy = math.cos(angle) * 0.08

                if self.forward:
                    rig.location[0] += dx
                    rig.location[1] += dy
                if self.backward:
                    rig.location[0] -= dx
                    rig.location[1] -= dy
            else:
                if context.screen.is_animation_playing:
                    bpy.ops.screen.animation_cancel(restore_frame=False)

        return {'RUNNING_MODAL'}

    def execute(self, context):
        rig = context.active_object
        if rig is None or rig.type != 'ARMATURE' or "Spine" not in rig.data.bones:
            self.report({'WARNING'}, "Spineボーンを持つアーマチュアを選択した状態で実行してください。")
            return {'CANCELLED'}

        wm = context.window_manager
        self._timer = wm.event_timer_add(0.016, window=context.window)
        wm.modal_handler_add(self)
        
        self.report({'INFO'}, "WASD/矢印キーでキャラクターの操作を開始しました。ESCキーで終了します。")
        return {'RUNNING_MODAL'}

    def cancel(self, context):
        if context.screen.is_animation_playing:
            bpy.ops.screen.animation_cancel(restore_frame=False)

        if self._timer is not None:
            wm = context.window_manager
            wm.event_timer_remove(self._timer)

        self.report({'INFO'}, "キャラクターの操作を終了しました。")
        return {'CANCELLED'}


class MYADDON_OT_create_robot_character(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_create_robot_character"
    bl_label = "工業用メカロボットの追加"
    bl_description = "分割装甲と油圧機構を持つメカを作成し、ボーンとループ歩行アニメーションを設定します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        active_obj = context.active_object
        if active_obj is not None:
            if active_obj.mode != 'OBJECT':
                bpy.ops.object.mode_set(mode='OBJECT')

        cursor_loc = context.scene.cursor.location.copy()

        try:
            parts = []

            def get_material(name, color, metallic, roughness):
                material = bpy.data.materials.get(name)
                if material is None:
                    material = bpy.data.materials.new(name=name)
                material.diffuse_color = color
                material.metallic = metallic
                material.roughness = roughness
                return material

            armor_material = get_material(
                "IW_Armor_Ivory",
                (0.42, 0.46, 0.48, 1.0),
                0.72,
                0.28
            )
            edge_material = get_material(
                "IW_Armor_Dark",
                (0.055, 0.065, 0.075, 1.0),
                0.88,
                0.2
            )
            joint_material = get_material(
                "IW_Joint_Steel",
                (0.13, 0.15, 0.17, 1.0),
                0.95,
                0.16
            )
            accent_material = get_material(
                "IW_Visor_Cyan",
                (0.02, 0.32, 0.42, 1.0),
                0.45,
                0.12
            )

            def to_world(local_location):
                return (
                    cursor_loc.x + local_location[0],
                    cursor_loc.y + local_location[1],
                    cursor_loc.z + local_location[2]
                )

            def set_material(obj, material):
                if obj.data is not None:
                    if len(obj.data.materials) == 0:
                        obj.data.materials.append(material)
                    else:
                        obj.data.materials[0] = material

            def remember_part(obj, bone_name):
                parts.append((obj, bone_name))
                return obj

            def add_box(name, location, dimensions, rotation, material, bone_name, bevel_width):
                bpy.ops.mesh.primitive_cube_add(
                    size=1.0,
                    location=to_world(location),
                    rotation=rotation
                )
                obj = context.active_object
                obj.name = name
                obj.dimensions = dimensions
                bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
                if bevel_width > 0.0:
                    bevel = obj.modifiers.new(name="EdgeBevel", type='BEVEL')
                    bevel.width = bevel_width
                    bevel.segments = 2
                set_material(obj, material)
                return remember_part(obj, bone_name)

            def add_joint(name, location, dimensions, material, bone_name):
                bpy.ops.mesh.primitive_ico_sphere_add(
                    subdivisions=2,
                    radius=1.0,
                    location=to_world(location)
                )
                obj = context.active_object
                obj.name = name
                obj.scale = dimensions
                bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
                for polygon in obj.data.polygons:
                    polygon.use_smooth = True
                set_material(obj, material)
                return remember_part(obj, bone_name)

            def add_strut(name, start, end, radius, material, bone_name, vertices):
                start_vector = mathutils.Vector(to_world(start))
                end_vector = mathutils.Vector(to_world(end))
                direction = end_vector - start_vector
                length = direction.length
                midpoint = (start_vector + end_vector) * 0.5
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=vertices,
                    radius=radius,
                    depth=length,
                    location=midpoint
                )
                obj = context.active_object
                obj.name = name
                obj.rotation_mode = 'QUATERNION'
                obj.rotation_quaternion = direction.to_track_quat('Z', 'Y')
                bevel = obj.modifiers.new(name="EdgeBevel", type='BEVEL')
                bevel.width = radius * 0.16
                bevel.segments = 2
                set_material(obj, material)
                return remember_part(obj, bone_name)

            def add_tube(name, points, radius, material, bone_name):
                curve_data = bpy.data.curves.new(name + "Data", type='CURVE')
                curve_data.dimensions = '3D'
                curve_data.resolution_u = 2
                curve_data.bevel_depth = radius
                curve_data.bevel_resolution = 2
                spline = curve_data.splines.new(type='BEZIER')
                spline.bezier_points.add(len(points) - 1)
                point_index = 0
                for point in points:
                    bezier_point = spline.bezier_points[point_index]
                    bezier_point.co = point
                    bezier_point.handle_left_type = 'AUTO'
                    bezier_point.handle_right_type = 'AUTO'
                    point_index += 1
                obj = bpy.data.objects.new(name, curve_data)
                context.collection.objects.link(obj)
                obj.location = cursor_loc
                set_material(obj, material)
                return remember_part(obj, bone_name)

            # 歩行用の階層リグ。装甲は変形させず、各ボーンへ剛体として固定する。
            armature_data = bpy.data.armatures.new("IndustrialWalkerArmatureData")
            rig_obj = bpy.data.objects.new("IndustrialWalkerRig", armature_data)
            context.collection.objects.link(rig_obj)
            rig_obj.location = cursor_loc
            rig_obj.show_in_front = True
            rig_obj.data.display_type = 'BBONE'
            rig_obj["type"] = "IndustrialWalkerRobot"
            rig_obj["animation"] = "Walk"
            rig_obj["walk_cycle_frames"] = 32

            context.view_layer.objects.active = rig_obj
            rig_obj.select_set(True)
            bpy.ops.object.mode_set(mode='EDIT')

            root = armature_data.edit_bones.new("Root")
            root.head = (0.0, 0.0, 0.0)
            root.tail = (0.0, 0.0, 0.35)

            pelvis = armature_data.edit_bones.new("Pelvis")
            pelvis.head = (0.0, 0.0, 1.78)
            pelvis.tail = (0.0, 0.0, 2.18)
            pelvis.parent = root

            spine = armature_data.edit_bones.new("Spine")
            spine.head = (0.0, 0.0, 2.08)
            spine.tail = (0.0, 0.0, 2.72)
            spine.parent = pelvis

            chest = armature_data.edit_bones.new("Chest")
            chest.head = (0.0, 0.0, 2.58)
            chest.tail = (0.0, 0.0, 3.2)
            chest.parent = spine

            neck = armature_data.edit_bones.new("Neck")
            neck.head = (0.0, 0.0, 3.15)
            neck.tail = (0.0, 0.0, 3.4)
            neck.parent = chest

            head = armature_data.edit_bones.new("Head")
            head.head = (0.0, 0.0, 3.35)
            head.tail = (0.0, 0.0, 3.95)
            head.parent = neck

            for side_value in (1.0, -1.0):
                side_name = "L"
                if side_value < 0.0:
                    side_name = "R"

                upper_arm = armature_data.edit_bones.new("UpperArm." + side_name)
                upper_arm.head = (0.5 * side_value, 0.0, 3.05)
                upper_arm.tail = (0.8 * side_value, 0.0, 2.56)
                upper_arm.parent = chest

                forearm = armature_data.edit_bones.new("Forearm." + side_name)
                forearm.head = upper_arm.tail
                forearm.tail = (0.83 * side_value, 0.0, 1.92)
                forearm.parent = upper_arm

                hand = armature_data.edit_bones.new("Hand." + side_name)
                hand.head = forearm.tail
                hand.tail = (0.83 * side_value, -0.02, 1.58)
                hand.parent = forearm

                thigh = armature_data.edit_bones.new("Thigh." + side_name)
                thigh.head = (0.3 * side_value, 0.0, 2.02)
                thigh.tail = (0.32 * side_value, 0.0, 1.22)
                thigh.parent = pelvis

                shin = armature_data.edit_bones.new("Shin." + side_name)
                shin.head = thigh.tail
                shin.tail = (0.32 * side_value, 0.0, 0.42)
                shin.parent = thigh

                foot = armature_data.edit_bones.new("Foot." + side_name)
                foot.head = shin.tail
                foot.tail = (0.32 * side_value, -0.5, 0.18)
                foot.parent = shin

            bpy.ops.object.mode_set(mode='OBJECT')

            # 胴体と腰部。
            add_box("IW_PelvisCore", (0.0, 0.03, 2.02), (0.7, 0.43, 0.34), (0.0, 0.0, 0.0), edge_material, "Pelvis", 0.07)
            add_box("IW_PelvisFront", (0.0, -0.22, 2.04), (0.42, 0.16, 0.28), (0.0, 0.0, 0.0), armor_material, "Pelvis", 0.045)
            add_box("IW_WaistRing", (0.0, 0.0, 2.27), (0.56, 0.36, 0.16), (0.0, 0.0, 0.0), joint_material, "Spine", 0.045)
            add_box("IW_AbdomenLower", (0.0, -0.03, 2.42), (0.5, 0.34, 0.17), (0.0, 0.0, 0.0), edge_material, "Spine", 0.04)
            add_box("IW_AbdomenMiddle", (0.0, -0.04, 2.56), (0.56, 0.36, 0.16), (0.0, 0.0, 0.0), edge_material, "Spine", 0.04)
            add_box("IW_AbdomenUpper", (0.0, -0.05, 2.7), (0.64, 0.38, 0.16), (0.0, 0.0, 0.0), joint_material, "Spine", 0.04)
            add_box("IW_ChestCore", (0.0, 0.02, 2.94), (0.92, 0.52, 0.62), (0.0, 0.0, 0.0), edge_material, "Chest", 0.085)
            add_box("IW_ChestPlateL", (0.25, -0.27, 3.0), (0.46, 0.18, 0.45), (0.02, -0.08, -0.1), armor_material, "Chest", 0.055)
            add_box("IW_ChestPlateR", (-0.25, -0.27, 3.0), (0.46, 0.18, 0.45), (0.02, 0.08, 0.1), armor_material, "Chest", 0.055)
            add_box("IW_Sternum", (0.0, -0.39, 2.91), (0.2, 0.13, 0.52), (0.0, 0.0, 0.0), joint_material, "Chest", 0.035)
            add_box("IW_BackPack", (0.0, 0.36, 2.95), (0.68, 0.3, 0.62), (0.0, 0.0, 0.0), edge_material, "Chest", 0.065)
            add_box("IW_BackVentL", (0.23, 0.55, 2.9), (0.18, 0.12, 0.38), (0.0, 0.0, 0.0), joint_material, "Chest", 0.025)
            add_box("IW_BackVentR", (-0.23, 0.55, 2.9), (0.18, 0.12, 0.38), (0.0, 0.0, 0.0), joint_material, "Chest", 0.025)
            add_strut("IW_NeckJoint", (0.0, 0.0, 3.17), (0.0, 0.0, 3.41), 0.13, joint_material, "Neck", 16)

            # 参考画像の背面U字配管と首回りのケーブル。
            add_tube("IW_BackPipeL", [(0.25, 0.42, 2.8), (0.38, 0.47, 3.35), (0.3, 0.39, 3.9), (0.15, 0.3, 3.58)], 0.055, armor_material, "Chest")
            add_tube("IW_BackPipeR", [(-0.25, 0.42, 2.8), (-0.38, 0.47, 3.35), (-0.3, 0.39, 3.9), (-0.15, 0.3, 3.58)], 0.055, armor_material, "Chest")
            add_tube("IW_NeckCableL", [(0.18, 0.28, 3.14), (0.28, 0.18, 3.34), (0.22, 0.05, 3.48)], 0.035, joint_material, "Neck")
            add_tube("IW_NeckCableR", [(-0.18, 0.28, 3.14), (-0.28, 0.18, 3.34), (-0.22, 0.05, 3.48)], 0.035, joint_material, "Neck")

            # ヘルメット、バイザー、顎部センサー。
            add_joint("IW_Helmet", (0.0, 0.0, 3.62), (0.41, 0.35, 0.46), armor_material, "Head")
            add_box("IW_FaceGuard", (0.0, -0.31, 3.58), (0.58, 0.16, 0.28), (-0.08, 0.0, 0.0), edge_material, "Head", 0.055)
            add_box("IW_Visor", (0.0, -0.405, 3.64), (0.44, 0.045, 0.075), (-0.08, 0.0, 0.0), accent_material, "Head", 0.018)
            add_box("IW_Jaw", (0.0, -0.24, 3.37), (0.4, 0.18, 0.16), (0.08, 0.0, 0.0), joint_material, "Head", 0.035)
            add_box("IW_Crest", (0.0, 0.0, 4.03), (0.13, 0.25, 0.28), (0.12, 0.0, 0.0), armor_material, "Head", 0.035)
            add_box("IW_HeadSensorL", (0.38, -0.02, 3.62), (0.13, 0.24, 0.24), (0.0, 0.0, 0.0), edge_material, "Head", 0.035)
            add_box("IW_HeadSensorR", (-0.38, -0.02, 3.62), (0.13, 0.24, 0.24), (0.0, 0.0, 0.0), edge_material, "Head", 0.035)

            # 左右対称の腕・脚。符号だけを変えて同じ密度で生成する。
            for side_value in (1.0, -1.0):
                side_name = "L"
                if side_value < 0.0:
                    side_name = "R"
                suffix = "_" + side_name
                upper_arm_bone = "UpperArm." + side_name
                forearm_bone = "Forearm." + side_name
                hand_bone = "Hand." + side_name
                thigh_bone = "Thigh." + side_name
                shin_bone = "Shin." + side_name
                foot_bone = "Foot." + side_name

                shoulder_rotation = (0.0, side_value * 0.14, side_value * 0.09)
                add_joint("IW_ShoulderJoint" + suffix, (0.54 * side_value, 0.0, 3.05), (0.2, 0.2, 0.2), joint_material, upper_arm_bone)
                add_box("IW_ShoulderArmor" + suffix, (0.72 * side_value, -0.01, 3.08), (0.48, 0.56, 0.36), shoulder_rotation, armor_material, upper_arm_bone, 0.075)
                add_box("IW_ShoulderCap" + suffix, (0.83 * side_value, -0.06, 3.2), (0.32, 0.46, 0.18), shoulder_rotation, edge_material, upper_arm_bone, 0.045)
                add_strut("IW_UpperArmStrut" + suffix, (0.65 * side_value, 0.0, 2.93), (0.8 * side_value, 0.0, 2.52), 0.075, joint_material, upper_arm_bone, 12)
                add_box("IW_UpperArmArmor" + suffix, (0.79 * side_value, -0.03, 2.69), (0.3, 0.34, 0.48), (0.0, 0.0, side_value * 0.04), armor_material, upper_arm_bone, 0.055)

                add_joint("IW_ElbowJoint" + suffix, (0.81 * side_value, 0.0, 2.46), (0.16, 0.18, 0.16), joint_material, forearm_bone)
                add_strut("IW_ElbowAxle" + suffix, (0.68 * side_value, 0.0, 2.46), (0.94 * side_value, 0.0, 2.46), 0.08, edge_material, forearm_bone, 16)
                add_box("IW_ElbowGuard" + suffix, (0.81 * side_value, -0.19, 2.44), (0.24, 0.18, 0.24), (0.0, 0.0, 0.0), armor_material, forearm_bone, 0.04)
                add_strut("IW_ForearmRailA" + suffix, (0.75 * side_value, 0.02, 2.37), (0.77 * side_value, 0.02, 1.91), 0.045, joint_material, forearm_bone, 10)
                add_strut("IW_ForearmRailB" + suffix, (0.87 * side_value, 0.02, 2.37), (0.89 * side_value, 0.02, 1.91), 0.045, joint_material, forearm_bone, 10)
                add_box("IW_ForearmArmor" + suffix, (0.82 * side_value, -0.08, 2.14), (0.29, 0.31, 0.46), (0.0, 0.0, 0.0), armor_material, forearm_bone, 0.05)
                add_tube("IW_ArmHose" + suffix, [(0.79 * side_value, 0.16, 2.42), (0.95 * side_value, 0.18, 2.2), (0.87 * side_value, 0.15, 1.94)], 0.028, joint_material, forearm_bone)

                add_joint("IW_Wrist" + suffix, (0.83 * side_value, 0.0, 1.86), (0.12, 0.12, 0.12), joint_material, hand_bone)
                add_box("IW_Palm" + suffix, (0.83 * side_value, -0.03, 1.7), (0.24, 0.18, 0.26), (0.0, 0.0, 0.0), edge_material, hand_bone, 0.04)
                for finger_index in range(3):
                    finger_offset = (finger_index - 1) * 0.075
                    finger_x = 0.83 * side_value + finger_offset
                    add_box("IW_Finger" + suffix + "_" + str(finger_index), (finger_x, -0.04, 1.51), (0.045, 0.08, 0.2), (0.08, 0.0, 0.0), joint_material, hand_bone, 0.015)

                add_joint("IW_HipJoint" + suffix, (0.3 * side_value, 0.0, 2.0), (0.2, 0.2, 0.2), joint_material, thigh_bone)
                add_box("IW_HipSkirt" + suffix, (0.41 * side_value, -0.02, 1.94), (0.34, 0.48, 0.34), (0.0, side_value * 0.08, side_value * 0.04), armor_material, thigh_bone, 0.06)
                add_strut("IW_ThighFrame" + suffix, (0.3 * side_value, 0.0, 1.91), (0.32 * side_value, 0.0, 1.24), 0.09, joint_material, thigh_bone, 12)
                add_box("IW_ThighArmor" + suffix, (0.32 * side_value, -0.12, 1.61), (0.4, 0.31, 0.62), (0.0, 0.0, 0.0), armor_material, thigh_bone, 0.065)
                add_box("IW_ThighSidePlate" + suffix, (0.5 * side_value, 0.02, 1.58), (0.17, 0.36, 0.46), (0.0, side_value * 0.08, 0.0), edge_material, thigh_bone, 0.04)

                add_joint("IW_KneeJoint" + suffix, (0.32 * side_value, 0.0, 1.21), (0.18, 0.2, 0.18), joint_material, shin_bone)
                add_strut("IW_KneeAxle" + suffix, (0.18 * side_value, 0.0, 1.21), (0.46 * side_value, 0.0, 1.21), 0.085, edge_material, shin_bone, 16)
                add_box("IW_KneeCap" + suffix, (0.32 * side_value, -0.22, 1.2), (0.29, 0.2, 0.3), (-0.08, 0.0, 0.0), armor_material, shin_bone, 0.045)
                add_strut("IW_ShinRailA" + suffix, (0.25 * side_value, 0.0, 1.1), (0.25 * side_value, 0.0, 0.46), 0.055, joint_material, shin_bone, 10)
                add_strut("IW_ShinRailB" + suffix, (0.39 * side_value, 0.0, 1.1), (0.39 * side_value, 0.0, 0.46), 0.055, joint_material, shin_bone, 10)
                add_box("IW_ShinArmor" + suffix, (0.32 * side_value, -0.12, 0.79), (0.34, 0.29, 0.55), (0.0, 0.0, 0.0), armor_material, shin_bone, 0.055)
                add_box("IW_CalfArmor" + suffix, (0.32 * side_value, 0.18, 0.79), (0.3, 0.24, 0.46), (0.0, 0.0, 0.0), edge_material, shin_bone, 0.045)
                add_strut("IW_PistonOuter" + suffix, (0.48 * side_value, 0.12, 1.05), (0.48 * side_value, 0.12, 0.73), 0.05, armor_material, shin_bone, 12)
                add_strut("IW_PistonInner" + suffix, (0.48 * side_value, 0.12, 0.73), (0.48 * side_value, 0.12, 0.44), 0.027, joint_material, shin_bone, 10)

                add_joint("IW_Ankle" + suffix, (0.32 * side_value, 0.0, 0.39), (0.14, 0.14, 0.14), joint_material, foot_bone)
                add_box("IW_Heel" + suffix, (0.32 * side_value, 0.13, 0.22), (0.34, 0.32, 0.23), (0.0, 0.0, 0.0), edge_material, foot_bone, 0.045)
                add_box("IW_Foot" + suffix, (0.32 * side_value, -0.22, 0.18), (0.37, 0.55, 0.2), (0.04, 0.0, 0.0), armor_material, foot_bone, 0.05)
                add_box("IW_Toe" + suffix, (0.32 * side_value, -0.52, 0.13), (0.3, 0.28, 0.13), (0.08, 0.0, 0.0), joint_material, foot_bone, 0.035)
                add_strut("IW_HeelStabilizer" + suffix, (0.32 * side_value, 0.23, 0.18), (0.32 * side_value, 0.31, 0.56), 0.035, joint_material, foot_bone, 10)

            # 各パーツを対応ボーンへ固定。自動ウェイトを使わないため装甲が潰れない。
            for obj, bone_name in parts:
                world_matrix = obj.matrix_world.copy()
                obj.parent = rig_obj
                obj.parent_type = 'BONE'
                obj.parent_bone = bone_name
                obj.matrix_world = world_matrix

            if rig_obj.animation_data is None:
                rig_obj.animation_data_create()
            action = bpy.data.actions.new("IndustrialWalker_Walk")
            rig_obj.animation_data.action = action

            for pose_bone in rig_obj.pose.bones:
                pose_bone.rotation_mode = 'XYZ'

            import math

            def set_rotation(bone_name, frame, x_angle, y_angle, z_angle):
                pose_bone = rig_obj.pose.bones.get(bone_name)
                if pose_bone is None:
                    return
                pose_bone.rotation_euler = (
                    math.radians(x_angle),
                    math.radians(y_angle),
                    math.radians(z_angle)
                )
                pose_bone.keyframe_insert(data_path="rotation_euler", frame=frame)

            walk_poses = [
                (1, -24.0, 14.0, 24.0, 38.0, 20.0, -20.0, -3.0),
                (9, 4.0, 42.0, -4.0, 12.0, 0.0, 0.0, 3.0),
                (17, 24.0, 38.0, -24.0, 14.0, -20.0, 20.0, -3.0),
                (25, -4.0, 12.0, 4.0, 42.0, 0.0, 0.0, 3.0),
                (33, -24.0, 14.0, 24.0, 38.0, 20.0, -20.0, -3.0)
            ]

            for frame, thigh_l, shin_l, thigh_r, shin_r, arm_l, arm_r, pelvis_twist in walk_poses:
                set_rotation("Thigh.L", frame, thigh_l, 0.0, 0.0)
                set_rotation("Shin.L", frame, shin_l, 0.0, 0.0)
                set_rotation("Foot.L", frame, -thigh_l * 0.35, 0.0, 0.0)
                set_rotation("Thigh.R", frame, thigh_r, 0.0, 0.0)
                set_rotation("Shin.R", frame, shin_r, 0.0, 0.0)
                set_rotation("Foot.R", frame, -thigh_r * 0.35, 0.0, 0.0)
                set_rotation("UpperArm.L", frame, arm_l, 0.0, -4.0)
                set_rotation("Forearm.L", frame, 12.0, 0.0, 0.0)
                set_rotation("UpperArm.R", frame, arm_r, 0.0, 4.0)
                set_rotation("Forearm.R", frame, 12.0, 0.0, 0.0)
                set_rotation("Pelvis", frame, 0.0, 0.0, pelvis_twist)
                set_rotation("Chest", frame, 4.0, 0.0, -pelvis_twist * 0.65)
                set_rotation("Head", frame, -2.0, 0.0, pelvis_twist * 0.2)

            pelvis_bone = rig_obj.pose.bones.get("Pelvis")
            bob_keys = [
                (1, 0.0),
                (5, 0.055),
                (9, -0.025),
                (13, 0.055),
                (17, 0.0),
                (21, 0.055),
                (25, -0.025),
                (29, 0.055),
                (33, 0.0)
            ]
            if pelvis_bone is not None:
                for frame, height_offset in bob_keys:
                    pelvis_bone.location = (0.0, 0.0, height_offset)
                    pelvis_bone.keyframe_insert(data_path="location", frame=frame)

            context.scene.frame_start = 1
            context.scene.frame_end = 33
            context.scene.frame_set(1)

            bpy.ops.object.select_all(action='DESELECT')
            rig_obj.select_set(True)
            context.view_layer.objects.active = rig_obj

            self.report({'INFO'}, "工業用メカを作成し、32フレームの歩行ループを設定しました。")

        except Exception as e:
            self.report({'ERROR'}, f"ロボットの追加に失敗しました: {str(e)}")
            return {'CANCELLED'}

        return {'FINISHED'}


class MYADDON_OT_rig_selected_mesh(bpy.types.Operator):
    bl_idname = "myaddon.myaddon_ot_rig_selected_mesh"
    bl_label = "選択メッシュにボーンを自動挿入して走らせる"
    bl_description = "選択したメッシュの高さや位置を自動解析し、ぴったり合うボーンを入れて走りアニメーションを設定します"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        mesh_obj = context.active_object
        if mesh_obj is None or mesh_obj.type != 'MESH':
            self.report({'WARNING'}, "メッシュオブジェクトを選択した状態で実行してください。")
            return {'CANCELLED'}

        if mesh_obj.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')

        # 既存の同名リグをシーン全体から完全に削除・クリーンアップする (重複や古いリグの残留による表示バグを防止)
        old_rig_name = mesh_obj.name + "_Rig"
        for obj in list(bpy.data.objects):
            if obj.name.startswith(old_rig_name):
                # 子オブジェクトの親子関係を解除
                for child in list(obj.children):
                    child.parent = None
                bpy.data.objects.remove(obj, do_unlink=True)

        # 既存のアーマチュア関係をクリーンリセット (過去の変形をクリアして元のTポーズをスキャンする)
        if mesh_obj.parent is not None and mesh_obj.parent.type == 'ARMATURE':
            mesh_obj.parent = None
        for mod in list(mesh_obj.modifiers):
            if mod.type == 'ARMATURE':
                mesh_obj.modifiers.remove(mod)

        # 頂点の【ローカル】座標系リストの取得！ (オブジェクトの移動・回転・縮尺の影響を完全に排除)
        verts = [v.co for v in mesh_obj.data.vertices]
        if not verts:
            self.report({'ERROR'}, "モデルの頂点データが取得できません。")
            return {'CANCELLED'}

        min_x = min(v.x for v in verts)
        max_x = max(v.x for v in verts)
        min_y = min(v.y for v in verts)
        max_y = max(v.y for v in verts)
        min_z = min(v.z for v in verts)
        max_z = max(v.z for v in verts)

        center_x = (min_x + max_x) / 2.0
        center_y = (min_y + max_y) / 2.0
        height = max_z - min_z
        width = max_x - min_x

        if height <= 0.01:
            self.report({'ERROR'}, "モデルの高さが小さすぎます。")
            return {'CANCELLED'}

        # --- 1. 頂点分布から実際の関節座標をスマート自動推測 ---
        # 腕のスキャン (X方向) - 胴体から十分に外側 (height * 0.12) にある頂点のみ
        arm_height_min = min_z + height * 0.5
        arm_height_max = min_z + height * 0.75
        arm_verts = [v for v in verts if arm_height_min <= v.z <= arm_height_max]
        
        left_arm_verts = [v for v in arm_verts if v.x > (center_x + height * 0.12)]
        if left_arm_verts:
            l_min_x = min(v.x for v in left_arm_verts)
            l_max_x = max(v.x for v in left_arm_verts)
            
            shoulder_x = l_min_x + (l_max_x - l_min_x) * 0.05
            wrist_x = l_min_x + (l_max_x - l_min_x) * 0.82
            elbow_x = (shoulder_x + wrist_x) / 2.0
            
            # リストが空でないか再確認して除算
            if len(left_arm_verts) > 0:
                arm_y = sum(v.y for v in left_arm_verts) / len(left_arm_verts)
                arm_z = sum(v.z for v in left_arm_verts) / len(left_arm_verts)
            else:
                arm_y = center_y
                arm_z = min_z + height * 0.62
        else:
            shoulder_x = center_x + height * 0.1
            wrist_x = center_x + height * 0.45
            elbow_x = (shoulder_x + wrist_x) / 2.0
            arm_y = center_y
            arm_z = min_z + height * 0.62

        # 脚のスキャン (Z方向) - 胴体の幅の内側 (height * 0.18) にある頂点のみ。下がった手先の誤検出を防ぐ！
        leg_height_max = min_z + height * 0.4
        leg_verts = [v for v in verts if v.z <= leg_height_max]
        
        left_leg_verts = [v for v in leg_verts if (center_x + height * 0.02) < v.x <= (center_x + height * 0.18)]
        if left_leg_verts:
            leg_min_z = min(v.z for v in left_leg_verts)
            leg_max_z = max(v.z for v in left_leg_verts)
            
            hip_z = leg_max_z - (leg_max_z - leg_min_z) * 0.1
            ankle_z = leg_min_z + (leg_max_z - leg_min_z) * 0.1
            knee_z = (hip_z + ankle_z) / 2.0
            
            # 左右の太さの中心X/Yを抽出
            upper_leg = [v for v in left_leg_verts if v.z > knee_z]
            if upper_leg:
                leg_x = sum(v.x for v in upper_leg) / len(upper_leg)
                leg_y = sum(v.y for v in upper_leg) / len(upper_leg)
            else:
                leg_x = center_x + height * 0.08
                leg_y = center_y
        else:
            hip_z = min_z + height * 0.35
            ankle_z = min_z + height * 0.06
            knee_z = (hip_z + ankle_z) / 2.0
            leg_x = center_x + height * 0.08
            leg_y = center_y

        try:
            # --- 2. アーマチュアオブジェクトの新規作成 ---
            arm_data = bpy.data.armatures.new(mesh_obj.name + "_ArmData")
            rig_obj = bpy.data.objects.new(mesh_obj.name + "_Rig", arm_data)
            context.scene.collection.objects.link(rig_obj)
            
            # 重要：アーマチュアの位置・回転・縮尺（トランスフォーム行列）をメッシュと完全に同期させる！
            # これにより、モデルに縮尺変更や位置ズレがあっても、骨格がおじさんに100%吸着します。
            rig_obj.matrix_world = mesh_obj.matrix_world.copy()
            
            context.view_layer.objects.active = rig_obj
            bpy.ops.object.mode_set(mode='EDIT')

            # --- 3. 推測座標に基づいた2関節ボーンの定義と接続 ---
            spine = arm_data.edit_bones.new("Spine")
            spine.head = (center_x, center_y, hip_z)
            spine.tail = (center_x, center_y, arm_z)
            
            head = arm_data.edit_bones.new("Head")
            head.head = (center_x, center_y, arm_z)
            head.tail = (center_x, center_y, max_z)
            head.parent = spine
            
            # 左腕 (UpperArm, Forearm)
            upper_arm_l = arm_data.edit_bones.new("UpperArm_L")
            upper_arm_l.head = (shoulder_x, arm_y, arm_z)
            upper_arm_l.tail = (elbow_x, arm_y, arm_z)
            upper_arm_l.parent = spine
            
            forearm_l = arm_data.edit_bones.new("Forearm_L")
            forearm_l.head = (elbow_x, arm_y, arm_z)
            forearm_l.tail = (wrist_x, arm_y, arm_z)
            forearm_l.parent = upper_arm_l
            
            # 右腕 (UpperArm, Forearm) - 対称化
            upper_arm_r = arm_data.edit_bones.new("UpperArm_R")
            upper_arm_r.head = (2.0 * center_x - shoulder_x, arm_y, arm_z)
            upper_arm_r.tail = (2.0 * center_x - elbow_x, arm_y, arm_z)
            upper_arm_r.parent = spine
            
            forearm_r = arm_data.edit_bones.new("Forearm_R")
            forearm_r.head = (2.0 * center_x - elbow_x, arm_y, arm_z)
            forearm_r.tail = (2.0 * center_x - wrist_x, arm_y, arm_z)
            forearm_r.parent = upper_arm_r
            
            # 左脚 (Thigh, Shin)
            thigh_l = arm_data.edit_bones.new("Thigh_L")
            thigh_l.head = (leg_x, leg_y, hip_z)
            thigh_l.tail = (leg_x, leg_y, knee_z)
            
            shin_l = arm_data.edit_bones.new("Shin_L")
            shin_l.head = (leg_x, leg_y, knee_z)
            shin_l.tail = (leg_x, leg_y, ankle_z)
            shin_l.parent = thigh_l
            
            # 右脚 (Thigh, Shin) - 対称化
            thigh_r = arm_data.edit_bones.new("Thigh_R")
            thigh_r.head = (2.0 * center_x - leg_x, leg_y, hip_z)
            thigh_r.tail = (2.0 * center_x - leg_x, leg_y, knee_z)
            
            shin_r = arm_data.edit_bones.new("Shin_R")
            shin_r.head = (2.0 * center_x - leg_x, leg_y, knee_z)
            shin_r.tail = (2.0 * center_x - leg_x, leg_y, ankle_z)
            shin_r.parent = thigh_r
            
            bpy.ops.object.mode_set(mode='OBJECT')

            # --- 4. 自動ウェイト親子付け ---
            bpy.ops.object.select_all(action='DESELECT')
            mesh_obj.select_set(True)
            rig_obj.select_set(True)
            context.view_layer.objects.active = rig_obj
            
            bpy.ops.object.parent_set(type='ARMATURE_AUTO')

            # --- 5. 腕を曲げた走りアニメーション設定 ---
            if rig_obj.animation_data is None:
                rig_obj.animation_data_create()
                
            action = bpy.data.actions.new("Custom_Run")
            rig_obj.animation_data.action = action
            
            for pb in rig_obj.pose.bones:
                pb.rotation_mode = 'XYZ'
                
            import math
            rad10 = math.radians(10)
            rad30 = math.radians(30)
            rad45 = math.radians(45)
            # 肘をしっかりと曲げた状態 (Z軸に90度回転)
            rad90 = math.radians(90)
            
            keyframes = [
                # Frame 0 (左脚後ろ、右脚前、左腕前、右腕後ろ、肘は90度曲げキープ)
                ("Thigh_L", 'X', 0, -rad30),
                ("Shin_L", 'X', 0, rad45),
                ("Thigh_R", 'X', 0, rad30),
                ("Shin_R", 'X', 0, 0.0),
                ("UpperArm_L", 'X', 0, rad45),
                ("Forearm_L", 'Z', 0, rad90),
                ("UpperArm_R", 'X', 0, -rad30),
                ("Forearm_R", 'Z', 0, rad90),
                ("Spine", 'X', 0, rad10),
                
                # Frame 6
                ("Thigh_L", 'X', 6, 0.0),
                ("Shin_L", 'X', 6, rad10),
                ("Thigh_R", 'X', 6, 0.0),
                ("Shin_R", 'X', 6, rad10),
                ("UpperArm_L", 'X', 6, 0.0),
                ("Forearm_L", 'Z', 6, rad90),
                ("UpperArm_R", 'X', 6, 0.0),
                ("Forearm_R", 'Z', 6, rad90),
                
                # Frame 12 (左脚前、右脚後ろ、左腕後ろ、右腕前)
                ("Thigh_L", 'X', 12, rad30),
                ("Shin_L", 'X', 12, 0.0),
                ("Thigh_R", 'X', 12, -rad30),
                ("Shin_R", 'X', 12, rad45),
                ("UpperArm_L", 'X', 12, -rad30),
                ("Forearm_L", 'Z', 12, rad90),
                ("UpperArm_R", 'X', 12, rad45),
                ("Forearm_R", 'Z', 12, rad90),
                ("Spine", 'X', 12, rad10),
                
                # Frame 18
                ("Thigh_L", 'X', 18, 0.0),
                ("Shin_L", 'X', 18, rad10),
                ("Thigh_R", 'X', 18, 0.0),
                ("Shin_R", 'X', 18, rad10),
                ("UpperArm_L", 'X', 18, 0.0),
                ("Forearm_L", 'Z', 18, rad90),
                ("UpperArm_R", 'X', 18, 0.0),
                ("Forearm_R", 'Z', 18, rad90),
                
                # Frame 24
                ("Thigh_L", 'X', 24, -rad30),
                ("Shin_L", 'X', 24, rad45),
                ("Thigh_R", 'X', 24, rad30),
                ("Shin_R", 'X', 24, 0.0),
                ("UpperArm_L", 'X', 24, rad45),
                ("Forearm_L", 'Z', 24, rad90),
                ("UpperArm_R", 'X', 24, -rad30),
                ("Forearm_R", 'Z', 24, rad90),
                ("Spine", 'X', 24, rad10)
            ]
            
            for bone_name, axis, frame, val in keyframes:
                pb = rig_obj.pose.bones.get(bone_name)
                if pb is not None:
                    axis_idx = 0
                    if axis == 'Y':
                        axis_idx = 1
                    elif axis == 'Z':
                        axis_idx = 2
                    
                    pb.rotation_euler[axis_idx] = val
                    pb.keyframe_insert(data_path="rotation_euler", index=axis_idx, frame=frame)
            
            # 高さ比例バウンド
            bound_offset = height * 0.05
            for frame, val_offset in [(0, 0.0), (6, bound_offset), (12, 0.0), (18, bound_offset), (24, 0.0)]:
                pb = rig_obj.pose.bones.get("Spine")
                if pb is not None:
                    pb.location[2] = val_offset
                    pb.keyframe_insert(data_path="location", index=2, frame=frame)
            
            context.scene.frame_end = 24
            
            bpy.ops.object.select_all(action='DESELECT')
            rig_obj.select_set(True)
            context.view_layer.objects.active = rig_obj
            
            self.report({'INFO'}, f"「{mesh_obj.name}」の関節位置を自動推測して骨をセットし、走りアニメーションを適用しました！")
            
        except Exception as e:
            self.report({'ERROR'}, f"ボーン挿入に失敗しました: {str(e)}")
            return {'CANCELLED'}

        return {'FINISHED'}
