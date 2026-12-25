extends CanvasLayer
## Shows which version of the game is running, in the bottom-right corner.
## GitHub writes res://ci/build_info.gd just before it builds the web version,
## so playtesters can say exactly which build they played.
## In the Godot editor that file doesn't exist, so the label says "editor".
## To hide the label, set show_stamp to false in the Inspector of build_stamp.tscn.

@export var show_stamp := true

@onready var label: Label = $Label


func _ready() -> void:
	visible = show_stamp
	const INFO_PATH := "res://ci/build_info.gd"
	if ResourceLoader.exists(INFO_PATH):
		var info: Script = load(INFO_PATH)
		var c := info.get_script_constant_map()
		label.text = "%s · %s · %s" % [c.get("BRANCH", "?"), c.get("COMMIT", "?"), c.get("DATE", "?")]
	else:
		label.text = "editor"
