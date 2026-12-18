extends Node3D

const EXPECTED_ASSET_NAME := "ProcessedScultaPart"
var part: Node3D
var interaction_count := 0
var initial_rotation_y := 0.0

func _ready() -> void:
	_build_test_stage()
	var asset_scene := load("res://assets/processed_part.glb")
	assert(asset_scene != null, "processed_part.glb failed to import")
	part = asset_scene.instantiate()
	part.name = EXPECTED_ASSET_NAME
	part.position = Vector3(0, 0.3, 0)
	add_child(part)
	initial_rotation_y = part.rotation.y
	assert(part.get_node_or_null("ProcessedScultaPart") != null, "processed mesh node missing")
	trigger_interaction()
	assert(interaction_count == 1, "interaction did not trigger")
	assert(abs(part.rotation.y - initial_rotation_y) > 0.5, "part did not rotate")
	print("GODOT_ASSET_LOADED=1")
	print("GODOT_INTERACTION_COUNT=%d" % interaction_count)
	print("GODOT_ROTATION_DELTA=%.3f" % (part.rotation.y - initial_rotation_y))
	print("GODOT_TEST_PASS=1")
	get_tree().quit()

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("rotate_part"):
		trigger_interaction()

func trigger_interaction() -> void:
	interaction_count += 1
	part.rotate_y(deg_to_rad(60.0))

func _build_test_stage() -> void:
	var world := WorldEnvironment.new()
	var environment := Environment.new()
	environment.background_mode = Environment.BG_COLOR
	environment.background_color = Color("101722")
	world.environment = environment
	add_child(world)
	var camera := Camera3D.new()
	camera.position = Vector3(3, 2.5, 4)
	camera.look_at_from_position(camera.position, Vector3.ZERO)
	add_child(camera)
	var light := DirectionalLight3D.new()
	light.rotation_degrees = Vector3(-45, -30, 0)
	light.light_energy = 1.2
	add_child(light)
	var ground := MeshInstance3D.new()
	var ground_mesh := BoxMesh.new()
	ground_mesh.size = Vector3(8, 0.1, 8)
	ground.mesh = ground_mesh
	ground.position.y = -0.05
	add_child(ground)
