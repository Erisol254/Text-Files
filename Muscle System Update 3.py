import bpy
import mathutils
import os
import typing


def smoothing_iteration_step_001_1_node_group(node_tree_names: dict[typing.Callable, str]):
    """Initialize Smoothing Iteration Step.001 node group"""
    smoothing_iteration_step_001_1 = bpy.data.node_groups.new(type='GeometryNodeTree', name="Smoothing Iteration Step.001")

    smoothing_iteration_step_001_1.color_tag = 'NONE'
    smoothing_iteration_step_001_1.description = ""
    smoothing_iteration_step_001_1.default_group_node_width = 140
    smoothing_iteration_step_001_1.color_tag = 'NONE'
    smoothing_iteration_step_001_1.description = ""
    smoothing_iteration_step_001_1.default_group_node_width = 140
    smoothing_iteration_step_001_1.is_modifier = True
    smoothing_iteration_step_001_1.show_modifier_manage_panel = True

    # smoothing_iteration_step_001_1 interface

    # Socket Geometry
    geometry_socket = smoothing_iteration_step_001_1.interface.new_socket(name="Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    geometry_socket.attribute_domain = 'POINT'
    geometry_socket.default_input = 'VALUE'
    geometry_socket.structure_type = 'AUTO'

    # Socket Attribute
    attribute_socket = smoothing_iteration_step_001_1.interface.new_socket(name="Attribute", in_out='OUTPUT', socket_type='NodeSocketFloat')
    attribute_socket.default_value = 0.0
    attribute_socket.min_value = -3.4028234663852886e+38
    attribute_socket.max_value = 3.4028234663852886e+38
    attribute_socket.subtype = 'NONE'
    attribute_socket.attribute_domain = 'POINT'
    attribute_socket.default_input = 'VALUE'
    attribute_socket.structure_type = 'AUTO'

    # Socket Repeat
    repeat_socket = smoothing_iteration_step_001_1.interface.new_socket(name="Repeat", in_out='OUTPUT', socket_type='NodeSocketInt')
    repeat_socket.default_value = 0
    repeat_socket.min_value = -2147483648
    repeat_socket.max_value = 2147483647
    repeat_socket.subtype = 'NONE'
    repeat_socket.attribute_domain = 'POINT'
    repeat_socket.default_input = 'VALUE'
    repeat_socket.structure_type = 'AUTO'

    # Socket Repeatmax
    repeatmax_socket = smoothing_iteration_step_001_1.interface.new_socket(name="Repeatmax", in_out='OUTPUT', socket_type='NodeSocketInt')
    repeatmax_socket.default_value = 0
    repeatmax_socket.min_value = -2147483648
    repeatmax_socket.max_value = 2147483647
    repeatmax_socket.subtype = 'NONE'
    repeatmax_socket.attribute_domain = 'POINT'
    repeatmax_socket.default_input = 'VALUE'
    repeatmax_socket.structure_type = 'AUTO'

    # Socket Geometry
    geometry_socket_1 = smoothing_iteration_step_001_1.interface.new_socket(name="Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    geometry_socket_1.attribute_domain = 'POINT'
    geometry_socket_1.default_input = 'VALUE'
    geometry_socket_1.structure_type = 'AUTO'

    # Socket Value
    value_socket = smoothing_iteration_step_001_1.interface.new_socket(name="Value", in_out='INPUT', socket_type='NodeSocketFloat')
    value_socket.default_value = 0.0
    value_socket.min_value = -3.4028234663852886e+38
    value_socket.max_value = 3.4028234663852886e+38
    value_socket.subtype = 'NONE'
    value_socket.attribute_domain = 'POINT'
    value_socket.default_input = 'VALUE'
    value_socket.structure_type = 'AUTO'

    # Socket Repeat
    repeat_socket_1 = smoothing_iteration_step_001_1.interface.new_socket(name="Repeat", in_out='INPUT', socket_type='NodeSocketInt')
    repeat_socket_1.default_value = 0
    repeat_socket_1.min_value = -2147483648
    repeat_socket_1.max_value = 2147483647
    repeat_socket_1.subtype = 'NONE'
    repeat_socket_1.attribute_domain = 'POINT'
    repeat_socket_1.default_input = 'VALUE'
    repeat_socket_1.structure_type = 'AUTO'

    # Socket Repeatmax
    repeatmax_socket_1 = smoothing_iteration_step_001_1.interface.new_socket(name="Repeatmax", in_out='INPUT', socket_type='NodeSocketInt')
    repeatmax_socket_1.default_value = 0
    repeatmax_socket_1.min_value = -2147483648
    repeatmax_socket_1.max_value = 2147483647
    repeatmax_socket_1.subtype = 'NONE'
    repeatmax_socket_1.attribute_domain = 'POINT'
    repeatmax_socket_1.default_input = 'VALUE'
    repeatmax_socket_1.structure_type = 'AUTO'

    # Initialize smoothing_iteration_step_001_1 nodes

    # Node Math.001
    math_001 = smoothing_iteration_step_001_1.nodes.new("ShaderNodeMath")
    math_001.label = "Decay (× 0.9)"
    math_001.name = "Math.001"
    math_001.operation = 'MULTIPLY'
    math_001.use_clamp = False
    # Value_001
    math_001.inputs[1].default_value = 0.8999999761581421

    # Node Capture Attribute.001
    capture_attribute_001 = smoothing_iteration_step_001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_001.label = "Capture on Point"
    capture_attribute_001.name = "Capture Attribute.001"
    capture_attribute_001.active_index = 0
    capture_attribute_001.capture_items.clear()
    capture_attribute_001.capture_items.new('FLOAT', "Value")
    capture_attribute_001.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute_001.domain = 'POINT'

    # Node Math.002
    math_002 = smoothing_iteration_step_001_1.nodes.new("ShaderNodeMath")
    math_002.label = "Decrement Repeat Counter"
    math_002.name = "Math.002"
    math_002.operation = 'SUBTRACT'
    math_002.use_clamp = False
    # Value_001
    math_002.inputs[1].default_value = 1.0

    # Node Math.003
    math_003 = smoothing_iteration_step_001_1.nodes.new("ShaderNodeMath")
    math_003.label = "Decrement Repeat Max"
    math_003.name = "Math.003"
    math_003.operation = 'SUBTRACT'
    math_003.use_clamp = False
    # Value_001
    math_003.inputs[1].default_value = 1.0

    # Node Group Input
    group_input = smoothing_iteration_step_001_1.nodes.new("NodeGroupInput")
    group_input.label = "Inputs"
    group_input.name = "Group Input"

    # Node Capture Attribute
    capture_attribute = smoothing_iteration_step_001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute.label = "Capture on Face"
    capture_attribute.name = "Capture Attribute"
    capture_attribute.active_index = 0
    capture_attribute.capture_items.clear()
    capture_attribute.capture_items.new('FLOAT', "Value")
    capture_attribute.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute.domain = 'FACE'

    # Node Switch
    switch = smoothing_iteration_step_001_1.nodes.new("GeometryNodeSwitch")
    switch.label = "Bypass if Done"
    switch.name = "Switch"
    switch.input_type = 'GEOMETRY'

    # Node Group Output
    group_output = smoothing_iteration_step_001_1.nodes.new("NodeGroupOutput")
    group_output.label = "Outputs"
    group_output.name = "Group Output"
    group_output.is_active_output = True

    # Node Switch.001
    switch_001 = smoothing_iteration_step_001_1.nodes.new("GeometryNodeSwitch")
    switch_001.label = "Select Output Attribute"
    switch_001.name = "Switch.001"
    switch_001.input_type = 'FLOAT'

    # Node Reroute
    reroute = smoothing_iteration_step_001_1.nodes.new("NodeReroute")
    reroute.label = "Value Route"
    reroute.name = "Reroute"
    reroute.socket_idname = "NodeSocketFloat"
    # Node Reroute.001
    reroute_001 = smoothing_iteration_step_001_1.nodes.new("NodeReroute")
    reroute_001.label = "RepeatMax Route"
    reroute_001.name = "Reroute.001"
    reroute_001.socket_idname = "NodeSocketInt"
    # Node Switch.002
    switch_002 = smoothing_iteration_step_001_1.nodes.new("GeometryNodeSwitch")
    switch_002.label = "Select Max vs Pass"
    switch_002.name = "Switch.002"
    switch_002.input_type = 'FLOAT'

    # Node Math
    math = smoothing_iteration_step_001_1.nodes.new("ShaderNodeMath")
    math.label = "Max(Input vs Decayed)"
    math.name = "Math"
    math.operation = 'MAXIMUM'
    math.use_clamp = False

    # Set locations
    smoothing_iteration_step_001_1.nodes["Math.001"].location = (622.1557006835938, 216.72525024414062)
    smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].location = (-66.4000015258789, -39.192283630371094)
    smoothing_iteration_step_001_1.nodes["Math.002"].location = (159.9999542236328, -383.75311279296875)
    smoothing_iteration_step_001_1.nodes["Math.003"].location = (722.1830444335938, -289.1341247558594)
    smoothing_iteration_step_001_1.nodes["Group Input"].location = (-440.0, -80.0000228881836)
    smoothing_iteration_step_001_1.nodes["Capture Attribute"].location = (170.84375, -19.5517578125)
    smoothing_iteration_step_001_1.nodes["Switch"].location = (599.9999389648438, 60.0)
    smoothing_iteration_step_001_1.nodes["Group Output"].location = (1563.1312255859375, 149.7574920654297)
    smoothing_iteration_step_001_1.nodes["Switch.001"].location = (1283.014892578125, 411.1044921875)
    smoothing_iteration_step_001_1.nodes["Reroute"].location = (1012.2427978515625, 269.14495849609375)
    smoothing_iteration_step_001_1.nodes["Reroute.001"].location = (580.7423095703125, -32.64863967895508)
    smoothing_iteration_step_001_1.nodes["Switch.002"].location = (1060.665283203125, 413.0747985839844)
    smoothing_iteration_step_001_1.nodes["Math"].location = (840.0, 420.0)

    # Set dimensions
    smoothing_iteration_step_001_1.nodes["Math.001"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Math.001"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Math.002"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Math.002"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Math.003"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Math.003"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Group Input"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Group Input"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Capture Attribute"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Capture Attribute"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Switch"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Switch"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Group Output"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Group Output"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Switch.001"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Switch.001"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Reroute"].width  = 100.0
    smoothing_iteration_step_001_1.nodes["Reroute"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Reroute.001"].width  = 100.0
    smoothing_iteration_step_001_1.nodes["Reroute.001"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Switch.002"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Switch.002"].height = 100.0

    smoothing_iteration_step_001_1.nodes["Math"].width  = 140.0
    smoothing_iteration_step_001_1.nodes["Math"].height = 100.0


    # Initialize smoothing_iteration_step_001_1 links

    # capture_attribute_001.Geometry -> capture_attribute.Geometry
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].outputs["Geometry"],
        smoothing_iteration_step_001_1.nodes["Capture Attribute"].inputs["Geometry"]
    )
    # switch.Output -> group_output.Geometry
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Switch"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Group Output"].inputs["Geometry"]
    )
    # switch_001.Output -> group_output.Attribute
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Switch.001"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Group Output"].inputs["Attribute"]
    )
    # capture_attribute.Value -> math_001.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Capture Attribute"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Math.001"].inputs[0]
    )
    # group_input.Geometry -> capture_attribute_001.Geometry
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Geometry"],
        smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].inputs["Geometry"]
    )
    # group_input.Value -> capture_attribute_001.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].inputs["Value"]
    )
    # capture_attribute_001.Value -> capture_attribute.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Capture Attribute.001"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Capture Attribute"].inputs["Value"]
    )
    # math_001.Value -> math.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Math.001"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Math"].inputs[1]
    )
    # group_input.Value -> math.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Math"].inputs[0]
    )
    # capture_attribute.Geometry -> switch.True
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Capture Attribute"].outputs["Geometry"],
        smoothing_iteration_step_001_1.nodes["Switch"].inputs["True"]
    )
    # group_input.Repeat -> math_002.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Repeat"],
        smoothing_iteration_step_001_1.nodes["Math.002"].inputs[0]
    )
    # math_002.Value -> group_output.Repeat
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Math.002"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Group Output"].inputs["Repeat"]
    )
    # group_input.Geometry -> switch.False
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Geometry"],
        smoothing_iteration_step_001_1.nodes["Switch"].inputs["False"]
    )
    # reroute.Output -> switch_001.False
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Reroute"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Switch.001"].inputs["False"]
    )
    # group_input.Repeat -> switch_001.Switch
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Repeat"],
        smoothing_iteration_step_001_1.nodes["Switch.001"].inputs["Switch"]
    )
    # group_input.Repeatmax -> math_003.Value
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Repeatmax"],
        smoothing_iteration_step_001_1.nodes["Math.003"].inputs[0]
    )
    # math_003.Value -> group_output.Repeatmax
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Math.003"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Group Output"].inputs["Repeatmax"]
    )
    # reroute_001.Output -> switch.Switch
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Reroute.001"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Switch"].inputs["Switch"]
    )
    # math.Value -> switch_002.True
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Math"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Switch.002"].inputs["True"]
    )
    # group_input.Value -> reroute.Input
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Value"],
        smoothing_iteration_step_001_1.nodes["Reroute"].inputs["Input"]
    )
    # reroute.Output -> switch_002.False
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Reroute"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Switch.002"].inputs["False"]
    )
    # group_input.Repeatmax -> reroute_001.Input
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Group Input"].outputs["Repeatmax"],
        smoothing_iteration_step_001_1.nodes["Reroute.001"].inputs["Input"]
    )
    # reroute_001.Output -> switch_002.Switch
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Reroute.001"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Switch.002"].inputs["Switch"]
    )
    # switch_002.Output -> switch_001.True
    smoothing_iteration_step_001_1.links.new(
        smoothing_iteration_step_001_1.nodes["Switch.002"].outputs["Output"],
        smoothing_iteration_step_001_1.nodes["Switch.001"].inputs["True"]
    )

    return smoothing_iteration_step_001_1


def smooth_attribute__float__001_1_node_group(node_tree_names: dict[typing.Callable, str]):
    """Initialize Smooth Attribute (Float).001 node group"""
    smooth_attribute__float__001_1 = bpy.data.node_groups.new(type='GeometryNodeTree', name="Smooth Attribute (Float).001")

    smooth_attribute__float__001_1.color_tag = 'NONE'
    smooth_attribute__float__001_1.description = ""
    smooth_attribute__float__001_1.default_group_node_width = 140
    smooth_attribute__float__001_1.color_tag = 'NONE'
    smooth_attribute__float__001_1.description = ""
    smooth_attribute__float__001_1.default_group_node_width = 140
    smooth_attribute__float__001_1.is_modifier = True
    smooth_attribute__float__001_1.show_modifier_manage_panel = True

    # smooth_attribute__float__001_1 interface

    # Socket Geometry
    geometry_socket = smooth_attribute__float__001_1.interface.new_socket(name="Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    geometry_socket.attribute_domain = 'POINT'
    geometry_socket.default_input = 'VALUE'
    geometry_socket.structure_type = 'AUTO'

    # Socket Attribute
    attribute_socket = smooth_attribute__float__001_1.interface.new_socket(name="Attribute", in_out='OUTPUT', socket_type='NodeSocketFloat')
    attribute_socket.default_value = 0.0
    attribute_socket.min_value = -3.4028234663852886e+38
    attribute_socket.max_value = 3.4028234663852886e+38
    attribute_socket.subtype = 'NONE'
    attribute_socket.attribute_domain = 'POINT'
    attribute_socket.default_input = 'VALUE'
    attribute_socket.structure_type = 'AUTO'

    # Socket Geometry
    geometry_socket_1 = smooth_attribute__float__001_1.interface.new_socket(name="Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    geometry_socket_1.attribute_domain = 'POINT'
    geometry_socket_1.default_input = 'VALUE'
    geometry_socket_1.structure_type = 'AUTO'

    # Socket Attribute
    attribute_socket_1 = smooth_attribute__float__001_1.interface.new_socket(name="Attribute", in_out='INPUT', socket_type='NodeSocketFloat')
    attribute_socket_1.default_value = 0.0
    attribute_socket_1.min_value = -3.4028234663852886e+38
    attribute_socket_1.max_value = 3.4028234663852886e+38
    attribute_socket_1.subtype = 'NONE'
    attribute_socket_1.attribute_domain = 'POINT'
    attribute_socket_1.default_input = 'VALUE'
    attribute_socket_1.structure_type = 'AUTO'

    # Socket Repeat
    repeat_socket = smooth_attribute__float__001_1.interface.new_socket(name="Repeat", in_out='INPUT', socket_type='NodeSocketFloat')
    repeat_socket.default_value = 0.0
    repeat_socket.min_value = -3.4028234663852886e+38
    repeat_socket.max_value = 3.4028234663852886e+38
    repeat_socket.subtype = 'NONE'
    repeat_socket.attribute_domain = 'POINT'
    repeat_socket.default_input = 'VALUE'
    repeat_socket.structure_type = 'AUTO'

    # Socket Repeatmax
    repeatmax_socket = smooth_attribute__float__001_1.interface.new_socket(name="Repeatmax", in_out='INPUT', socket_type='NodeSocketInt')
    repeatmax_socket.default_value = 0
    repeatmax_socket.min_value = -2147483648
    repeatmax_socket.max_value = 2147483647
    repeatmax_socket.subtype = 'NONE'
    repeatmax_socket.attribute_domain = 'POINT'
    repeatmax_socket.default_input = 'VALUE'
    repeatmax_socket.structure_type = 'AUTO'

    # Initialize smooth_attribute__float__001_1 nodes

    # Node Group Output
    group_output = smooth_attribute__float__001_1.nodes.new("NodeGroupOutput")
    group_output.label = "Outputs"
    group_output.name = "Group Output"
    group_output.is_active_output = True

    # Node Group.087
    group_087 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_087.label = "Smooth Step 25"
    group_087.name = "Group.087"
    group_087.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]
    # Socket_6
    group_087.inputs[2].default_value = 1
    # Socket_7
    group_087.inputs[3].default_value = 1

    # Node Float to Integer
    float_to_integer = smooth_attribute__float__001_1.nodes.new("FunctionNodeFloatToInt")
    float_to_integer.label = "Repeat → Integer"
    float_to_integer.name = "Float to Integer"
    float_to_integer.rounding_mode = 'FLOOR'

    # Node Group.066
    group_066 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_066.label = "Smooth Step 4"
    group_066.name = "Group.066"
    group_066.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.071
    group_071 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_071.label = "Smooth Step 9"
    group_071.name = "Group.071"
    group_071.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.072
    group_072 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_072.label = "Smooth Step 10"
    group_072.name = "Group.072"
    group_072.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.073
    group_073 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_073.label = "Smooth Step 11"
    group_073.name = "Group.073"
    group_073.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.074
    group_074 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_074.label = "Smooth Step 12"
    group_074.name = "Group.074"
    group_074.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.075
    group_075 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_075.label = "Smooth Step 13"
    group_075.name = "Group.075"
    group_075.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.076
    group_076 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_076.label = "Smooth Step 14"
    group_076.name = "Group.076"
    group_076.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.077
    group_077 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_077.label = "Smooth Step 15"
    group_077.name = "Group.077"
    group_077.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.078
    group_078 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_078.label = "Smooth Step 16"
    group_078.name = "Group.078"
    group_078.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.080
    group_080 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_080.label = "Smooth Step 18"
    group_080.name = "Group.080"
    group_080.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.081
    group_081 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_081.label = "Smooth Step 19"
    group_081.name = "Group.081"
    group_081.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.082
    group_082 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_082.label = "Smooth Step 20"
    group_082.name = "Group.082"
    group_082.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.083
    group_083 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_083.label = "Smooth Step 21"
    group_083.name = "Group.083"
    group_083.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.084
    group_084 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_084.label = "Smooth Step 22"
    group_084.name = "Group.084"
    group_084.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.085
    group_085 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_085.label = "Smooth Step 23"
    group_085.name = "Group.085"
    group_085.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.079
    group_079 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_079.label = "Smooth Step 17"
    group_079.name = "Group.079"
    group_079.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.088
    group_088 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_088.label = "Smooth Step 26"
    group_088.name = "Group.088"
    group_088.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.089
    group_089 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_089.label = "Smooth Step 27"
    group_089.name = "Group.089"
    group_089.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.090
    group_090 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_090.label = "Smooth Step 28"
    group_090.name = "Group.090"
    group_090.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.091
    group_091 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_091.label = "Smooth Step 29"
    group_091.name = "Group.091"
    group_091.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.092
    group_092 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_092.label = "Smooth Step 30"
    group_092.name = "Group.092"
    group_092.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.094
    group_094 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_094.label = "Smooth Step 32"
    group_094.name = "Group.094"
    group_094.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.068
    group_068 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_068.label = "Smooth Step 6"
    group_068.name = "Group.068"
    group_068.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.086
    group_086 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_086.label = "Smooth Step 24"
    group_086.name = "Group.086"
    group_086.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.065
    group_065 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_065.label = "Smooth Step 3"
    group_065.name = "Group.065"
    group_065.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group Input
    group_input = smooth_attribute__float__001_1.nodes.new("NodeGroupInput")
    group_input.label = "Inputs"
    group_input.name = "Group Input"

    # Node Group.067
    group_067 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_067.label = "Smooth Step 5"
    group_067.name = "Group.067"
    group_067.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.063
    group_063 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_063.label = "Smooth Step 1"
    group_063.name = "Group.063"
    group_063.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.064
    group_064 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_064.label = "Smooth Step 2"
    group_064.name = "Group.064"
    group_064.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Mix
    mix = smooth_attribute__float__001_1.nodes.new("ShaderNodeMix")
    mix.label = "Mix Final Color"
    mix.name = "Mix"
    mix.blend_type = 'MIX'
    mix.clamp_factor = True
    mix.clamp_result = False
    mix.data_type = 'RGBA'
    mix.factor_mode = 'UNIFORM'

    # Node Group Input.001
    group_input_001 = smooth_attribute__float__001_1.nodes.new("NodeGroupInput")
    group_input_001.label = "Inputs (Repeat Ctrl)"
    group_input_001.name = "Group Input.001"

    # Node Clamp
    clamp = smooth_attribute__float__001_1.nodes.new("ShaderNodeClamp")
    clamp.label = "Clamp Repeat"
    clamp.name = "Clamp"
    clamp.clamp_type = 'MINMAX'
    # Min
    clamp.inputs[1].default_value = 0.0
    # Max
    clamp.inputs[2].default_value = 92.79999542236328

    # Node Math
    math = smooth_attribute__float__001_1.nodes.new("ShaderNodeMath")
    math.name = "Math"
    math.operation = 'FRACT'
    math.use_clamp = False

    # Node Group.069
    group_069 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_069.label = "Smooth Step 7"
    group_069.name = "Group.069"
    group_069.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.070
    group_070 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_070.label = "Smooth Step 8"
    group_070.name = "Group.070"
    group_070.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.095
    group_095 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_095.name = "Group.095"
    group_095.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Node Group.093
    group_093 = smooth_attribute__float__001_1.nodes.new("GeometryNodeGroup")
    group_093.label = "Smooth Step 31"
    group_093.name = "Group.093"
    group_093.node_tree = bpy.data.node_groups[node_tree_names[smoothing_iteration_step_001_1_node_group]]

    # Set locations
    smooth_attribute__float__001_1.nodes["Group Output"].location = (2053.80517578125, -1179.662353515625)
    smooth_attribute__float__001_1.nodes["Group.087"].location = (1240.717529296875, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Float to Integer"].location = (-1309.130859375, -1058.8206787109375)
    smooth_attribute__float__001_1.nodes["Group.066"].location = (67.0927734375, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group.071"].location = (-573.0662231445312, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.072"].location = (-359.67987060546875, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.073"].location = (-146.29354858398438, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.074"].location = (67.0927734375, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.075"].location = (280.4790954589844, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.076"].location = (493.86505126953125, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.077"].location = (707.2515869140625, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.078"].location = (920.6378784179688, -1149.1529541015625)
    smooth_attribute__float__001_1.nodes["Group.080"].location = (-359.67987060546875, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.081"].location = (-146.29354858398438, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.082"].location = (67.0927734375, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.083"].location = (280.4790954589844, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.084"].location = (493.86541748046875, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.085"].location = (707.2515869140625, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.079"].location = (-573.0662231445312, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.088"].location = (-359.67987060546875, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.089"].location = (-146.29345703125, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.090"].location = (67.0927734375, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.091"].location = (280.47918701171875, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.092"].location = (493.86553955078125, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.094"].location = (-573.0662231445312, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.068"].location = (493.86505126953125, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group.086"].location = (920.6378784179688, -1415.8858642578125)
    smooth_attribute__float__001_1.nodes["Group.065"].location = (-146.29354858398438, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group Input"].location = (-1816.438232421875, -818.9674072265625)
    smooth_attribute__float__001_1.nodes["Group.067"].location = (280.4790954589844, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group.063"].location = (-573.0662231445312, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group.064"].location = (-359.67987060546875, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Mix"].location = (1746.397705078125, -1424.1756591796875)
    smooth_attribute__float__001_1.nodes["Group Input.001"].location = (816.9080200195312, -1929.436767578125)
    smooth_attribute__float__001_1.nodes["Clamp"].location = (1038.9482421875, -2016.860595703125)
    smooth_attribute__float__001_1.nodes["Math"].location = (1280.0, -2020.0)
    smooth_attribute__float__001_1.nodes["Group.069"].location = (707.2515869140625, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group.070"].location = (920.6380615234375, -882.4200439453125)
    smooth_attribute__float__001_1.nodes["Group.095"].location = (920.6378173828125, -1690.7705078125)
    smooth_attribute__float__001_1.nodes["Group.093"].location = (707.25146484375, -1690.7705078125)

    # Set dimensions
    smooth_attribute__float__001_1.nodes["Group Output"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group Output"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.087"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.087"].height = 100.0

    smooth_attribute__float__001_1.nodes["Float to Integer"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Float to Integer"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.066"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.066"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.071"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.071"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.072"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.072"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.073"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.073"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.074"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.074"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.075"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.075"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.076"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.076"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.077"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.077"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.078"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.078"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.080"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.080"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.081"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.081"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.082"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.082"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.083"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.083"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.084"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.084"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.085"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.085"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.079"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.079"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.088"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.088"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.089"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.089"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.090"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.090"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.091"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.091"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.092"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.092"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.094"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.094"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.068"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.068"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.086"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.086"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.065"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.065"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group Input"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group Input"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.067"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.067"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.063"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.063"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.064"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.064"].height = 100.0

    smooth_attribute__float__001_1.nodes["Mix"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Mix"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group Input.001"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group Input.001"].height = 100.0

    smooth_attribute__float__001_1.nodes["Clamp"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Clamp"].height = 100.0

    smooth_attribute__float__001_1.nodes["Math"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Math"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.069"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.069"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.070"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.070"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.095"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.095"].height = 100.0

    smooth_attribute__float__001_1.nodes["Group.093"].width  = 140.0
    smooth_attribute__float__001_1.nodes["Group.093"].height = 100.0


    # Initialize smooth_attribute__float__001_1 links

    # group_063.Geometry -> group_064.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.063"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.064"].inputs["Geometry"]
    )
    # group_063.Repeat -> group_064.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.063"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.064"].inputs["Repeat"]
    )
    # group_063.Attribute -> group_064.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.063"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.064"].inputs["Value"]
    )
    # group_065.Geometry -> group_066.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.065"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.066"].inputs["Geometry"]
    )
    # group_065.Repeat -> group_066.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.065"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.066"].inputs["Repeat"]
    )
    # group_065.Attribute -> group_066.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.065"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.066"].inputs["Value"]
    )
    # group_067.Geometry -> group_068.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.067"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.068"].inputs["Geometry"]
    )
    # group_067.Repeat -> group_068.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.067"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.068"].inputs["Repeat"]
    )
    # group_067.Attribute -> group_068.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.067"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.068"].inputs["Value"]
    )
    # group_069.Geometry -> group_070.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.069"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.070"].inputs["Geometry"]
    )
    # group_069.Repeat -> group_070.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.069"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.070"].inputs["Repeat"]
    )
    # group_069.Attribute -> group_070.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.069"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.070"].inputs["Value"]
    )
    # group_064.Geometry -> group_065.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.064"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.065"].inputs["Geometry"]
    )
    # group_066.Geometry -> group_067.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.066"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.067"].inputs["Geometry"]
    )
    # group_068.Geometry -> group_069.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.068"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.069"].inputs["Geometry"]
    )
    # group_064.Repeat -> group_065.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.064"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.065"].inputs["Repeat"]
    )
    # group_066.Repeat -> group_067.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.066"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.067"].inputs["Repeat"]
    )
    # group_068.Repeat -> group_069.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.068"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.069"].inputs["Repeat"]
    )
    # group_064.Attribute -> group_065.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.064"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.065"].inputs["Value"]
    )
    # group_066.Attribute -> group_067.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.066"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.067"].inputs["Value"]
    )
    # group_068.Attribute -> group_069.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.068"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.069"].inputs["Value"]
    )
    # group_071.Geometry -> group_072.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.071"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.072"].inputs["Geometry"]
    )
    # group_071.Repeat -> group_072.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.071"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.072"].inputs["Repeat"]
    )
    # group_071.Attribute -> group_072.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.071"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.072"].inputs["Value"]
    )
    # group_073.Geometry -> group_074.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.073"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.074"].inputs["Geometry"]
    )
    # group_073.Repeat -> group_074.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.073"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.074"].inputs["Repeat"]
    )
    # group_073.Attribute -> group_074.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.073"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.074"].inputs["Value"]
    )
    # group_075.Geometry -> group_076.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.075"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.076"].inputs["Geometry"]
    )
    # group_075.Repeat -> group_076.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.075"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.076"].inputs["Repeat"]
    )
    # group_075.Attribute -> group_076.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.075"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.076"].inputs["Value"]
    )
    # group_077.Geometry -> group_078.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.077"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.078"].inputs["Geometry"]
    )
    # group_077.Repeat -> group_078.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.077"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.078"].inputs["Repeat"]
    )
    # group_077.Attribute -> group_078.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.077"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.078"].inputs["Value"]
    )
    # group_072.Geometry -> group_073.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.072"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.073"].inputs["Geometry"]
    )
    # group_074.Geometry -> group_075.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.074"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.075"].inputs["Geometry"]
    )
    # group_076.Geometry -> group_077.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.076"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.077"].inputs["Geometry"]
    )
    # group_072.Repeat -> group_073.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.072"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.073"].inputs["Repeat"]
    )
    # group_074.Repeat -> group_075.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.074"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.075"].inputs["Repeat"]
    )
    # group_076.Repeat -> group_077.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.076"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.077"].inputs["Repeat"]
    )
    # group_072.Attribute -> group_073.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.072"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.073"].inputs["Value"]
    )
    # group_074.Attribute -> group_075.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.074"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.075"].inputs["Value"]
    )
    # group_076.Attribute -> group_077.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.076"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.077"].inputs["Value"]
    )
    # group_079.Geometry -> group_080.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.079"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.080"].inputs["Geometry"]
    )
    # group_079.Repeat -> group_080.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.079"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.080"].inputs["Repeat"]
    )
    # group_079.Attribute -> group_080.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.079"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.080"].inputs["Value"]
    )
    # group_081.Geometry -> group_082.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.081"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.082"].inputs["Geometry"]
    )
    # group_081.Repeat -> group_082.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.081"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.082"].inputs["Repeat"]
    )
    # group_081.Attribute -> group_082.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.081"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.082"].inputs["Value"]
    )
    # group_083.Geometry -> group_084.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.083"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.084"].inputs["Geometry"]
    )
    # group_083.Repeat -> group_084.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.083"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.084"].inputs["Repeat"]
    )
    # group_083.Attribute -> group_084.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.083"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.084"].inputs["Value"]
    )
    # group_085.Geometry -> group_086.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.085"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.086"].inputs["Geometry"]
    )
    # group_085.Repeat -> group_086.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.085"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.086"].inputs["Repeat"]
    )
    # group_085.Attribute -> group_086.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.085"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.086"].inputs["Value"]
    )
    # group_080.Geometry -> group_081.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.080"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.081"].inputs["Geometry"]
    )
    # group_082.Geometry -> group_083.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.082"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.083"].inputs["Geometry"]
    )
    # group_084.Geometry -> group_085.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.084"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.085"].inputs["Geometry"]
    )
    # group_080.Repeat -> group_081.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.080"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.081"].inputs["Repeat"]
    )
    # group_082.Repeat -> group_083.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.082"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.083"].inputs["Repeat"]
    )
    # group_084.Repeat -> group_085.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.084"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.085"].inputs["Repeat"]
    )
    # group_080.Attribute -> group_081.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.080"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.081"].inputs["Value"]
    )
    # group_082.Attribute -> group_083.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.082"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.083"].inputs["Value"]
    )
    # group_084.Attribute -> group_085.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.084"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.085"].inputs["Value"]
    )
    # group_input.Geometry -> group_063.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group Input"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.063"].inputs["Geometry"]
    )
    # group_input.Attribute -> group_063.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group Input"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.063"].inputs["Value"]
    )
    # group_070.Geometry -> group_071.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.070"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.071"].inputs["Geometry"]
    )
    # group_070.Repeat -> group_071.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.070"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.071"].inputs["Repeat"]
    )
    # group_070.Attribute -> group_071.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.070"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.071"].inputs["Value"]
    )
    # group_078.Geometry -> group_079.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.078"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.079"].inputs["Geometry"]
    )
    # group_078.Repeat -> group_079.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.078"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.079"].inputs["Repeat"]
    )
    # group_078.Attribute -> group_079.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.078"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.079"].inputs["Value"]
    )
    # group_087.Geometry -> group_output.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.087"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group Output"].inputs["Geometry"]
    )
    # group_input.Repeat -> float_to_integer.Float
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group Input"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Float to Integer"].inputs["Float"]
    )
    # float_to_integer.Integer -> group_063.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Float to Integer"].outputs["Integer"],
        smooth_attribute__float__001_1.nodes["Group.063"].inputs["Repeat"]
    )
    # group_087.Attribute -> mix.B
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.087"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Mix"].inputs[7]
    )
    # math.Value -> mix.Factor
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Math"].outputs["Value"],
        smooth_attribute__float__001_1.nodes["Mix"].inputs[0]
    )
    # mix.Result -> group_output.Attribute
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Mix"].outputs[2],
        smooth_attribute__float__001_1.nodes["Group Output"].inputs["Attribute"]
    )
    # group_063.Repeatmax -> group_064.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.063"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.064"].inputs["Repeatmax"]
    )
    # group_064.Repeatmax -> group_065.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.064"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.065"].inputs["Repeatmax"]
    )
    # group_065.Repeatmax -> group_066.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.065"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.066"].inputs["Repeatmax"]
    )
    # group_066.Repeatmax -> group_067.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.066"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.067"].inputs["Repeatmax"]
    )
    # group_067.Repeatmax -> group_068.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.067"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.068"].inputs["Repeatmax"]
    )
    # group_068.Repeatmax -> group_069.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.068"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.069"].inputs["Repeatmax"]
    )
    # group_069.Repeatmax -> group_070.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.069"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.070"].inputs["Repeatmax"]
    )
    # group_071.Repeatmax -> group_072.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.071"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.072"].inputs["Repeatmax"]
    )
    # group_072.Repeatmax -> group_073.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.072"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.073"].inputs["Repeatmax"]
    )
    # group_073.Repeatmax -> group_074.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.073"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.074"].inputs["Repeatmax"]
    )
    # group_074.Repeatmax -> group_075.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.074"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.075"].inputs["Repeatmax"]
    )
    # group_075.Repeatmax -> group_076.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.075"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.076"].inputs["Repeatmax"]
    )
    # group_076.Repeatmax -> group_077.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.076"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.077"].inputs["Repeatmax"]
    )
    # group_077.Repeatmax -> group_078.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.077"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.078"].inputs["Repeatmax"]
    )
    # group_079.Repeatmax -> group_080.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.079"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.080"].inputs["Repeatmax"]
    )
    # group_080.Repeatmax -> group_081.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.080"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.081"].inputs["Repeatmax"]
    )
    # group_081.Repeatmax -> group_082.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.081"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.082"].inputs["Repeatmax"]
    )
    # group_082.Repeatmax -> group_083.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.082"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.083"].inputs["Repeatmax"]
    )
    # group_083.Repeatmax -> group_084.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.083"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.084"].inputs["Repeatmax"]
    )
    # group_084.Repeatmax -> group_085.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.084"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.085"].inputs["Repeatmax"]
    )
    # group_085.Repeatmax -> group_086.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.085"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.086"].inputs["Repeatmax"]
    )
    # group_070.Repeatmax -> group_071.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.070"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.071"].inputs["Repeatmax"]
    )
    # group_078.Repeatmax -> group_079.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.078"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.079"].inputs["Repeatmax"]
    )
    # group_094.Geometry -> group_088.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.094"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.088"].inputs["Geometry"]
    )
    # group_094.Repeat -> group_088.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.094"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.088"].inputs["Repeat"]
    )
    # group_094.Attribute -> group_088.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.094"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.088"].inputs["Value"]
    )
    # group_089.Geometry -> group_090.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.089"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.090"].inputs["Geometry"]
    )
    # group_089.Repeat -> group_090.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.089"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.090"].inputs["Repeat"]
    )
    # group_089.Attribute -> group_090.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.089"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.090"].inputs["Value"]
    )
    # group_091.Geometry -> group_092.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.091"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.092"].inputs["Geometry"]
    )
    # group_091.Repeat -> group_092.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.091"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.092"].inputs["Repeat"]
    )
    # group_091.Attribute -> group_092.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.091"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.092"].inputs["Value"]
    )
    # group_093.Geometry -> group_095.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.093"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.095"].inputs["Geometry"]
    )
    # group_093.Repeat -> group_095.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.093"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.095"].inputs["Repeat"]
    )
    # group_093.Attribute -> group_095.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.093"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.095"].inputs["Value"]
    )
    # group_088.Geometry -> group_089.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.088"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.089"].inputs["Geometry"]
    )
    # group_090.Geometry -> group_091.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.090"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.091"].inputs["Geometry"]
    )
    # group_092.Geometry -> group_093.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.092"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.093"].inputs["Geometry"]
    )
    # group_088.Repeat -> group_089.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.088"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.089"].inputs["Repeat"]
    )
    # group_090.Repeat -> group_091.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.090"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.091"].inputs["Repeat"]
    )
    # group_092.Repeat -> group_093.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.092"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.093"].inputs["Repeat"]
    )
    # group_088.Attribute -> group_089.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.088"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.089"].inputs["Value"]
    )
    # group_090.Attribute -> group_091.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.090"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.091"].inputs["Value"]
    )
    # group_092.Attribute -> group_093.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.092"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.093"].inputs["Value"]
    )
    # group_094.Repeatmax -> group_088.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.094"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.088"].inputs["Repeatmax"]
    )
    # group_088.Repeatmax -> group_089.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.088"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.089"].inputs["Repeatmax"]
    )
    # group_089.Repeatmax -> group_090.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.089"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.090"].inputs["Repeatmax"]
    )
    # group_090.Repeatmax -> group_091.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.090"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.091"].inputs["Repeatmax"]
    )
    # group_091.Repeatmax -> group_092.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.091"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.092"].inputs["Repeatmax"]
    )
    # group_092.Repeatmax -> group_093.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.092"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.093"].inputs["Repeatmax"]
    )
    # group_093.Repeatmax -> group_095.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.093"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.095"].inputs["Repeatmax"]
    )
    # group_086.Geometry -> group_094.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.086"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.094"].inputs["Geometry"]
    )
    # group_086.Repeat -> group_094.Repeat
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.086"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Group.094"].inputs["Repeat"]
    )
    # group_086.Repeatmax -> group_094.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.086"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.094"].inputs["Repeatmax"]
    )
    # group_086.Attribute -> group_094.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.086"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.094"].inputs["Value"]
    )
    # group_095.Geometry -> group_087.Geometry
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.095"].outputs["Geometry"],
        smooth_attribute__float__001_1.nodes["Group.087"].inputs["Geometry"]
    )
    # group_095.Attribute -> group_087.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.095"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Group.087"].inputs["Value"]
    )
    # group_input.Repeatmax -> group_063.Repeatmax
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group Input"].outputs["Repeatmax"],
        smooth_attribute__float__001_1.nodes["Group.063"].inputs["Repeatmax"]
    )
    # group_095.Attribute -> mix.A
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group.095"].outputs["Attribute"],
        smooth_attribute__float__001_1.nodes["Mix"].inputs[6]
    )
    # clamp.Result -> math.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Clamp"].outputs["Result"],
        smooth_attribute__float__001_1.nodes["Math"].inputs[0]
    )
    # group_input_001.Repeat -> clamp.Value
    smooth_attribute__float__001_1.links.new(
        smooth_attribute__float__001_1.nodes["Group Input.001"].outputs["Repeat"],
        smooth_attribute__float__001_1.nodes["Clamp"].inputs["Value"]
    )

    return smooth_attribute__float__001_1


def smooth_attribute__vector__001_1_node_group(node_tree_names: dict[typing.Callable, str]):
    """Initialize Smooth Attribute (Vector).001 node group"""
    smooth_attribute__vector__001_1 = bpy.data.node_groups.new(type='GeometryNodeTree', name="Smooth Attribute (Vector).001")

    smooth_attribute__vector__001_1.color_tag = 'NONE'
    smooth_attribute__vector__001_1.description = ""
    smooth_attribute__vector__001_1.default_group_node_width = 140
    smooth_attribute__vector__001_1.color_tag = 'NONE'
    smooth_attribute__vector__001_1.description = ""
    smooth_attribute__vector__001_1.default_group_node_width = 140
    smooth_attribute__vector__001_1.is_modifier = True
    smooth_attribute__vector__001_1.show_modifier_manage_panel = True

    # smooth_attribute__vector__001_1 interface

    # Socket Geometry
    geometry_socket = smooth_attribute__vector__001_1.interface.new_socket(name="Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    geometry_socket.attribute_domain = 'POINT'
    geometry_socket.default_input = 'VALUE'
    geometry_socket.structure_type = 'AUTO'

    # Socket Attribute
    attribute_socket = smooth_attribute__vector__001_1.interface.new_socket(name="Attribute", in_out='OUTPUT', socket_type='NodeSocketVector')
    attribute_socket.default_value = (0.0, 0.0, 0.0)
    attribute_socket.min_value = -3.4028234663852886e+38
    attribute_socket.max_value = 3.4028234663852886e+38
    attribute_socket.subtype = 'NONE'
    attribute_socket.attribute_domain = 'POINT'
    attribute_socket.default_input = 'VALUE'
    attribute_socket.structure_type = 'AUTO'

    # Socket Geometry
    geometry_socket_1 = smooth_attribute__vector__001_1.interface.new_socket(name="Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    geometry_socket_1.attribute_domain = 'POINT'
    geometry_socket_1.default_input = 'VALUE'
    geometry_socket_1.structure_type = 'AUTO'

    # Socket Attribute
    attribute_socket_1 = smooth_attribute__vector__001_1.interface.new_socket(name="Attribute", in_out='INPUT', socket_type='NodeSocketVector')
    attribute_socket_1.default_value = (0.0, 0.0, 0.0)
    attribute_socket_1.min_value = -3.4028234663852886e+38
    attribute_socket_1.max_value = 3.4028234663852886e+38
    attribute_socket_1.subtype = 'NONE'
    attribute_socket_1.attribute_domain = 'POINT'
    attribute_socket_1.default_input = 'VALUE'
    attribute_socket_1.structure_type = 'AUTO'

    # Socket Repeat
    repeat_socket = smooth_attribute__vector__001_1.interface.new_socket(name="Repeat", in_out='INPUT', socket_type='NodeSocketFloat')
    repeat_socket.default_value = 0.0
    repeat_socket.min_value = -3.4028234663852886e+38
    repeat_socket.max_value = 3.4028234663852886e+38
    repeat_socket.subtype = 'NONE'
    repeat_socket.attribute_domain = 'POINT'
    repeat_socket.default_input = 'VALUE'
    repeat_socket.structure_type = 'AUTO'

    # Initialize smooth_attribute__vector__001_1 nodes

    # Node Switch.004
    switch_004 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_004.name = "Switch.004"
    switch_004.hide = True
    switch_004.input_type = 'VECTOR'

    # Node Float to Integer
    float_to_integer = smooth_attribute__vector__001_1.nodes.new("FunctionNodeFloatToInt")
    float_to_integer.name = "Float to Integer"
    float_to_integer.rounding_mode = 'FLOOR'

    # Node Math.001
    math_001 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_001.name = "Math.001"
    math_001.operation = 'DIVIDE'
    math_001.use_clamp = False
    # Value_001
    math_001.inputs[1].default_value = 2.0

    # Node Float to Integer.001
    float_to_integer_001 = smooth_attribute__vector__001_1.nodes.new("FunctionNodeFloatToInt")
    float_to_integer_001.name = "Float to Integer.001"
    float_to_integer_001.rounding_mode = 'FLOOR'

    # Node Math
    math = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math.name = "Math"
    math.operation = 'DIVIDE'
    math.use_clamp = False
    # Value_001
    math.inputs[1].default_value = 2.0

    # Node Math.003
    math_003 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_003.name = "Math.003"
    math_003.operation = 'MODULO'
    math_003.use_clamp = False
    # Value_001
    math_003.inputs[1].default_value = 2.0

    # Node Switch.005
    switch_005 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_005.name = "Switch.005"
    switch_005.hide = True
    switch_005.input_type = 'VECTOR'

    # Node Switch
    switch = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch.name = "Switch"
    switch.hide = True
    switch.input_type = 'GEOMETRY'

    # Node Math.002
    math_002 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_002.name = "Math.002"
    math_002.operation = 'DIVIDE'
    math_002.use_clamp = False
    # Value_001
    math_002.inputs[1].default_value = 2.0

    # Node Float to Integer.002
    float_to_integer_002 = smooth_attribute__vector__001_1.nodes.new("FunctionNodeFloatToInt")
    float_to_integer_002.name = "Float to Integer.002"
    float_to_integer_002.rounding_mode = 'FLOOR'

    # Node Math.006
    math_006 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_006.name = "Math.006"
    math_006.operation = 'MODULO'
    math_006.use_clamp = False
    # Value_001
    math_006.inputs[1].default_value = 2.0

    # Node Switch.008
    switch_008 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_008.name = "Switch.008"
    switch_008.hide = True
    switch_008.input_type = 'VECTOR'

    # Node Switch.003
    switch_003 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_003.name = "Switch.003"
    switch_003.hide = True
    switch_003.input_type = 'GEOMETRY'

    # Node Switch.001
    switch_001 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_001.name = "Switch.001"
    switch_001.hide = True
    switch_001.input_type = 'GEOMETRY'

    # Node Reroute
    reroute = smooth_attribute__vector__001_1.nodes.new("NodeReroute")
    reroute.name = "Reroute"
    reroute.socket_idname = "NodeSocketFloat"
    # Node Clamp
    clamp = smooth_attribute__vector__001_1.nodes.new("ShaderNodeClamp")
    clamp.name = "Clamp"
    clamp.clamp_type = 'RANGE'
    # Min
    clamp.inputs[1].default_value = 0.0
    # Max
    clamp.inputs[2].default_value = 31.0

    # Node Math.007
    math_007 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_007.name = "Math.007"
    math_007.operation = 'DIVIDE'
    math_007.use_clamp = False
    # Value_001
    math_007.inputs[1].default_value = 2.0

    # Node Switch.007
    switch_007 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_007.name = "Switch.007"
    switch_007.hide = True
    switch_007.input_type = 'GEOMETRY'

    # Node Float to Integer.003
    float_to_integer_003 = smooth_attribute__vector__001_1.nodes.new("FunctionNodeFloatToInt")
    float_to_integer_003.name = "Float to Integer.003"
    float_to_integer_003.rounding_mode = 'FLOOR'

    # Node Switch.002
    switch_002 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_002.name = "Switch.002"
    switch_002.hide = True
    switch_002.input_type = 'GEOMETRY'

    # Node Switch.006
    switch_006 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_006.name = "Switch.006"
    switch_006.hide = True
    switch_006.input_type = 'VECTOR'

    # Node Reroute.002
    reroute_002 = smooth_attribute__vector__001_1.nodes.new("NodeReroute")
    reroute_002.name = "Reroute.002"
    reroute_002.socket_idname = "NodeSocketFloat"
    # Node Math.008
    math_008 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_008.name = "Math.008"
    math_008.operation = 'MODULO'
    math_008.use_clamp = False
    # Value_001
    math_008.inputs[1].default_value = 2.0

    # Node Reroute.001
    reroute_001 = smooth_attribute__vector__001_1.nodes.new("NodeReroute")
    reroute_001.name = "Reroute.001"
    reroute_001.socket_idname = "NodeSocketFloat"
    # Node Math.005
    math_005 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_005.name = "Math.005"
    math_005.operation = 'MODULO'
    math_005.use_clamp = False
    # Value_001
    math_005.inputs[1].default_value = 2.0

    # Node Math.004
    math_004 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_004.name = "Math.004"
    math_004.operation = 'MODULO'
    math_004.use_clamp = False
    # Value_001
    math_004.inputs[1].default_value = 2.0

    # Node Capture Attribute
    capture_attribute = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute.name = "Capture Attribute"
    capture_attribute.active_index = 0
    capture_attribute.capture_items.clear()
    capture_attribute.capture_items.new('FLOAT', "Value")
    capture_attribute.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute.domain = 'FACE'

    # Node Capture Attribute.002
    capture_attribute_002 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_002.name = "Capture Attribute.002"
    capture_attribute_002.active_index = 0
    capture_attribute_002.capture_items.clear()
    capture_attribute_002.capture_items.new('FLOAT', "Value")
    capture_attribute_002.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_002.domain = 'FACE'

    # Node Capture Attribute.004
    capture_attribute_004 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_004.name = "Capture Attribute.004"
    capture_attribute_004.active_index = 0
    capture_attribute_004.capture_items.clear()
    capture_attribute_004.capture_items.new('FLOAT', "Value")
    capture_attribute_004.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_004.domain = 'FACE'

    # Node Capture Attribute.003
    capture_attribute_003 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_003.name = "Capture Attribute.003"
    capture_attribute_003.active_index = 0
    capture_attribute_003.capture_items.clear()
    capture_attribute_003.capture_items.new('FLOAT', "Value")
    capture_attribute_003.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_003.domain = 'POINT'

    # Node Capture Attribute.005
    capture_attribute_005 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_005.name = "Capture Attribute.005"
    capture_attribute_005.active_index = 0
    capture_attribute_005.capture_items.clear()
    capture_attribute_005.capture_items.new('FLOAT', "Value")
    capture_attribute_005.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_005.domain = 'POINT'

    # Node Capture Attribute.006
    capture_attribute_006 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_006.name = "Capture Attribute.006"
    capture_attribute_006.active_index = 0
    capture_attribute_006.capture_items.clear()
    capture_attribute_006.capture_items.new('FLOAT', "Value")
    capture_attribute_006.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_006.domain = 'FACE'

    # Node Capture Attribute.007
    capture_attribute_007 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_007.name = "Capture Attribute.007"
    capture_attribute_007.active_index = 0
    capture_attribute_007.capture_items.clear()
    capture_attribute_007.capture_items.new('FLOAT', "Value")
    capture_attribute_007.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_007.domain = 'POINT'

    # Node Capture Attribute.008
    capture_attribute_008 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_008.name = "Capture Attribute.008"
    capture_attribute_008.active_index = 0
    capture_attribute_008.capture_items.clear()
    capture_attribute_008.capture_items.new('FLOAT', "Value")
    capture_attribute_008.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_008.domain = 'FACE'

    # Node Capture Attribute.010
    capture_attribute_010 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_010.name = "Capture Attribute.010"
    capture_attribute_010.active_index = 0
    capture_attribute_010.capture_items.clear()
    capture_attribute_010.capture_items.new('FLOAT', "Value")
    capture_attribute_010.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_010.domain = 'FACE'

    # Node Capture Attribute.011
    capture_attribute_011 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_011.name = "Capture Attribute.011"
    capture_attribute_011.active_index = 0
    capture_attribute_011.capture_items.clear()
    capture_attribute_011.capture_items.new('FLOAT', "Value")
    capture_attribute_011.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_011.domain = 'POINT'

    # Node Capture Attribute.012
    capture_attribute_012 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_012.name = "Capture Attribute.012"
    capture_attribute_012.active_index = 0
    capture_attribute_012.capture_items.clear()
    capture_attribute_012.capture_items.new('FLOAT', "Value")
    capture_attribute_012.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_012.domain = 'FACE'

    # Node Capture Attribute.013
    capture_attribute_013 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_013.name = "Capture Attribute.013"
    capture_attribute_013.active_index = 0
    capture_attribute_013.capture_items.clear()
    capture_attribute_013.capture_items.new('FLOAT', "Value")
    capture_attribute_013.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_013.domain = 'POINT'

    # Node Capture Attribute.014
    capture_attribute_014 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_014.name = "Capture Attribute.014"
    capture_attribute_014.active_index = 0
    capture_attribute_014.capture_items.clear()
    capture_attribute_014.capture_items.new('FLOAT', "Value")
    capture_attribute_014.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_014.domain = 'FACE'

    # Node Capture Attribute.015
    capture_attribute_015 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_015.name = "Capture Attribute.015"
    capture_attribute_015.active_index = 0
    capture_attribute_015.capture_items.clear()
    capture_attribute_015.capture_items.new('FLOAT', "Value")
    capture_attribute_015.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_015.domain = 'POINT'

    # Node Capture Attribute.016
    capture_attribute_016 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_016.name = "Capture Attribute.016"
    capture_attribute_016.active_index = 0
    capture_attribute_016.capture_items.clear()
    capture_attribute_016.capture_items.new('FLOAT', "Value")
    capture_attribute_016.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_016.domain = 'FACE'

    # Node Capture Attribute.017
    capture_attribute_017 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_017.name = "Capture Attribute.017"
    capture_attribute_017.active_index = 0
    capture_attribute_017.capture_items.clear()
    capture_attribute_017.capture_items.new('FLOAT', "Value")
    capture_attribute_017.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_017.domain = 'POINT'

    # Node Capture Attribute.018
    capture_attribute_018 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_018.name = "Capture Attribute.018"
    capture_attribute_018.active_index = 0
    capture_attribute_018.capture_items.clear()
    capture_attribute_018.capture_items.new('FLOAT', "Value")
    capture_attribute_018.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_018.domain = 'FACE'

    # Node Capture Attribute.019
    capture_attribute_019 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_019.name = "Capture Attribute.019"
    capture_attribute_019.active_index = 0
    capture_attribute_019.capture_items.clear()
    capture_attribute_019.capture_items.new('FLOAT', "Value")
    capture_attribute_019.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_019.domain = 'POINT'

    # Node Capture Attribute.020
    capture_attribute_020 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_020.name = "Capture Attribute.020"
    capture_attribute_020.active_index = 0
    capture_attribute_020.capture_items.clear()
    capture_attribute_020.capture_items.new('FLOAT', "Value")
    capture_attribute_020.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_020.domain = 'FACE'

    # Node Capture Attribute.021
    capture_attribute_021 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_021.name = "Capture Attribute.021"
    capture_attribute_021.active_index = 0
    capture_attribute_021.capture_items.clear()
    capture_attribute_021.capture_items.new('FLOAT', "Value")
    capture_attribute_021.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_021.domain = 'POINT'

    # Node Capture Attribute.022
    capture_attribute_022 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_022.name = "Capture Attribute.022"
    capture_attribute_022.active_index = 0
    capture_attribute_022.capture_items.clear()
    capture_attribute_022.capture_items.new('FLOAT', "Value")
    capture_attribute_022.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_022.domain = 'FACE'

    # Node Capture Attribute.023
    capture_attribute_023 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_023.name = "Capture Attribute.023"
    capture_attribute_023.active_index = 0
    capture_attribute_023.capture_items.clear()
    capture_attribute_023.capture_items.new('FLOAT', "Value")
    capture_attribute_023.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_023.domain = 'POINT'

    # Node Capture Attribute.024
    capture_attribute_024 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_024.name = "Capture Attribute.024"
    capture_attribute_024.active_index = 0
    capture_attribute_024.capture_items.clear()
    capture_attribute_024.capture_items.new('FLOAT', "Value")
    capture_attribute_024.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_024.domain = 'FACE'

    # Node Capture Attribute.025
    capture_attribute_025 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_025.name = "Capture Attribute.025"
    capture_attribute_025.active_index = 0
    capture_attribute_025.capture_items.clear()
    capture_attribute_025.capture_items.new('FLOAT', "Value")
    capture_attribute_025.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_025.domain = 'POINT'

    # Node Capture Attribute.026
    capture_attribute_026 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_026.name = "Capture Attribute.026"
    capture_attribute_026.active_index = 0
    capture_attribute_026.capture_items.clear()
    capture_attribute_026.capture_items.new('FLOAT', "Value")
    capture_attribute_026.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_026.domain = 'FACE'

    # Node Capture Attribute.027
    capture_attribute_027 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_027.name = "Capture Attribute.027"
    capture_attribute_027.active_index = 0
    capture_attribute_027.capture_items.clear()
    capture_attribute_027.capture_items.new('FLOAT', "Value")
    capture_attribute_027.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_027.domain = 'POINT'

    # Node Capture Attribute.028
    capture_attribute_028 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_028.name = "Capture Attribute.028"
    capture_attribute_028.active_index = 0
    capture_attribute_028.capture_items.clear()
    capture_attribute_028.capture_items.new('FLOAT', "Value")
    capture_attribute_028.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_028.domain = 'FACE'

    # Node Capture Attribute.029
    capture_attribute_029 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_029.name = "Capture Attribute.029"
    capture_attribute_029.active_index = 0
    capture_attribute_029.capture_items.clear()
    capture_attribute_029.capture_items.new('FLOAT', "Value")
    capture_attribute_029.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_029.domain = 'POINT'

    # Node Capture Attribute.030
    capture_attribute_030 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_030.name = "Capture Attribute.030"
    capture_attribute_030.active_index = 0
    capture_attribute_030.capture_items.clear()
    capture_attribute_030.capture_items.new('FLOAT', "Value")
    capture_attribute_030.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_030.domain = 'FACE'

    # Node Capture Attribute.031
    capture_attribute_031 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_031.name = "Capture Attribute.031"
    capture_attribute_031.active_index = 0
    capture_attribute_031.capture_items.clear()
    capture_attribute_031.capture_items.new('FLOAT', "Value")
    capture_attribute_031.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_031.domain = 'POINT'

    # Node Capture Attribute.032
    capture_attribute_032 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_032.name = "Capture Attribute.032"
    capture_attribute_032.active_index = 0
    capture_attribute_032.capture_items.clear()
    capture_attribute_032.capture_items.new('FLOAT', "Value")
    capture_attribute_032.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_032.domain = 'FACE'

    # Node Capture Attribute.033
    capture_attribute_033 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_033.name = "Capture Attribute.033"
    capture_attribute_033.active_index = 0
    capture_attribute_033.capture_items.clear()
    capture_attribute_033.capture_items.new('FLOAT', "Value")
    capture_attribute_033.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_033.domain = 'POINT'

    # Node Capture Attribute.034
    capture_attribute_034 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_034.name = "Capture Attribute.034"
    capture_attribute_034.active_index = 0
    capture_attribute_034.capture_items.clear()
    capture_attribute_034.capture_items.new('FLOAT', "Value")
    capture_attribute_034.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_034.domain = 'FACE'

    # Node Capture Attribute.035
    capture_attribute_035 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_035.name = "Capture Attribute.035"
    capture_attribute_035.active_index = 0
    capture_attribute_035.capture_items.clear()
    capture_attribute_035.capture_items.new('FLOAT', "Value")
    capture_attribute_035.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_035.domain = 'POINT'

    # Node Capture Attribute.036
    capture_attribute_036 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_036.name = "Capture Attribute.036"
    capture_attribute_036.active_index = 0
    capture_attribute_036.capture_items.clear()
    capture_attribute_036.capture_items.new('FLOAT', "Value")
    capture_attribute_036.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_036.domain = 'FACE'

    # Node Capture Attribute.037
    capture_attribute_037 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_037.name = "Capture Attribute.037"
    capture_attribute_037.active_index = 0
    capture_attribute_037.capture_items.clear()
    capture_attribute_037.capture_items.new('FLOAT', "Value")
    capture_attribute_037.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_037.domain = 'POINT'

    # Node Capture Attribute.038
    capture_attribute_038 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_038.name = "Capture Attribute.038"
    capture_attribute_038.active_index = 0
    capture_attribute_038.capture_items.clear()
    capture_attribute_038.capture_items.new('FLOAT', "Value")
    capture_attribute_038.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_038.domain = 'FACE'

    # Node Capture Attribute.039
    capture_attribute_039 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_039.name = "Capture Attribute.039"
    capture_attribute_039.active_index = 0
    capture_attribute_039.capture_items.clear()
    capture_attribute_039.capture_items.new('FLOAT', "Value")
    capture_attribute_039.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_039.domain = 'POINT'

    # Node Capture Attribute.040
    capture_attribute_040 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_040.name = "Capture Attribute.040"
    capture_attribute_040.active_index = 0
    capture_attribute_040.capture_items.clear()
    capture_attribute_040.capture_items.new('FLOAT', "Value")
    capture_attribute_040.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_040.domain = 'FACE'

    # Node Capture Attribute.041
    capture_attribute_041 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_041.name = "Capture Attribute.041"
    capture_attribute_041.active_index = 0
    capture_attribute_041.capture_items.clear()
    capture_attribute_041.capture_items.new('FLOAT', "Value")
    capture_attribute_041.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_041.domain = 'POINT'

    # Node Capture Attribute.042
    capture_attribute_042 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_042.name = "Capture Attribute.042"
    capture_attribute_042.active_index = 0
    capture_attribute_042.capture_items.clear()
    capture_attribute_042.capture_items.new('FLOAT', "Value")
    capture_attribute_042.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_042.domain = 'FACE'

    # Node Capture Attribute.043
    capture_attribute_043 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_043.name = "Capture Attribute.043"
    capture_attribute_043.active_index = 0
    capture_attribute_043.capture_items.clear()
    capture_attribute_043.capture_items.new('FLOAT', "Value")
    capture_attribute_043.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_043.domain = 'POINT'

    # Node Capture Attribute.044
    capture_attribute_044 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_044.name = "Capture Attribute.044"
    capture_attribute_044.active_index = 0
    capture_attribute_044.capture_items.clear()
    capture_attribute_044.capture_items.new('FLOAT', "Value")
    capture_attribute_044.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_044.domain = 'FACE'

    # Node Capture Attribute.045
    capture_attribute_045 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_045.name = "Capture Attribute.045"
    capture_attribute_045.active_index = 0
    capture_attribute_045.capture_items.clear()
    capture_attribute_045.capture_items.new('FLOAT', "Value")
    capture_attribute_045.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_045.domain = 'POINT'

    # Node Capture Attribute.046
    capture_attribute_046 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_046.name = "Capture Attribute.046"
    capture_attribute_046.active_index = 0
    capture_attribute_046.capture_items.clear()
    capture_attribute_046.capture_items.new('FLOAT', "Value")
    capture_attribute_046.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_046.domain = 'FACE'

    # Node Capture Attribute.047
    capture_attribute_047 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_047.name = "Capture Attribute.047"
    capture_attribute_047.active_index = 0
    capture_attribute_047.capture_items.clear()
    capture_attribute_047.capture_items.new('FLOAT', "Value")
    capture_attribute_047.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_047.domain = 'POINT'

    # Node Capture Attribute.048
    capture_attribute_048 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_048.name = "Capture Attribute.048"
    capture_attribute_048.active_index = 0
    capture_attribute_048.capture_items.clear()
    capture_attribute_048.capture_items.new('FLOAT', "Value")
    capture_attribute_048.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_048.domain = 'FACE'

    # Node Capture Attribute.049
    capture_attribute_049 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_049.name = "Capture Attribute.049"
    capture_attribute_049.active_index = 0
    capture_attribute_049.capture_items.clear()
    capture_attribute_049.capture_items.new('FLOAT', "Value")
    capture_attribute_049.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_049.domain = 'POINT'

    # Node Capture Attribute.050
    capture_attribute_050 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_050.name = "Capture Attribute.050"
    capture_attribute_050.active_index = 0
    capture_attribute_050.capture_items.clear()
    capture_attribute_050.capture_items.new('FLOAT', "Value")
    capture_attribute_050.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_050.domain = 'FACE'

    # Node Capture Attribute.051
    capture_attribute_051 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_051.name = "Capture Attribute.051"
    capture_attribute_051.active_index = 0
    capture_attribute_051.capture_items.clear()
    capture_attribute_051.capture_items.new('FLOAT', "Value")
    capture_attribute_051.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_051.domain = 'POINT'

    # Node Capture Attribute.052
    capture_attribute_052 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_052.name = "Capture Attribute.052"
    capture_attribute_052.active_index = 0
    capture_attribute_052.capture_items.clear()
    capture_attribute_052.capture_items.new('FLOAT', "Value")
    capture_attribute_052.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_052.domain = 'FACE'

    # Node Capture Attribute.053
    capture_attribute_053 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_053.name = "Capture Attribute.053"
    capture_attribute_053.active_index = 0
    capture_attribute_053.capture_items.clear()
    capture_attribute_053.capture_items.new('FLOAT', "Value")
    capture_attribute_053.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_053.domain = 'POINT'

    # Node Capture Attribute.054
    capture_attribute_054 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_054.name = "Capture Attribute.054"
    capture_attribute_054.active_index = 0
    capture_attribute_054.capture_items.clear()
    capture_attribute_054.capture_items.new('FLOAT', "Value")
    capture_attribute_054.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_054.domain = 'FACE'

    # Node Capture Attribute.055
    capture_attribute_055 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_055.name = "Capture Attribute.055"
    capture_attribute_055.active_index = 0
    capture_attribute_055.capture_items.clear()
    capture_attribute_055.capture_items.new('FLOAT', "Value")
    capture_attribute_055.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_055.domain = 'POINT'

    # Node Capture Attribute.056
    capture_attribute_056 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_056.name = "Capture Attribute.056"
    capture_attribute_056.active_index = 0
    capture_attribute_056.capture_items.clear()
    capture_attribute_056.capture_items.new('FLOAT', "Value")
    capture_attribute_056.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_056.domain = 'FACE'

    # Node Capture Attribute.057
    capture_attribute_057 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_057.name = "Capture Attribute.057"
    capture_attribute_057.active_index = 0
    capture_attribute_057.capture_items.clear()
    capture_attribute_057.capture_items.new('FLOAT', "Value")
    capture_attribute_057.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_057.domain = 'POINT'

    # Node Capture Attribute.058
    capture_attribute_058 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_058.name = "Capture Attribute.058"
    capture_attribute_058.active_index = 0
    capture_attribute_058.capture_items.clear()
    capture_attribute_058.capture_items.new('FLOAT', "Value")
    capture_attribute_058.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_058.domain = 'FACE'

    # Node Capture Attribute.059
    capture_attribute_059 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_059.name = "Capture Attribute.059"
    capture_attribute_059.active_index = 0
    capture_attribute_059.capture_items.clear()
    capture_attribute_059.capture_items.new('FLOAT', "Value")
    capture_attribute_059.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_059.domain = 'POINT'

    # Node Capture Attribute.001
    capture_attribute_001 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_001.name = "Capture Attribute.001"
    capture_attribute_001.active_index = 0
    capture_attribute_001.capture_items.clear()
    capture_attribute_001.capture_items.new('FLOAT', "Value")
    capture_attribute_001.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_001.domain = 'POINT'

    # Node Capture Attribute.009
    capture_attribute_009 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_009.name = "Capture Attribute.009"
    capture_attribute_009.active_index = 0
    capture_attribute_009.capture_items.clear()
    capture_attribute_009.capture_items.new('FLOAT', "Value")
    capture_attribute_009.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_009.domain = 'POINT'

    # Node Capture Attribute.060
    capture_attribute_060 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_060.name = "Capture Attribute.060"
    capture_attribute_060.active_index = 0
    capture_attribute_060.capture_items.clear()
    capture_attribute_060.capture_items.new('FLOAT', "Value")
    capture_attribute_060.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_060.domain = 'FACE'

    # Node Capture Attribute.061
    capture_attribute_061 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_061.name = "Capture Attribute.061"
    capture_attribute_061.active_index = 0
    capture_attribute_061.capture_items.clear()
    capture_attribute_061.capture_items.new('FLOAT', "Value")
    capture_attribute_061.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_061.domain = 'POINT'

    # Node Capture Attribute.062
    capture_attribute_062 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_062.name = "Capture Attribute.062"
    capture_attribute_062.active_index = 0
    capture_attribute_062.capture_items.clear()
    capture_attribute_062.capture_items.new('FLOAT', "Value")
    capture_attribute_062.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_062.domain = 'FACE'

    # Node Group Output
    group_output = smooth_attribute__vector__001_1.nodes.new("NodeGroupOutput")
    group_output.label = "Outputs"
    group_output.name = "Group Output"
    group_output.is_active_output = True

    # Node Capture Attribute.063
    capture_attribute_063 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_063.name = "Capture Attribute.063"
    capture_attribute_063.active_index = 0
    capture_attribute_063.capture_items.clear()
    capture_attribute_063.capture_items.new('FLOAT', "Value")
    capture_attribute_063.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_063.domain = 'POINT'

    # Node Switch.009
    switch_009 = smooth_attribute__vector__001_1.nodes.new("GeometryNodeSwitch")
    switch_009.name = "Switch.009"
    switch_009.hide = True
    switch_009.input_type = 'VECTOR'

    # Node Math.009
    math_009 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_009.name = "Math.009"
    math_009.hide = True
    math_009.operation = 'FLOOR'
    math_009.use_clamp = False

    # Node Group Input
    group_input = smooth_attribute__vector__001_1.nodes.new("NodeGroupInput")
    group_input.label = "Inputs"
    group_input.name = "Group Input"

    # Node Group Input.001
    group_input_001 = smooth_attribute__vector__001_1.nodes.new("NodeGroupInput")
    group_input_001.label = "Inputs (Repeat Ctrl)"
    group_input_001.name = "Group Input.001"

    # Node Math.010
    math_010 = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMath")
    math_010.name = "Math.010"
    math_010.operation = 'FRACT'
    math_010.use_clamp = False

    # Node Mix
    mix = smooth_attribute__vector__001_1.nodes.new("ShaderNodeMix")
    mix.name = "Mix"
    mix.blend_type = 'MIX'
    mix.clamp_factor = True
    mix.clamp_result = False
    mix.data_type = 'RGBA'
    mix.factor_mode = 'UNIFORM'

    # Set locations
    smooth_attribute__vector__001_1.nodes["Switch.004"].location = (280.0, 40.0)
    smooth_attribute__vector__001_1.nodes["Float to Integer"].location = (-580.0, -100.0)
    smooth_attribute__vector__001_1.nodes["Math.001"].location = (-760.0, -280.0)
    smooth_attribute__vector__001_1.nodes["Float to Integer.001"].location = (-580.0, -280.0)
    smooth_attribute__vector__001_1.nodes["Math"].location = (-760.0, -100.0)
    smooth_attribute__vector__001_1.nodes["Math.003"].location = (-400.0, 60.0)
    smooth_attribute__vector__001_1.nodes["Switch.005"].location = (511.16259765625, -123.22517395019531)
    smooth_attribute__vector__001_1.nodes["Switch"].location = (-30.93896484375, 60.25517654418945)
    smooth_attribute__vector__001_1.nodes["Math.002"].location = (-760.0, -460.0)
    smooth_attribute__vector__001_1.nodes["Float to Integer.002"].location = (-580.0, -460.0)
    smooth_attribute__vector__001_1.nodes["Math.006"].location = (-400.0, -460.0)
    smooth_attribute__vector__001_1.nodes["Switch.008"].location = (1504.1309814453125, -460.0)
    smooth_attribute__vector__001_1.nodes["Switch.003"].location = (1221.03271484375, -472.413818359375)
    smooth_attribute__vector__001_1.nodes["Switch.001"].location = (183.9773406982422, -113.49845886230469)
    smooth_attribute__vector__001_1.nodes["Reroute"].location = (-926.1829223632812, -11.101415634155273)
    smooth_attribute__vector__001_1.nodes["Clamp"].location = (-1290.4813232421875, 150.13491821289062)
    smooth_attribute__vector__001_1.nodes["Math.007"].location = (-780.0000610351562, -660.0)
    smooth_attribute__vector__001_1.nodes["Switch.007"].location = (2668.213623046875, -519.9439086914062)
    smooth_attribute__vector__001_1.nodes["Float to Integer.003"].location = (-600.0, -660.0)
    smooth_attribute__vector__001_1.nodes["Switch.002"].location = (523.9078369140625, -268.25579833984375)
    smooth_attribute__vector__001_1.nodes["Switch.006"].location = (901.9539184570312, -314.6802673339844)
    smooth_attribute__vector__001_1.nodes["Reroute.002"].location = (877.3046875, -421.25177001953125)
    smooth_attribute__vector__001_1.nodes["Math.008"].location = (-420.0, -660.0)
    smooth_attribute__vector__001_1.nodes["Reroute.001"].location = (2020.0, -580.0)
    smooth_attribute__vector__001_1.nodes["Math.005"].location = (-400.0, -280.0)
    smooth_attribute__vector__001_1.nodes["Math.004"].location = (-400.0, -100.0)
    smooth_attribute__vector__001_1.nodes["Capture Attribute"].location = (-223.906005859375, 72.3424301147461)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].location = (-229.3544464111328, -90.1825942993164)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].location = (-41.693260192871094, -85.29931640625)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].location = (-231.1156768798828, -94.7545166015625)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].location = (-43.454490661621094, -89.87125396728516)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].location = (314.958740234375, -260.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].location = (313.197509765625, -265.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].location = (134.958740234375, -260.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].location = (-45.041259765625, -260.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].location = (-46.802490234375, -265.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].location = (-225.041259765625, -260.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].location = (-226.802490234375, -265.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].location = (-225.041259765625, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].location = (-226.802490234375, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].location = (-45.041259765625, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].location = (-46.802490234375, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].location = (134.958740234375, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].location = (133.197509765625, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].location = (314.958740234375, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].location = (313.197509765625, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].location = (494.9588317871094, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].location = (493.1976013183594, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].location = (674.9588623046875, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].location = (673.1976318359375, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].location = (854.9588623046875, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].location = (853.1976318359375, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].location = (1034.9588623046875, -440.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].location = (1033.1976318359375, -445.39691162109375)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].location = (-225.041259765625, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].location = (-226.802490234375, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].location = (-45.041259765625, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].location = (-46.802490234375, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].location = (134.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].location = (133.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].location = (314.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].location = (313.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].location = (494.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].location = (493.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].location = (674.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].location = (673.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].location = (850.7281494140625, -612.1317138671875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].location = (848.9669189453125, -616.7036743164062)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].location = (1034.9586181640625, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].location = (1033.1973876953125, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].location = (1187.907958984375, -616.3716430664062)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].location = (1186.146728515625, -620.943603515625)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].location = (1374.9586181640625, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].location = (1373.1973876953125, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].location = (1554.9586181640625, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].location = (1553.1973876953125, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].location = (1734.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].location = (1733.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].location = (1914.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].location = (1913.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].location = (2094.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].location = (2093.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].location = (2274.958251953125, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].location = (2273.197021484375, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].location = (-225.667236328125, 67.7704849243164)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].location = (135.24557495117188, -258.658935546875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].location = (2454.958740234375, -600.824951171875)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].location = (2453.197509765625, -605.3969116210938)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].location = (2950.75341796875, -205.6719207763672)
    smooth_attribute__vector__001_1.nodes["Group Output"].location = (3580.0, -460.0)
    smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].location = (3140.0, -220.0)
    smooth_attribute__vector__001_1.nodes["Switch.009"].location = (2880.0, -620.0)
    smooth_attribute__vector__001_1.nodes["Math.009"].location = (-1464.175537109375, 170.7461700439453)
    smooth_attribute__vector__001_1.nodes["Group Input"].location = (-1698.7301025390625, 333.69158935546875)
    smooth_attribute__vector__001_1.nodes["Group Input.001"].location = (2260.0, -800.0)
    smooth_attribute__vector__001_1.nodes["Math.010"].location = (2460.0, -800.0)
    smooth_attribute__vector__001_1.nodes["Mix"].location = (3371.772216796875, -377.4237060546875)

    # Set dimensions
    smooth_attribute__vector__001_1.nodes["Switch.004"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.004"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Float to Integer"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Float to Integer"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.001"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.001"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Float to Integer.001"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Float to Integer.001"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.003"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.003"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.005"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.005"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.002"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.002"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Float to Integer.002"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Float to Integer.002"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.006"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.006"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.008"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.008"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.003"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.003"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.001"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.001"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Reroute"].width  = 100.0
    smooth_attribute__vector__001_1.nodes["Reroute"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Clamp"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Clamp"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.007"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.007"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.007"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.007"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Float to Integer.003"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Float to Integer.003"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.002"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.002"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.006"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Switch.006"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Reroute.002"].width  = 100.0
    smooth_attribute__vector__001_1.nodes["Reroute.002"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.008"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.008"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Reroute.001"].width  = 100.0
    smooth_attribute__vector__001_1.nodes["Reroute.001"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.005"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.005"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.004"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.004"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Group Output"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Group Output"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Switch.009"].width  = 179.17578125
    smooth_attribute__vector__001_1.nodes["Switch.009"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.009"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.009"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Group Input"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Group Input"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Group Input.001"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Group Input.001"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Math.010"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Math.010"].height = 100.0

    smooth_attribute__vector__001_1.nodes["Mix"].width  = 140.0
    smooth_attribute__vector__001_1.nodes["Mix"].height = 100.0


    # Initialize smooth_attribute__vector__001_1 links

    # switch.Output -> switch_001.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.001"].inputs["False"]
    )
    # switch_001.Output -> switch_002.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.001"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.002"].inputs["False"]
    )
    # switch_002.Output -> switch_003.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.002"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.003"].inputs["False"]
    )
    # group_input.Attribute -> switch_004.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Group Input"].outputs["Attribute"],
        smooth_attribute__vector__001_1.nodes["Switch.004"].inputs["False"]
    )
    # switch_004.Output -> switch_005.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.004"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.005"].inputs["False"]
    )
    # switch_005.Output -> switch_006.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.005"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.006"].inputs["False"]
    )
    # switch_006.Output -> switch_008.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.006"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.008"].inputs["False"]
    )
    # reroute.Output -> math.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Reroute"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Math"].inputs[0]
    )
    # math.Value -> float_to_integer.Float
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Float to Integer"].inputs["Float"]
    )
    # math_001.Value -> float_to_integer_001.Float
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.001"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Float to Integer.001"].inputs["Float"]
    )
    # math_002.Value -> float_to_integer_002.Float
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.002"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Float to Integer.002"].inputs["Float"]
    )
    # reroute.Output -> math_003.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Reroute"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Math.003"].inputs[0]
    )
    # math_003.Value -> switch.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.003"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch"].inputs["Switch"]
    )
    # math_003.Value -> switch_004.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.003"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.004"].inputs["Switch"]
    )
    # float_to_integer.Integer -> math_001.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.001"].inputs[0]
    )
    # float_to_integer_001.Integer -> math_002.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer.001"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.002"].inputs[0]
    )
    # float_to_integer.Integer -> math_004.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.004"].inputs[0]
    )
    # float_to_integer_001.Integer -> math_005.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer.001"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.005"].inputs[0]
    )
    # float_to_integer_002.Integer -> math_006.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer.002"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.006"].inputs[0]
    )
    # math_004.Value -> switch_001.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.004"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.001"].inputs["Switch"]
    )
    # math_004.Value -> switch_005.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.004"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.005"].inputs["Switch"]
    )
    # math_005.Value -> switch_002.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.005"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.002"].inputs["Switch"]
    )
    # math_005.Value -> switch_006.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.005"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.006"].inputs["Switch"]
    )
    # reroute_002.Output -> switch_003.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Reroute.002"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.003"].inputs["Switch"]
    )
    # reroute_002.Output -> switch_008.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Reroute.002"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.008"].inputs["Switch"]
    )
    # group_input.Geometry -> switch.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Group Input"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Switch"].inputs["False"]
    )
    # math_007.Value -> float_to_integer_003.Float
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.007"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Float to Integer.003"].inputs["Float"]
    )
    # float_to_integer_003.Integer -> math_008.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer.003"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.008"].inputs[0]
    )
    # float_to_integer_002.Integer -> math_007.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Float to Integer.002"].outputs["Integer"],
        smooth_attribute__vector__001_1.nodes["Math.007"].inputs[0]
    )
    # reroute_001.Output -> switch_007.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Reroute.001"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.007"].inputs["Switch"]
    )
    # reroute_001.Output -> switch_009.Switch
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Reroute.001"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.009"].inputs["Switch"]
    )
    # switch_003.Output -> switch_007.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.003"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.007"].inputs["False"]
    )
    # switch_008.Output -> switch_009.False
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.008"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Switch.009"].inputs["False"]
    )
    # clamp.Result -> reroute.Input
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Clamp"].outputs["Result"],
        smooth_attribute__vector__001_1.nodes["Reroute"].inputs["Input"]
    )
    # math_008.Value -> reroute_001.Input
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.008"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Reroute.001"].inputs["Input"]
    )
    # math_006.Value -> reroute_002.Input
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.006"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Reroute.002"].inputs["Input"]
    )
    # capture_attribute.Geometry -> capture_attribute_001.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].inputs["Geometry"]
    )
    # capture_attribute.Value -> capture_attribute_001.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].inputs["Value"]
    )
    # group_input.Geometry -> capture_attribute.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Group Input"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute"].inputs["Geometry"]
    )
    # group_input.Attribute -> capture_attribute.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Group Input"].outputs["Attribute"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute"].inputs["Value"]
    )
    # capture_attribute_001.Value -> switch_004.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.004"].inputs["True"]
    )
    # capture_attribute_001.Geometry -> switch.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.001"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Switch"].inputs["True"]
    )
    # capture_attribute_002.Geometry -> capture_attribute_003.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].inputs["Geometry"]
    )
    # capture_attribute_002.Value -> capture_attribute_003.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].inputs["Value"]
    )
    # switch.Output -> capture_attribute_002.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].inputs["Geometry"]
    )
    # switch_004.Output -> capture_attribute_002.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.004"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.002"].inputs["Value"]
    )
    # capture_attribute_004.Geometry -> capture_attribute_005.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].inputs["Geometry"]
    )
    # capture_attribute_004.Value -> capture_attribute_005.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].inputs["Value"]
    )
    # capture_attribute_003.Geometry -> capture_attribute_004.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].inputs["Geometry"]
    )
    # capture_attribute_003.Value -> capture_attribute_004.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.003"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.004"].inputs["Value"]
    )
    # capture_attribute_005.Geometry -> switch_001.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Switch.001"].inputs["True"]
    )
    # capture_attribute_005.Value -> switch_005.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.005"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.005"].inputs["True"]
    )
    # capture_attribute_006.Geometry -> capture_attribute_007.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].inputs["Geometry"]
    )
    # capture_attribute_006.Value -> capture_attribute_007.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].inputs["Value"]
    )
    # capture_attribute_007.Geometry -> switch_002.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Switch.002"].inputs["True"]
    )
    # capture_attribute_007.Value -> switch_006.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.007"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.006"].inputs["True"]
    )
    # capture_attribute_008.Geometry -> capture_attribute_009.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].inputs["Geometry"]
    )
    # capture_attribute_008.Value -> capture_attribute_009.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].inputs["Value"]
    )
    # capture_attribute_009.Geometry -> capture_attribute_006.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].inputs["Geometry"]
    )
    # capture_attribute_009.Value -> capture_attribute_006.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.009"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.006"].inputs["Value"]
    )
    # capture_attribute_010.Geometry -> capture_attribute_011.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].inputs["Geometry"]
    )
    # capture_attribute_010.Value -> capture_attribute_011.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].inputs["Value"]
    )
    # capture_attribute_011.Geometry -> capture_attribute_008.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].inputs["Geometry"]
    )
    # capture_attribute_011.Value -> capture_attribute_008.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.011"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.008"].inputs["Value"]
    )
    # capture_attribute_012.Geometry -> capture_attribute_013.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].inputs["Geometry"]
    )
    # capture_attribute_012.Value -> capture_attribute_013.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].inputs["Value"]
    )
    # switch_001.Output -> capture_attribute_012.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.001"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].inputs["Geometry"]
    )
    # switch_005.Output -> capture_attribute_012.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.005"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.012"].inputs["Value"]
    )
    # capture_attribute_013.Geometry -> capture_attribute_010.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].inputs["Geometry"]
    )
    # capture_attribute_013.Value -> capture_attribute_010.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.013"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.010"].inputs["Value"]
    )
    # capture_attribute_014.Geometry -> capture_attribute_015.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].inputs["Geometry"]
    )
    # capture_attribute_014.Value -> capture_attribute_015.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].inputs["Value"]
    )
    # switch_002.Output -> capture_attribute_014.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.002"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].inputs["Geometry"]
    )
    # switch_006.Output -> capture_attribute_014.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.006"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.014"].inputs["Value"]
    )
    # capture_attribute_016.Geometry -> capture_attribute_017.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].inputs["Geometry"]
    )
    # capture_attribute_016.Value -> capture_attribute_017.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].inputs["Value"]
    )
    # capture_attribute_015.Geometry -> capture_attribute_016.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].inputs["Geometry"]
    )
    # capture_attribute_015.Value -> capture_attribute_016.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.015"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.016"].inputs["Value"]
    )
    # capture_attribute_018.Geometry -> capture_attribute_019.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].inputs["Geometry"]
    )
    # capture_attribute_018.Value -> capture_attribute_019.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].inputs["Value"]
    )
    # capture_attribute_017.Geometry -> capture_attribute_018.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].inputs["Geometry"]
    )
    # capture_attribute_017.Value -> capture_attribute_018.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.017"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.018"].inputs["Value"]
    )
    # capture_attribute_020.Geometry -> capture_attribute_021.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].inputs["Geometry"]
    )
    # capture_attribute_020.Value -> capture_attribute_021.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].inputs["Value"]
    )
    # capture_attribute_019.Geometry -> capture_attribute_020.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].inputs["Geometry"]
    )
    # capture_attribute_019.Value -> capture_attribute_020.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.019"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.020"].inputs["Value"]
    )
    # capture_attribute_022.Geometry -> capture_attribute_023.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].inputs["Geometry"]
    )
    # capture_attribute_022.Value -> capture_attribute_023.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].inputs["Value"]
    )
    # capture_attribute_021.Geometry -> capture_attribute_022.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].inputs["Geometry"]
    )
    # capture_attribute_021.Value -> capture_attribute_022.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.021"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.022"].inputs["Value"]
    )
    # capture_attribute_024.Geometry -> capture_attribute_025.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].inputs["Geometry"]
    )
    # capture_attribute_024.Value -> capture_attribute_025.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].inputs["Value"]
    )
    # capture_attribute_023.Geometry -> capture_attribute_024.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].inputs["Geometry"]
    )
    # capture_attribute_023.Value -> capture_attribute_024.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.023"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.024"].inputs["Value"]
    )
    # capture_attribute_026.Geometry -> capture_attribute_027.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].inputs["Geometry"]
    )
    # capture_attribute_026.Value -> capture_attribute_027.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].inputs["Value"]
    )
    # capture_attribute_025.Geometry -> capture_attribute_026.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].inputs["Geometry"]
    )
    # capture_attribute_025.Value -> capture_attribute_026.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.025"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.026"].inputs["Value"]
    )
    # capture_attribute_028.Geometry -> capture_attribute_029.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].inputs["Geometry"]
    )
    # capture_attribute_028.Value -> capture_attribute_029.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].inputs["Value"]
    )
    # capture_attribute_027.Geometry -> capture_attribute_028.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].inputs["Geometry"]
    )
    # capture_attribute_027.Value -> capture_attribute_028.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.027"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.028"].inputs["Value"]
    )
    # capture_attribute_029.Geometry -> switch_003.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Switch.003"].inputs["True"]
    )
    # capture_attribute_029.Value -> switch_008.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.029"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.008"].inputs["True"]
    )
    # capture_attribute_030.Geometry -> capture_attribute_031.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].inputs["Geometry"]
    )
    # capture_attribute_030.Value -> capture_attribute_031.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].inputs["Value"]
    )
    # switch_003.Output -> capture_attribute_030.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.003"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].inputs["Geometry"]
    )
    # switch_008.Output -> capture_attribute_030.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.008"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.030"].inputs["Value"]
    )
    # capture_attribute_032.Geometry -> capture_attribute_033.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].inputs["Geometry"]
    )
    # capture_attribute_032.Value -> capture_attribute_033.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].inputs["Value"]
    )
    # capture_attribute_031.Geometry -> capture_attribute_032.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].inputs["Geometry"]
    )
    # capture_attribute_031.Value -> capture_attribute_032.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.031"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.032"].inputs["Value"]
    )
    # capture_attribute_034.Geometry -> capture_attribute_035.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].inputs["Geometry"]
    )
    # capture_attribute_034.Value -> capture_attribute_035.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].inputs["Value"]
    )
    # capture_attribute_033.Geometry -> capture_attribute_034.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].inputs["Geometry"]
    )
    # capture_attribute_033.Value -> capture_attribute_034.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.033"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.034"].inputs["Value"]
    )
    # capture_attribute_036.Geometry -> capture_attribute_037.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].inputs["Geometry"]
    )
    # capture_attribute_036.Value -> capture_attribute_037.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].inputs["Value"]
    )
    # capture_attribute_035.Geometry -> capture_attribute_036.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].inputs["Geometry"]
    )
    # capture_attribute_035.Value -> capture_attribute_036.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.035"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.036"].inputs["Value"]
    )
    # capture_attribute_038.Geometry -> capture_attribute_039.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].inputs["Geometry"]
    )
    # capture_attribute_038.Value -> capture_attribute_039.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].inputs["Value"]
    )
    # capture_attribute_037.Geometry -> capture_attribute_038.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].inputs["Geometry"]
    )
    # capture_attribute_037.Value -> capture_attribute_038.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.037"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.038"].inputs["Value"]
    )
    # capture_attribute_040.Geometry -> capture_attribute_041.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].inputs["Geometry"]
    )
    # capture_attribute_040.Value -> capture_attribute_041.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].inputs["Value"]
    )
    # capture_attribute_039.Geometry -> capture_attribute_040.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].inputs["Geometry"]
    )
    # capture_attribute_039.Value -> capture_attribute_040.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.039"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.040"].inputs["Value"]
    )
    # capture_attribute_042.Geometry -> capture_attribute_043.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].inputs["Geometry"]
    )
    # capture_attribute_042.Value -> capture_attribute_043.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].inputs["Value"]
    )
    # capture_attribute_041.Geometry -> capture_attribute_042.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].inputs["Geometry"]
    )
    # capture_attribute_041.Value -> capture_attribute_042.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.041"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.042"].inputs["Value"]
    )
    # capture_attribute_044.Geometry -> capture_attribute_045.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].inputs["Geometry"]
    )
    # capture_attribute_044.Value -> capture_attribute_045.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].inputs["Value"]
    )
    # capture_attribute_043.Geometry -> capture_attribute_044.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].inputs["Geometry"]
    )
    # capture_attribute_043.Value -> capture_attribute_044.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.043"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.044"].inputs["Value"]
    )
    # capture_attribute_046.Geometry -> capture_attribute_047.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].inputs["Geometry"]
    )
    # capture_attribute_046.Value -> capture_attribute_047.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].inputs["Value"]
    )
    # capture_attribute_045.Geometry -> capture_attribute_046.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].inputs["Geometry"]
    )
    # capture_attribute_045.Value -> capture_attribute_046.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.045"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.046"].inputs["Value"]
    )
    # capture_attribute_048.Geometry -> capture_attribute_049.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].inputs["Geometry"]
    )
    # capture_attribute_048.Value -> capture_attribute_049.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].inputs["Value"]
    )
    # capture_attribute_047.Geometry -> capture_attribute_048.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].inputs["Geometry"]
    )
    # capture_attribute_047.Value -> capture_attribute_048.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.047"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.048"].inputs["Value"]
    )
    # capture_attribute_050.Geometry -> capture_attribute_051.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].inputs["Geometry"]
    )
    # capture_attribute_050.Value -> capture_attribute_051.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].inputs["Value"]
    )
    # capture_attribute_049.Geometry -> capture_attribute_050.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].inputs["Geometry"]
    )
    # capture_attribute_049.Value -> capture_attribute_050.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.049"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.050"].inputs["Value"]
    )
    # capture_attribute_052.Geometry -> capture_attribute_053.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].inputs["Geometry"]
    )
    # capture_attribute_052.Value -> capture_attribute_053.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].inputs["Value"]
    )
    # capture_attribute_051.Geometry -> capture_attribute_052.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].inputs["Geometry"]
    )
    # capture_attribute_051.Value -> capture_attribute_052.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.051"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.052"].inputs["Value"]
    )
    # capture_attribute_054.Geometry -> capture_attribute_055.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].inputs["Geometry"]
    )
    # capture_attribute_054.Value -> capture_attribute_055.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].inputs["Value"]
    )
    # capture_attribute_053.Geometry -> capture_attribute_054.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].inputs["Geometry"]
    )
    # capture_attribute_053.Value -> capture_attribute_054.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.053"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.054"].inputs["Value"]
    )
    # capture_attribute_056.Geometry -> capture_attribute_057.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].inputs["Geometry"]
    )
    # capture_attribute_056.Value -> capture_attribute_057.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].inputs["Value"]
    )
    # capture_attribute_055.Geometry -> capture_attribute_056.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].inputs["Geometry"]
    )
    # capture_attribute_055.Value -> capture_attribute_056.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.055"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.056"].inputs["Value"]
    )
    # capture_attribute_058.Geometry -> capture_attribute_059.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].inputs["Geometry"]
    )
    # capture_attribute_058.Value -> capture_attribute_059.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].inputs["Value"]
    )
    # capture_attribute_057.Geometry -> capture_attribute_058.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].inputs["Geometry"]
    )
    # capture_attribute_057.Value -> capture_attribute_058.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.057"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.058"].inputs["Value"]
    )
    # capture_attribute_060.Geometry -> capture_attribute_061.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].inputs["Geometry"]
    )
    # capture_attribute_060.Value -> capture_attribute_061.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].inputs["Value"]
    )
    # capture_attribute_059.Geometry -> capture_attribute_060.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].inputs["Geometry"]
    )
    # capture_attribute_059.Value -> capture_attribute_060.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.059"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.060"].inputs["Value"]
    )
    # capture_attribute_061.Geometry -> switch_007.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Switch.007"].inputs["True"]
    )
    # capture_attribute_061.Value -> switch_009.True
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.061"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Switch.009"].inputs["True"]
    )
    # capture_attribute_062.Geometry -> capture_attribute_063.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].inputs["Geometry"]
    )
    # capture_attribute_062.Value -> capture_attribute_063.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].inputs["Value"]
    )
    # switch_009.Output -> capture_attribute_062.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.009"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].inputs["Value"]
    )
    # switch_007.Output -> capture_attribute_062.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.007"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Capture Attribute.062"].inputs["Geometry"]
    )
    # capture_attribute_063.Geometry -> group_output.Geometry
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].outputs["Geometry"],
        smooth_attribute__vector__001_1.nodes["Group Output"].inputs["Geometry"]
    )
    # mix.Result -> group_output.Attribute
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Mix"].outputs[2],
        smooth_attribute__vector__001_1.nodes["Group Output"].inputs["Attribute"]
    )
    # switch_009.Output -> mix.A
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Switch.009"].outputs["Output"],
        smooth_attribute__vector__001_1.nodes["Mix"].inputs[6]
    )
    # group_input.Repeat -> math_009.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Group Input"].outputs["Repeat"],
        smooth_attribute__vector__001_1.nodes["Math.009"].inputs[0]
    )
    # math_009.Value -> clamp.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.009"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Clamp"].inputs["Value"]
    )
    # group_input_001.Repeat -> math_010.Value
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Group Input.001"].outputs["Repeat"],
        smooth_attribute__vector__001_1.nodes["Math.010"].inputs[0]
    )
    # capture_attribute_063.Value -> mix.B
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Capture Attribute.063"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Mix"].inputs[7]
    )
    # math_010.Value -> mix.Factor
    smooth_attribute__vector__001_1.links.new(
        smooth_attribute__vector__001_1.nodes["Math.010"].outputs["Value"],
        smooth_attribute__vector__001_1.nodes["Mix"].inputs[0]
    )

    return smooth_attribute__vector__001_1


def muscle_system_nodes_1_node_group(node_tree_names: dict[typing.Callable, str]):
    """Initialize Muscle System Nodes node group"""
    muscle_system_nodes_1 = bpy.data.node_groups.new(type='GeometryNodeTree', name="Muscle System Nodes")

    muscle_system_nodes_1.color_tag = 'NONE'
    muscle_system_nodes_1.description = ""
    muscle_system_nodes_1.default_group_node_width = 140
    muscle_system_nodes_1.color_tag = 'NONE'
    muscle_system_nodes_1.description = ""
    muscle_system_nodes_1.default_group_node_width = 140
    muscle_system_nodes_1.show_modifier_manage_panel = True

    # muscle_system_nodes_1 interface

    # Socket Output
    output_socket = muscle_system_nodes_1.interface.new_socket(name="Output", in_out='OUTPUT', socket_type='NodeSocketGeometry')
    output_socket.attribute_domain = 'POINT'
    output_socket.default_input = 'VALUE'
    output_socket.structure_type = 'AUTO'

    # Socket Geometry
    geometry_socket = muscle_system_nodes_1.interface.new_socket(name="Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
    geometry_socket.attribute_domain = 'POINT'
    geometry_socket.default_input = 'VALUE'
    geometry_socket.structure_type = 'AUTO'

    # Socket Inflation Strength
    inflation_strength_socket = muscle_system_nodes_1.interface.new_socket(name="Inflation Strength", in_out='INPUT', socket_type='NodeSocketFloat')
    inflation_strength_socket.default_value = 1.0
    inflation_strength_socket.min_value = -10000.0
    inflation_strength_socket.max_value = 10000.0
    inflation_strength_socket.subtype = 'NONE'
    inflation_strength_socket.attribute_domain = 'POINT'
    inflation_strength_socket.default_input = 'VALUE'
    inflation_strength_socket.structure_type = 'AUTO'

    # Socket Depression Strength
    depression_strength_socket = muscle_system_nodes_1.interface.new_socket(name="Depression Strength", in_out='INPUT', socket_type='NodeSocketFloat')
    depression_strength_socket.default_value = 1.0
    depression_strength_socket.min_value = -10000.0
    depression_strength_socket.max_value = 10000.0
    depression_strength_socket.subtype = 'NONE'
    depression_strength_socket.attribute_domain = 'POINT'
    depression_strength_socket.default_input = 'VALUE'
    depression_strength_socket.structure_type = 'AUTO'

    # Socket Deformation Spread
    deformation_spread_socket = muscle_system_nodes_1.interface.new_socket(name="Deformation Spread", in_out='INPUT', socket_type='NodeSocketFloat')
    deformation_spread_socket.default_value = 0.5
    deformation_spread_socket.min_value = -10000.0
    deformation_spread_socket.max_value = 10000.0
    deformation_spread_socket.subtype = 'NONE'
    deformation_spread_socket.attribute_domain = 'POINT'
    deformation_spread_socket.default_input = 'VALUE'
    deformation_spread_socket.structure_type = 'AUTO'

    # Socket Deformation Spread
    deformation_spread_socket_1 = muscle_system_nodes_1.interface.new_socket(name="Deformation Spread", in_out='INPUT', socket_type='NodeSocketFloat')
    deformation_spread_socket_1.default_value = 0.5
    deformation_spread_socket_1.min_value = -10000.0
    deformation_spread_socket_1.max_value = 10000.0
    deformation_spread_socket_1.subtype = 'NONE'
    deformation_spread_socket_1.attribute_domain = 'POINT'
    deformation_spread_socket_1.default_input = 'VALUE'
    deformation_spread_socket_1.structure_type = 'AUTO'

    # Socket Spread Weight (Vertex Group)
    spread_weight__vertex_group__socket = muscle_system_nodes_1.interface.new_socket(name="Spread Weight (Vertex Group)", in_out='INPUT', socket_type='NodeSocketFloat')
    spread_weight__vertex_group__socket.default_value = 0.5
    spread_weight__vertex_group__socket.min_value = -10000.0
    spread_weight__vertex_group__socket.max_value = 10000.0
    spread_weight__vertex_group__socket.subtype = 'NONE'
    spread_weight__vertex_group__socket.attribute_domain = 'POINT'
    spread_weight__vertex_group__socket.default_input = 'VALUE'
    spread_weight__vertex_group__socket.structure_type = 'AUTO'

    # Socket Hardness Mask (Vertex Group)
    hardness_mask__vertex_group__socket = muscle_system_nodes_1.interface.new_socket(name="Hardness Mask (Vertex Group)", in_out='INPUT', socket_type='NodeSocketFloat')
    hardness_mask__vertex_group__socket.default_value = 0.5
    hardness_mask__vertex_group__socket.min_value = -10000.0
    hardness_mask__vertex_group__socket.max_value = 10000.0
    hardness_mask__vertex_group__socket.subtype = 'NONE'
    hardness_mask__vertex_group__socket.attribute_domain = 'POINT'
    hardness_mask__vertex_group__socket.default_input = 'VALUE'
    hardness_mask__vertex_group__socket.structure_type = 'AUTO'

    # Socket Corrective Smooth Iterations
    corrective_smooth_iterations_socket = muscle_system_nodes_1.interface.new_socket(name="Corrective Smooth Iterations", in_out='INPUT', socket_type='NodeSocketBool')
    corrective_smooth_iterations_socket.default_value = False
    corrective_smooth_iterations_socket.attribute_domain = 'POINT'
    corrective_smooth_iterations_socket.default_input = 'VALUE'
    corrective_smooth_iterations_socket.structure_type = 'AUTO'

    # Socket Corrective Smooth Iterations
    corrective_smooth_iterations_socket_1 = muscle_system_nodes_1.interface.new_socket(name="Corrective Smooth Iterations", in_out='INPUT', socket_type='NodeSocketFloat')
    corrective_smooth_iterations_socket_1.default_value = 3.0
    corrective_smooth_iterations_socket_1.min_value = -3.4028234663852886e+38
    corrective_smooth_iterations_socket_1.max_value = 3.4028234663852886e+38
    corrective_smooth_iterations_socket_1.subtype = 'NONE'
    corrective_smooth_iterations_socket_1.attribute_domain = 'POINT'
    corrective_smooth_iterations_socket_1.default_input = 'VALUE'
    corrective_smooth_iterations_socket_1.structure_type = 'AUTO'

    # Socket Muscle Instances (Collection)
    muscle_instances__collection__socket = muscle_system_nodes_1.interface.new_socket(name="Muscle Instances (Collection)", in_out='INPUT', socket_type='NodeSocketCollection')
    muscle_instances__collection__socket.attribute_domain = 'POINT'
    muscle_instances__collection__socket.default_input = 'VALUE'
    muscle_instances__collection__socket.structure_type = 'AUTO'
    muscle_instances__collection__socket.optional_label = True

    # Socket Collision Surface (Object)
    collision_surface__object__socket = muscle_system_nodes_1.interface.new_socket(name="Collision Surface (Object)", in_out='INPUT', socket_type='NodeSocketObject')
    collision_surface__object__socket.attribute_domain = 'POINT'
    collision_surface__object__socket.default_input = 'VALUE'
    collision_surface__object__socket.structure_type = 'AUTO'
    collision_surface__object__socket.optional_label = True

    # Socket Protected Zone (Vertex Group)
    protected_zone__vertex_group__socket = muscle_system_nodes_1.interface.new_socket(name="Protected Zone (Vertex Group)", in_out='INPUT', socket_type='NodeSocketFloat')
    protected_zone__vertex_group__socket.default_value = 0.0
    protected_zone__vertex_group__socket.min_value = 0.0
    protected_zone__vertex_group__socket.max_value = 1.0
    protected_zone__vertex_group__socket.subtype = 'FACTOR'
    protected_zone__vertex_group__socket.attribute_domain = 'POINT'
    protected_zone__vertex_group__socket.default_input = 'VALUE'
    protected_zone__vertex_group__socket.structure_type = 'AUTO'

    # Socket Enable Phase 2
    enable_phase_2_socket = muscle_system_nodes_1.interface.new_socket(name="Enable Phase 2", in_out='INPUT', socket_type='NodeSocketBool')
    enable_phase_2_socket.default_value = True
    enable_phase_2_socket.attribute_domain = 'POINT'
    enable_phase_2_socket.default_input = 'VALUE'
    enable_phase_2_socket.structure_type = 'AUTO'

    # Socket Deformation Strength
    deformation_strength_socket = muscle_system_nodes_1.interface.new_socket(name="Deformation Strength", in_out='INPUT', socket_type='NodeSocketFloat')
    deformation_strength_socket.default_value = 1.0
    deformation_strength_socket.min_value = 0.0
    deformation_strength_socket.max_value = 10.0
    deformation_strength_socket.subtype = 'FACTOR'
    deformation_strength_socket.attribute_domain = 'POINT'
    deformation_strength_socket.default_input = 'VALUE'
    deformation_strength_socket.structure_type = 'AUTO'

    # Socket Invert Inflation
    invert_inflation_socket = muscle_system_nodes_1.interface.new_socket(name="Invert Inflation", in_out='INPUT', socket_type='NodeSocketBool')
    invert_inflation_socket.default_value = False
    invert_inflation_socket.attribute_domain = 'POINT'
    invert_inflation_socket.default_input = 'VALUE'
    invert_inflation_socket.structure_type = 'AUTO'

    # Socket Invert Depression
    invert_depression_socket = muscle_system_nodes_1.interface.new_socket(name="Invert Depression", in_out='INPUT', socket_type='NodeSocketBool')
    invert_depression_socket.default_value = False
    invert_depression_socket.attribute_domain = 'POINT'
    invert_depression_socket.default_input = 'VALUE'
    invert_depression_socket.structure_type = 'AUTO'

    # Panel Deformation
    deformation_panel = muscle_system_nodes_1.interface.new_panel("Deformation")

    # Panel Vertex Groups
    vertex_groups_panel = muscle_system_nodes_1.interface.new_panel("Vertex Groups")

    # Panel Smoothing
    smoothing_panel = muscle_system_nodes_1.interface.new_panel("Smoothing")

    # Panel Advanced
    advanced_panel = muscle_system_nodes_1.interface.new_panel("Advanced")

    # Panel Protection
    protection_panel = muscle_system_nodes_1.interface.new_panel("Protection")

    # Initialize muscle_system_nodes_1 nodes

    # Node Group Output
    group_output = muscle_system_nodes_1.nodes.new("NodeGroupOutput")
    group_output.label = "Final Output"
    group_output.name = "Group Output"
    group_output.is_active_output = True

    # Node Group Input
    group_input = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input.label = "Main Inputs"
    group_input.name = "Group Input"

    # Node Math.014
    math_014 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_014.label = "Multiply Inflation Strength"
    math_014.name = "Math.014"
    math_014.hide = True
    math_014.operation = 'MULTIPLY'
    math_014.use_clamp = False

    # Node Math.012
    math_012 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_012.label = "Multiply × 3 (Inflation)"
    math_012.name = "Math.012"
    math_012.hide = True
    math_012.operation = 'MULTIPLY'
    math_012.use_clamp = False
    # Value_001
    math_012.inputs[1].default_value = 3.0

    # Node Vector Math.001
    vector_math_001 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_001.label = "Scale Depression Vector"
    vector_math_001.name = "Vector Math.001"
    vector_math_001.hide = True
    vector_math_001.operation = 'SCALE'

    # Node Math.009
    math_009 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_009.label = "Multiply × 20 (Spread Scale)"
    math_009.name = "Math.009"
    math_009.operation = 'MULTIPLY'
    math_009.use_clamp = False
    # Value_001
    math_009.inputs[1].default_value = 20.0

    # Node Math.006
    math_006 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_006.label = "Square Root (Face Area)"
    math_006.name = "Math.006"
    math_006.operation = 'POWER'
    math_006.use_clamp = False
    # Value_001
    math_006.inputs[1].default_value = 0.5

    # Node Map Range.002
    map_range_002 = muscle_system_nodes_1.nodes.new("ShaderNodeMapRange")
    map_range_002.label = "Remap Area Ratio"
    map_range_002.name = "Map Range.002"
    map_range_002.clamp = True
    map_range_002.data_type = 'FLOAT'
    map_range_002.interpolation_type = 'LINEAR'
    # From Min
    map_range_002.inputs[1].default_value = 1.0
    # From Max
    map_range_002.inputs[2].default_value = 2.0
    # To Min
    map_range_002.inputs[3].default_value = 0.5
    # To Max
    map_range_002.inputs[4].default_value = 1.0

    # Node Face Area
    face_area = muscle_system_nodes_1.nodes.new("GeometryNodeInputMeshFaceArea")
    face_area.label = "Current Face Area"
    face_area.name = "Face Area"

    # Node Reroute.003
    reroute_003 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_003.name = "Reroute.003"
    reroute_003.socket_idname = "NodeSocketFloat"
    # Node Reroute.002
    reroute_002 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_002.name = "Reroute.002"
    reroute_002.socket_idname = "NodeSocketFloat"
    # Node Math.016
    math_016 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_016.label = "Divide (Normalize)"
    math_016.name = "Math.016"
    math_016.hide = True
    math_016.operation = 'DIVIDE'
    math_016.use_clamp = False

    # Node Reroute.006
    reroute_006 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_006.name = "Reroute.006"
    reroute_006.socket_idname = "NodeSocketFloat"
    # Node Vector Math.002
    vector_math_002 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_002.label = "Invert Normal Direction"
    vector_math_002.name = "Vector Math.002"
    vector_math_002.operation = 'SCALE'
    # Scale
    vector_math_002.inputs[3].default_value = -1.0

    # Node Reroute.001
    reroute_001 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_001.name = "Reroute.001"
    reroute_001.socket_idname = "NodeSocketGeometry"
    # Node Map Range
    map_range = muscle_system_nodes_1.nodes.new("ShaderNodeMapRange")
    map_range.label = "Remap Hardness"
    map_range.name = "Map Range"
    map_range.clamp = True
    map_range.data_type = 'FLOAT'
    map_range.interpolation_type = 'LINEAR'
    # From Min
    map_range.inputs[1].default_value = 0.0
    # From Max
    map_range.inputs[2].default_value = 1.0
    # To Min
    map_range.inputs[3].default_value = 0.5
    # To Max
    map_range.inputs[4].default_value = 1.0

    # Node Position.001
    position_001 = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    position_001.label = "Position (Raycast Src)"
    position_001.name = "Position.001"

    # Node Vector Math.004
    vector_math_004 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_004.label = "Subtract Rest from Current"
    vector_math_004.name = "Vector Math.004"
    vector_math_004.operation = 'SUBTRACT'

    # Node Math.004
    math_004 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_004.name = "Math.004"
    math_004.operation = 'MULTIPLY'
    math_004.use_clamp = False

    # Node Vector Math.006
    vector_math_006 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_006.label = "Scale Displacement"
    vector_math_006.name = "Vector Math.006"
    vector_math_006.operation = 'SCALE'

    # Node Vector Math
    vector_math = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math.label = "Dot Product (Normal Align)"
    vector_math.name = "Vector Math"
    vector_math.operation = 'DOT_PRODUCT'

    # Node Set Position.003
    set_position_003 = muscle_system_nodes_1.nodes.new("GeometryNodeSetPosition")
    set_position_003.label = "Apply Inflation Offset"
    set_position_003.name = "Set Position.003"
    # Selection
    set_position_003.inputs[1].default_value = True
    # Position
    set_position_003.inputs[2].default_value = (0.0, 0.0, 0.0)

    # Node Join Geometry
    join_geometry = muscle_system_nodes_1.nodes.new("GeometryNodeJoinGeometry")
    join_geometry.label = "Join Collider + Object Geo"
    join_geometry.name = "Join Geometry"

    # Node Raycast
    raycast = muscle_system_nodes_1.nodes.new("GeometryNodeRaycast")
    raycast.label = "Surface Raycast (Hit Normal)"
    raycast.name = "Raycast"
    raycast.data_type = 'FLOAT_VECTOR'
    # Attribute
    raycast.inputs[1].default_value = (0.0, 0.0, 0.0)
    # Interpolation
    raycast.inputs[2].default_value = 'Interpolated'
    # Ray Length
    raycast.inputs[5].default_value = 100.0

    # Node Normal.001
    normal_001 = muscle_system_nodes_1.nodes.new("GeometryNodeInputNormal")
    normal_001.label = "Mesh Normal (Dot Prod)"
    normal_001.name = "Normal.001"
    normal_001.legacy_corner_normals = True

    # Node Join Geometry.001
    join_geometry_001 = muscle_system_nodes_1.nodes.new("GeometryNodeJoinGeometry")
    join_geometry_001.label = "Join Mesh + Instance Geo"
    join_geometry_001.name = "Join Geometry.001"

    # Node Math.005
    math_005 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_005.label = "Invert Hardness (1 − val)"
    math_005.name = "Math.005"
    math_005.hide = True
    math_005.operation = 'SUBTRACT'
    math_005.use_clamp = False
    # Value
    math_005.inputs[0].default_value = 1.0

    # Node Compare
    compare = muscle_system_nodes_1.nodes.new("FunctionNodeCompare")
    compare.label = "Check Ray Hit (> thresh)"
    compare.name = "Compare"
    compare.data_type = 'FLOAT'
    compare.mode = 'ELEMENT'
    compare.operation = 'GREATER_THAN'
    # B
    compare.inputs[1].default_value = 0.009999999776482582

    # Node Boolean Math
    boolean_math = muscle_system_nodes_1.nodes.new("FunctionNodeBooleanMath")
    boolean_math.label = "AND: Hit Valid & Edge Hard"
    boolean_math.name = "Boolean Math"
    boolean_math.operation = 'AND'

    # Node Compare.002
    compare_002 = muscle_system_nodes_1.nodes.new("FunctionNodeCompare")
    compare_002.label = "Check Edge Hardness (> 0.99)"
    compare_002.name = "Compare.002"
    compare_002.data_type = 'FLOAT'
    compare_002.mode = 'ELEMENT'
    compare_002.operation = 'GREATER_THAN'
    # B
    compare_002.inputs[1].default_value = 0.9900000095367432

    # Node Edge Angle
    edge_angle = muscle_system_nodes_1.nodes.new("GeometryNodeInputMeshEdgeAngle")
    edge_angle.label = "Edge Angle Input"
    edge_angle.name = "Edge Angle"

    # Node Compare.001
    compare_001 = muscle_system_nodes_1.nodes.new("FunctionNodeCompare")
    compare_001.label = "Edge Angle < 90°"
    compare_001.name = "Compare.001"
    compare_001.data_type = 'FLOAT'
    compare_001.mode = 'ELEMENT'
    compare_001.operation = 'LESS_THAN'
    # B
    compare_001.inputs[1].default_value = 1.5709999799728394

    # Node Switch
    switch = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    switch.label = "Switch: Use Instances"
    switch.name = "Switch"
    switch.input_type = 'GEOMETRY'

    # Node Object Info
    object_info = muscle_system_nodes_1.nodes.new("GeometryNodeObjectInfo")
    object_info.label = "Collider Object Info"
    object_info.name = "Object Info"
    object_info.transform_space = 'RELATIVE'
    object_info.inputs[1].hide = True
    object_info.outputs[1].hide = True
    object_info.outputs[2].hide = True
    object_info.outputs[3].hide = True
    # As Instance
    object_info.inputs[1].default_value = False

    # Node Position.004
    position_004 = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    position_004.label = "Position (Epsilon Offset)"
    position_004.name = "Position.004"

    # Node Vector Math.009
    vector_math_009 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_009.label = "Add Epsilon to Position"
    vector_math_009.name = "Vector Math.009"
    vector_math_009.hide = True
    vector_math_009.operation = 'ADD'

    # Node Realize Instances
    realize_instances = muscle_system_nodes_1.nodes.new("GeometryNodeRealizeInstances")
    realize_instances.label = "Realize Muscle Instances"
    realize_instances.name = "Realize Instances"
    # Selection
    realize_instances.inputs[1].default_value = True
    # Realize All
    realize_instances.inputs[2].default_value = True
    # Depth
    realize_instances.inputs[3].default_value = 0

    # Node Collection Info
    collection_info = muscle_system_nodes_1.nodes.new("GeometryNodeCollectionInfo")
    collection_info.label = "Muscle Collection"
    collection_info.name = "Collection Info"
    collection_info.transform_space = 'ORIGINAL'
    # Separate Children
    collection_info.inputs[1].default_value = False
    # Reset Children
    collection_info.inputs[2].default_value = False

    # Node Normal
    normal = muscle_system_nodes_1.nodes.new("GeometryNodeInputNormal")
    normal.label = "Surface Normal (Collider)"
    normal.name = "Normal"
    normal.legacy_corner_normals = True

    # Node Vector Math.003
    vector_math_003 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_003.label = "Tiny Normal Offset (Eps)"
    vector_math_003.name = "Vector Math.003"
    vector_math_003.operation = 'SCALE'
    # Scale
    vector_math_003.inputs[3].default_value = 9.999999747378752e-06

    # Node Capture Attribute.013
    capture_attribute_013 = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_013.label = "Capture Edge Hardness (Edge)"
    capture_attribute_013.name = "Capture Attribute.013"
    capture_attribute_013.active_index = 0
    capture_attribute_013.capture_items.clear()
    capture_attribute_013.capture_items.new('FLOAT', "Value")
    capture_attribute_013.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute_013.domain = 'EDGE'

    # Node Capture Attribute.014
    capture_attribute_014 = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_014.label = "Capture Smooth Weight"
    capture_attribute_014.name = "Capture Attribute.014"
    capture_attribute_014.hide = True
    capture_attribute_014.active_index = 0
    capture_attribute_014.capture_items.clear()
    capture_attribute_014.capture_items.new('FLOAT', "Value")
    capture_attribute_014.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute_014.domain = 'POINT'

    # Node Raycast.001
    raycast_001 = muscle_system_nodes_1.nodes.new("GeometryNodeRaycast")
    raycast_001.label = "Hardness Raycast (Attr)"
    raycast_001.name = "Raycast.001"
    raycast_001.data_type = 'FLOAT'
    # Interpolation
    raycast_001.inputs[2].default_value = 'Interpolated'
    # Source Position
    raycast_001.inputs[3].default_value = (0.0, 0.0, 0.0)
    # Ray Length
    raycast_001.inputs[5].default_value = 100.0

    # Node Domain Size
    domain_size = muscle_system_nodes_1.nodes.new("GeometryNodeAttributeDomainSize")
    domain_size.label = "Mesh Vertex Count"
    domain_size.name = "Domain Size"
    domain_size.component = 'MESH'
    domain_size.outputs[1].hide = True
    domain_size.outputs[2].hide = True
    domain_size.outputs[3].hide = True
    domain_size.outputs[4].hide = True
    domain_size.outputs[5].hide = True

    # Node Vector Math.005
    vector_math_005 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_005.label = "Scale Normal by Inflation"
    vector_math_005.name = "Vector Math.005"
    vector_math_005.operation = 'SCALE'

    # Node Vector Math.008
    vector_math_008 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_008.label = "Displacement Magnitude"
    vector_math_008.name = "Vector Math.008"
    vector_math_008.operation = 'LENGTH'

    # Node Capture Attribute.012
    capture_attribute_012 = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_012.label = "Capture Rest Position (Face)"
    capture_attribute_012.name = "Capture Attribute.012"
    capture_attribute_012.active_index = 0
    capture_attribute_012.capture_items.clear()
    capture_attribute_012.capture_items.new('FLOAT', "Value")
    capture_attribute_012.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_012.domain = 'FACE'

    # Node Capture Attribute.011
    capture_attribute_011 = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_011.label = "Capture Rest Position (Point)"
    capture_attribute_011.name = "Capture Attribute.011"
    capture_attribute_011.active_index = 0
    capture_attribute_011.capture_items.clear()
    capture_attribute_011.capture_items.new('FLOAT', "Value")
    capture_attribute_011.capture_items["Value"].data_type = 'FLOAT_VECTOR'
    capture_attribute_011.domain = 'POINT'

    # Node Reroute
    reroute = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute.name = "Reroute"
    reroute.socket_idname = "NodeSocketFloat"
    # Node Capture Attribute
    capture_attribute = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute.label = "Capture Face Area (Point)"
    capture_attribute.name = "Capture Attribute"
    capture_attribute.hide = True
    capture_attribute.active_index = 0
    capture_attribute.capture_items.clear()
    capture_attribute.capture_items.new('FLOAT', "Value")
    capture_attribute.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute.domain = 'POINT'

    # Node Group
    group = muscle_system_nodes_1.nodes.new("GeometryNodeGroup")
    group.label = "Smooth Attr (Float, pre-deform)"
    group.name = "Group"
    group.node_tree = bpy.data.node_groups[node_tree_names[smooth_attribute__float__001_1_node_group]]

    # Node Math.003
    math_003 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_003.label = "Add Bias (−1.0)"
    math_003.name = "Math.003"
    math_003.hide = True
    math_003.operation = 'ADD'
    math_003.use_clamp = False
    # Value_001
    math_003.inputs[1].default_value = -1.0

    # Node Math.011
    math_011 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_011.label = "Add Bias (−1.0) [Dup]"
    math_011.name = "Math.011"
    math_011.hide = True
    math_011.operation = 'ADD'
    math_011.use_clamp = False
    # Value_001
    math_011.inputs[1].default_value = -1.0

    # Node Clamp.001
    clamp_001 = muscle_system_nodes_1.nodes.new("ShaderNodeClamp")
    clamp_001.label = "Clamp Bias (0–1000)"
    clamp_001.name = "Clamp.001"
    clamp_001.hide = True
    clamp_001.clamp_type = 'MINMAX'
    # Min
    clamp_001.inputs[1].default_value = 0.0
    # Max
    clamp_001.inputs[2].default_value = 1000.0

    # Node Clamp
    clamp = muscle_system_nodes_1.nodes.new("ShaderNodeClamp")
    clamp.label = "Clamp Bias (0–1000) [Dup]"
    clamp.name = "Clamp"
    clamp.hide = True
    clamp.clamp_type = 'MINMAX'
    # Min
    clamp.inputs[1].default_value = 0.0
    # Max
    clamp.inputs[2].default_value = 1000.0

    # Node Reroute.004
    reroute_004 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_004.name = "Reroute.004"
    reroute_004.socket_idname = "NodeSocketFloat"
    # Node Math.019
    math_019 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_019.label = "Fractional Part"
    math_019.name = "Math.019"
    math_019.operation = 'FRACT'
    math_019.use_clamp = False

    # Node Reroute.007
    reroute_007 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_007.name = "Reroute.007"
    reroute_007.socket_idname = "NodeSocketFloat"
    # Node Group.004
    group_004 = muscle_system_nodes_1.nodes.new("GeometryNodeGroup")
    group_004.label = "Smooth Attr (Float, hardness)"
    group_004.name = "Group.004"
    group_004.node_tree = bpy.data.node_groups[node_tree_names[smooth_attribute__float__001_1_node_group]]
    # Socket_4
    group_004.inputs[2].default_value = 0.9998999834060669
    # Socket_5
    group_004.inputs[3].default_value = 0

    # Node Reroute.009
    reroute_009 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_009.name = "Reroute.009"
    reroute_009.socket_idname = "NodeSocketFloat"
    # Node Reroute.008
    reroute_008 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_008.name = "Reroute.008"
    reroute_008.socket_idname = "NodeSocketFloat"
    # Node Group.001
    group_001 = muscle_system_nodes_1.nodes.new("GeometryNodeGroup")
    group_001.label = "Smooth Attr (Float, post-deform)"
    group_001.name = "Group.001"
    group_001.node_tree = bpy.data.node_groups[node_tree_names[smooth_attribute__float__001_1_node_group]]

    # Node Reroute.010
    reroute_010 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_010.name = "Reroute.010"
    reroute_010.socket_idname = "NodeSocketFloat"
    # Node Switch.003
    switch_003 = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    switch_003.label = "Switch: Corrective Smooth"
    switch_003.name = "Switch.003"
    switch_003.hide = True
    switch_003.input_type = 'GEOMETRY'

    # Node Reroute.011
    reroute_011 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_011.name = "Reroute.011"
    reroute_011.socket_idname = "NodeSocketGeometry"
    # Node Math.007
    math_007 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_007.label = "Square Root (Area)"
    math_007.name = "Math.007"
    math_007.hide = True
    math_007.operation = 'POWER'
    math_007.use_clamp = False
    # Value_001
    math_007.inputs[1].default_value = 0.5

    # Node Math.002
    math_002 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_002.label = "Square Root (Smooth)"
    math_002.name = "Math.002"
    math_002.hide = True
    math_002.operation = 'POWER'
    math_002.use_clamp = False
    # Value_001
    math_002.inputs[1].default_value = 0.5

    # Node Position.003
    position_003 = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    position_003.label = "Position (Smooth Ref)"
    position_003.name = "Position.003"

    # Node Map Range.001
    map_range_001 = muscle_system_nodes_1.nodes.new("ShaderNodeMapRange")
    map_range_001.label = "Remap Micro Offset"
    map_range_001.name = "Map Range.001"
    map_range_001.hide = True
    map_range_001.clamp = True
    map_range_001.data_type = 'FLOAT'
    map_range_001.interpolation_type = 'LINEAR'
    # From Min
    map_range_001.inputs[1].default_value = 0.0
    # From Max
    map_range_001.inputs[2].default_value = 9.999999747378752e-06
    # To Min
    map_range_001.inputs[3].default_value = 0.0
    # To Max
    map_range_001.inputs[4].default_value = 1.0

    # Node Map Range.003
    map_range_003 = muscle_system_nodes_1.nodes.new("ShaderNodeMapRange")
    map_range_003.label = "Remap Micro Offset (2)"
    map_range_003.name = "Map Range.003"
    map_range_003.hide = True
    map_range_003.clamp = True
    map_range_003.data_type = 'FLOAT'
    map_range_003.interpolation_type = 'LINEAR'
    # From Min
    map_range_003.inputs[1].default_value = 0.0
    # From Max
    map_range_003.inputs[2].default_value = 9.999999747378752e-06
    # To Min
    map_range_003.inputs[3].default_value = 0.0
    # To Max
    map_range_003.inputs[4].default_value = 1.0

    # Node Math
    math = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math.label = "Subtract Areas"
    math.name = "Math"
    math.hide = True
    math.operation = 'SUBTRACT'
    math.use_clamp = False

    # Node Math.008
    math_008 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_008.label = "Multiply Factors"
    math_008.name = "Math.008"
    math_008.hide = True
    math_008.operation = 'MULTIPLY'
    math_008.use_clamp = False

    # Node Math.001
    math_001 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_001.label = "Multiply Final Weight"
    math_001.name = "Math.001"
    math_001.hide = True
    math_001.operation = 'MULTIPLY'
    math_001.use_clamp = False

    # Node Mix.002
    mix_002 = muscle_system_nodes_1.nodes.new("ShaderNodeMix")
    mix_002.label = "Mix: Inflation/Depression"
    mix_002.name = "Mix.002"
    mix_002.hide = True
    mix_002.blend_type = 'MIX'
    mix_002.clamp_factor = True
    mix_002.clamp_result = False
    mix_002.data_type = 'RGBA'
    mix_002.factor_mode = 'UNIFORM'

    # Node Normal.002
    normal_002 = muscle_system_nodes_1.nodes.new("GeometryNodeInputNormal")
    normal_002.label = "Normal (Deformation Dir)"
    normal_002.name = "Normal.002"
    normal_002.legacy_corner_normals = True

    # Node Vector Math.007
    vector_math_007 = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    vector_math_007.label = "Scale Normal by Weight"
    vector_math_007.name = "Vector Math.007"
    vector_math_007.operation = 'SCALE'

    # Node Position
    position = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    position.label = "Current Position"
    position.name = "Position"

    # Node Mix
    mix = muscle_system_nodes_1.nodes.new("ShaderNodeMix")
    mix.label = "Mix: Hardness Mask"
    mix.name = "Mix"
    mix.hide = True
    mix.blend_type = 'MIX'
    mix.clamp_factor = True
    mix.clamp_result = False
    mix.data_type = 'RGBA'
    mix.factor_mode = 'UNIFORM'

    # Node Position.002
    position_002 = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    position_002.label = "Rest Position"
    position_002.name = "Position.002"

    # Node Group.002
    group_002 = muscle_system_nodes_1.nodes.new("GeometryNodeGroup")
    group_002.label = "Smooth Attr (Vector, position)"
    group_002.name = "Group.002"
    group_002.node_tree = bpy.data.node_groups[node_tree_names[smooth_attribute__vector__001_1_node_group]]

    # Node Math.013
    math_013 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_013.label = "Multiply (Spread)"
    math_013.name = "Math.013"
    math_013.hide = True
    math_013.operation = 'MULTIPLY'
    math_013.use_clamp = False

    # Node Set Position.005
    set_position_005 = muscle_system_nodes_1.nodes.new("GeometryNodeSetPosition")
    set_position_005.label = "Set Position (Deformation)"
    set_position_005.name = "Set Position.005"
    set_position_005.inputs[1].hide = True
    set_position_005.inputs[3].hide = True
    # Selection
    set_position_005.inputs[1].default_value = True
    # Offset
    set_position_005.inputs[3].default_value = (0.0, 0.0, 0.0)

    # Node Set Position.004
    set_position_004 = muscle_system_nodes_1.nodes.new("GeometryNodeSetPosition")
    set_position_004.label = "Set Position (Depression?)"
    set_position_004.name = "Set Position.004"
    set_position_004.inputs[1].hide = True
    set_position_004.inputs[2].hide = True
    # Selection
    set_position_004.inputs[1].default_value = True
    # Position
    set_position_004.inputs[2].default_value = (0.0, 0.0, 0.0)

    # Node Clamp.002
    clamp_002 = muscle_system_nodes_1.nodes.new("ShaderNodeClamp")
    clamp_002.label = "Clamp Weight (0–1)"
    clamp_002.name = "Clamp.002"
    clamp_002.hide = True
    clamp_002.clamp_type = 'MINMAX'
    # Min
    clamp_002.inputs[1].default_value = 0.0
    # Max
    clamp_002.inputs[2].default_value = 1.0

    # Node Math.018
    math_018 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_018.label = "Absolute Value"
    math_018.name = "Math.018"
    math_018.hide = True
    math_018.operation = 'ABSOLUTE'
    math_018.use_clamp = False

    # Node Attribute Statistic
    attribute_statistic = muscle_system_nodes_1.nodes.new("GeometryNodeAttributeStatistic")
    attribute_statistic.label = "Max Smooth Weight"
    attribute_statistic.name = "Attribute Statistic"
    attribute_statistic.hide = True
    attribute_statistic.data_type = 'FLOAT'
    attribute_statistic.domain = 'POINT'
    attribute_statistic.inputs[1].hide = True
    attribute_statistic.outputs[0].hide = True
    attribute_statistic.outputs[1].hide = True
    attribute_statistic.outputs[2].hide = True
    attribute_statistic.outputs[3].hide = True
    attribute_statistic.outputs[5].hide = True
    attribute_statistic.outputs[6].hide = True
    attribute_statistic.outputs[7].hide = True
    # Selection
    attribute_statistic.inputs[1].default_value = True

    # Node Capture Attribute.001
    capture_attribute_001 = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_001.label = "Capture Post-Deform Pos (Point)"
    capture_attribute_001.name = "Capture Attribute.001"
    capture_attribute_001.active_index = 0
    capture_attribute_001.capture_items.clear()
    capture_attribute_001.capture_items.new('FLOAT', "Value")
    capture_attribute_001.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute_001.domain = 'POINT'

    # Node Capture Attribute.002
    capture_attribute_002 = muscle_system_nodes_1.nodes.new("GeometryNodeCaptureAttribute")
    capture_attribute_002.label = "Capture Post-Deform Pos (Face)"
    capture_attribute_002.name = "Capture Attribute.002"
    capture_attribute_002.active_index = 0
    capture_attribute_002.capture_items.clear()
    capture_attribute_002.capture_items.new('FLOAT', "Value")
    capture_attribute_002.capture_items["Value"].data_type = 'FLOAT'
    capture_attribute_002.domain = 'FACE'

    # Node Reroute.005
    reroute_005 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_005.name = "Reroute.005"
    reroute_005.socket_idname = "NodeSocketGeometry"
    # Node Set Position.007
    set_position_007 = muscle_system_nodes_1.nodes.new("GeometryNodeSetPosition")
    set_position_007.label = "Set Smoothed Position"
    set_position_007.name = "Set Position.007"
    set_position_007.inputs[1].hide = True
    set_position_007.inputs[3].hide = True
    # Selection
    set_position_007.inputs[1].default_value = True
    # Offset
    set_position_007.inputs[3].default_value = (0.0, 0.0, 0.0)

    # Node Mix.001
    mix_001 = muscle_system_nodes_1.nodes.new("ShaderNodeMix")
    mix_001.label = "Mix: Smooth Positions"
    mix_001.name = "Mix.001"
    mix_001.blend_type = 'MIX'
    mix_001.clamp_factor = True
    mix_001.clamp_result = False
    mix_001.data_type = 'RGBA'
    mix_001.factor_mode = 'UNIFORM'

    # Node Math.015
    math_015 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_015.label = "Add Epsilon"
    math_015.name = "Math.015"
    math_015.hide = True
    math_015.operation = 'ADD'
    math_015.use_clamp = False
    # Value_001
    math_015.inputs[1].default_value = -9.999999974752427e-07

    # Node Set Position.006
    set_position_006 = muscle_system_nodes_1.nodes.new("GeometryNodeSetPosition")
    set_position_006.label = "Apply Corrective Smooth"
    set_position_006.name = "Set Position.006"
    set_position_006.hide = True
    # Selection
    set_position_006.inputs[1].default_value = True
    # Position
    set_position_006.inputs[2].default_value = (0.0, 0.0, 0.0)

    # Node Math.017
    math_017 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_017.label = "Logarithm (Base 1.01)"
    math_017.name = "Math.017"
    math_017.hide = True
    math_017.operation = 'LOGARITHM'
    math_017.use_clamp = False
    # Value_001
    math_017.inputs[1].default_value = 1.0099999904632568

    # Node Group.003
    group_003 = muscle_system_nodes_1.nodes.new("GeometryNodeGroup")
    group_003.label = "Corrective Smooth (Vector)"
    group_003.name = "Group.003"
    group_003.node_tree = bpy.data.node_groups[node_tree_names[smooth_attribute__vector__001_1_node_group]]

    # Node Switch.001
    switch_001 = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    switch_001.label = "Toggle Corrective Smooth"
    switch_001.name = "Switch.001"
    switch_001.input_type = 'GEOMETRY'

    # Node Math.010
    math_010 = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_010.label = "Add 2.0 (Iteration Count)"
    math_010.name = "Math.010"
    math_010.hide = True
    math_010.operation = 'ADD'
    math_010.use_clamp = False
    # Value_001
    math_010.inputs[1].default_value = 2.0

    # Node Face Area.001
    face_area_001 = muscle_system_nodes_1.nodes.new("GeometryNodeInputMeshFaceArea")
    face_area_001.label = "Rest Face Area"
    face_area_001.name = "Face Area.001"

    # Node Switch.002
    switch_002 = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    switch_002.label = "Switch: Smooth Factor Gate"
    switch_002.name = "Switch.002"
    switch_002.hide = True
    switch_002.input_type = 'FLOAT'
    # False
    switch_002.inputs[1].default_value = 0.0

    # Node Group Input_dup
    group_input_dup = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_dup.label = "Main Inputs"
    group_input_dup.name = "Group Input_dup"

    # Node Group Input_dup.001
    group_input_dup_001 = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_dup_001.label = "Main Inputs"
    group_input_dup_001.name = "Group Input_dup.001"

    # Node Group Input_dup.002
    group_input_dup_002 = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_dup_002.label = "Main Inputs"
    group_input_dup_002.name = "Group Input_dup.002"

    # Node Group Input_dup.003
    group_input_dup_003 = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_dup_003.label = "Main Inputs"
    group_input_dup_003.name = "Group Input_dup.003"

    # Node Group Input_dup.004
    group_input_dup_004 = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_dup_004.label = "Main Inputs"
    group_input_dup_004.name = "Group Input_dup.004"

    # Node Group Input_dup.005
    group_input_dup_005 = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_dup_005.label = "Main Inputs"
    group_input_dup_005.name = "Group Input_dup.005"

    # Node Object Info_dup
    object_info_dup = muscle_system_nodes_1.nodes.new("GeometryNodeObjectInfo")
    object_info_dup.label = "Collider Object Info"
    object_info_dup.name = "Object Info_dup"
    object_info_dup.transform_space = 'ORIGINAL'
    # As Instance
    object_info_dup.inputs[1].default_value = False

    # Node Normal_dup
    normal_dup = muscle_system_nodes_1.nodes.new("GeometryNodeInputNormal")
    normal_dup.label = "Surface Normal (Invert)"
    normal_dup.name = "Normal_dup"
    normal_dup.legacy_corner_normals = False

    # Node Group Input.001
    group_input_001 = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    group_input_001.label = "Main Inputs"
    group_input_001.name = "Group Input.001"

    # Node Reroute.012
    reroute_012 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_012.name = "Reroute.012"
    reroute_012.socket_idname = "NodeSocketFloat"
    # Node Reroute.013
    reroute_013 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_013.name = "Reroute.013"
    reroute_013.socket_idname = "NodeSocketGeometry"
    # Node Reroute.014
    reroute_014 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_014.name = "Reroute.014"
    reroute_014.socket_idname = "NodeSocketVector"
    # Node Reroute.015
    reroute_015 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_015.name = "Reroute.015"
    reroute_015.socket_idname = "NodeSocketFloat"
    # Node Reroute.017
    reroute_017 = muscle_system_nodes_1.nodes.new("NodeReroute")
    reroute_017.name = "Reroute.017"
    reroute_017.socket_idname = "NodeSocketGeometry"
    # Node Frame
    frame = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame.label = "🔌 Input Resolution"
    frame.name = "Frame"
    frame.use_custom_color = True
    frame.color = (0.15000000596046448, 0.25, 0.3499999940395355)
    frame.label_size = 20
    frame.shrink = True

    # Node Frame.001
    frame_001 = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame_001.label = "🎯 Collision & Raycasting"
    frame_001.name = "Frame.001"
    frame_001.use_custom_color = True
    frame_001.color = (0.3499999940395355, 0.18000000715255737, 0.18000000715255737)
    frame_001.label_size = 20
    frame_001.shrink = True

    # Node Frame.002
    frame_002 = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame_002.label = "📐 Displacement & Spread"
    frame_002.name = "Frame.002"
    frame_002.use_custom_color = True
    frame_002.color = (0.20000000298023224, 0.30000001192092896, 0.20000000298023224)
    frame_002.label_size = 20
    frame_002.shrink = True

    # Node Frame.003
    frame_003 = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame_003.label = "🔥 Deformation & Blending"
    frame_003.name = "Frame.003"
    frame_003.use_custom_color = True
    frame_003.color = (0.3499999940395355, 0.25, 0.10000000149011612)
    frame_003.label_size = 20
    frame_003.shrink = True

    # Node Frame.004
    frame_004 = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame_004.label = "🧹 Corrective Smoothing"
    frame_004.name = "Frame.004"
    frame_004.use_custom_color = True
    frame_004.color = (0.20000000298023224, 0.20000000298023224, 0.3499999940395355)
    frame_004.label_size = 20
    frame_004.shrink = True

    # Node DeformStrength_Scale
    deformstrength_scale = muscle_system_nodes_1.nodes.new("ShaderNodeVectorMath")
    deformstrength_scale.label = "Apply Deformation Strength"
    deformstrength_scale.name = "DeformStrength_Scale"
    deformstrength_scale.hide = True
    deformstrength_scale.operation = 'SCALE'

    # Node DeformStrength_Switch
    deformstrength_switch = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    deformstrength_switch.label = "Bypass Strength"
    deformstrength_switch.name = "DeformStrength_Switch"
    deformstrength_switch.input_type = 'VECTOR'

    # Node ProtectedZone_Store
    protectedzone_store = muscle_system_nodes_1.nodes.new("GeometryNodeStoreNamedAttribute")
    protectedzone_store.label = "Store Original Position"
    protectedzone_store.name = "ProtectedZone_Store"
    protectedzone_store.data_type = 'FLOAT_VECTOR'
    protectedzone_store.domain = 'POINT'
    # Selection
    protectedzone_store.inputs[1].default_value = True
    # Name
    protectedzone_store.inputs[2].default_value = ".pz_original_position"

    # Node ProtectedZone_OrigPos
    protectedzone_origpos = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    protectedzone_origpos.label = "Original Position"
    protectedzone_origpos.name = "ProtectedZone_OrigPos"

    # Node ProtectedZone_Switch_Store
    protectedzone_switch_store = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    protectedzone_switch_store.label = "Bypass Store"
    protectedzone_switch_store.name = "ProtectedZone_Switch_Store"
    protectedzone_switch_store.input_type = 'GEOMETRY'

    # Node ProtectedZone_Recall
    protectedzone_recall = muscle_system_nodes_1.nodes.new("GeometryNodeInputNamedAttribute")
    protectedzone_recall.label = "Recall Original Position"
    protectedzone_recall.name = "ProtectedZone_Recall"
    protectedzone_recall.data_type = 'FLOAT_VECTOR'
    # Name
    protectedzone_recall.inputs[0].default_value = ".pz_original_position"

    # Node ProtectedZone_DeformedPos
    protectedzone_deformedpos = muscle_system_nodes_1.nodes.new("GeometryNodeInputPosition")
    protectedzone_deformedpos.label = "Deformed Position"
    protectedzone_deformedpos.name = "ProtectedZone_DeformedPos"

    # Node ProtectedZone_Mix
    protectedzone_mix = muscle_system_nodes_1.nodes.new("ShaderNodeMix")
    protectedzone_mix.label = "Mix: Protected Zone"
    protectedzone_mix.name = "ProtectedZone_Mix"
    protectedzone_mix.blend_type = 'MIX'
    protectedzone_mix.clamp_factor = True
    protectedzone_mix.clamp_result = False
    protectedzone_mix.data_type = 'VECTOR'
    protectedzone_mix.factor_mode = 'UNIFORM'

    # Node ProtectedZone_SetPos
    protectedzone_setpos = muscle_system_nodes_1.nodes.new("GeometryNodeSetPosition")
    protectedzone_setpos.label = "Apply Protected Zone"
    protectedzone_setpos.name = "ProtectedZone_SetPos"
    # Selection
    protectedzone_setpos.inputs[1].default_value = True
    # Offset
    protectedzone_setpos.inputs[3].default_value = (0.0, 0.0, 0.0)

    # Node ProtectedZone_Cleanup
    protectedzone_cleanup = muscle_system_nodes_1.nodes.new("GeometryNodeRemoveAttribute")
    protectedzone_cleanup.label = "Clean Up Temp Attr"
    protectedzone_cleanup.name = "ProtectedZone_Cleanup"
    # Pattern Mode
    protectedzone_cleanup.inputs[1].default_value = 'Exact'
    # Name
    protectedzone_cleanup.inputs[2].default_value = ".pz_original_position"

    # Node ProtectedZone_GroupInput
    protectedzone_groupinput = muscle_system_nodes_1.nodes.new("NodeGroupInput")
    protectedzone_groupinput.label = "Protected Zone Input"
    protectedzone_groupinput.name = "ProtectedZone_GroupInput"

    # Node ProtectedZone_Mult
    protectedzone_mult = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    protectedzone_mult.label = "Enable * Weight"
    protectedzone_mult.name = "ProtectedZone_Mult"
    protectedzone_mult.operation = 'MULTIPLY'
    protectedzone_mult.use_clamp = False

    # Node ProtectedZone_Switch_Apply
    protectedzone_switch_apply = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    protectedzone_switch_apply.label = "Bypass Apply"
    protectedzone_switch_apply.name = "ProtectedZone_Switch_Apply"
    protectedzone_switch_apply.input_type = 'GEOMETRY'

    # Node Frame.005
    frame_005 = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame_005.label = "🛡️ Protected Zone"
    frame_005.name = "Frame.005"
    frame_005.use_custom_color = True
    frame_005.color = (0.10000000149011612, 0.3499999940395355, 0.30000001192092896)
    frame_005.label_size = 20
    frame_005.shrink = True

    # Node Frame.006
    frame_006 = muscle_system_nodes_1.nodes.new("NodeFrame")
    frame_006.name = "Frame.006"
    frame_006.use_custom_color = True
    frame_006.color = (0.10000000149011612, 0.3499999940395355, 0.30000001192092896)
    frame_006.label_size = 20
    frame_006.shrink = True

    # Node Switch.Invert_Surgical
    switch_invert_surgical = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    switch_invert_surgical.label = "Switch: Invert Inflation"
    switch_invert_surgical.name = "Switch.Invert_Surgical"
    switch_invert_surgical.input_type = 'FLOAT'
    # False
    switch_invert_surgical.inputs[1].default_value = 1.0
    # True
    switch_invert_surgical.inputs[2].default_value = -1.0

    # Node Math.Invert_Surgical
    math_invert_surgical = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_invert_surgical.label = "Apply Inversion"
    math_invert_surgical.name = "Math.Invert_Surgical"
    math_invert_surgical.operation = 'MULTIPLY'
    math_invert_surgical.use_clamp = False

    # Node Switch.InvertDepression_Surgical
    switch_invertdepression_surgical = muscle_system_nodes_1.nodes.new("GeometryNodeSwitch")
    switch_invertdepression_surgical.label = "Switch: Invert Depression"
    switch_invertdepression_surgical.name = "Switch.InvertDepression_Surgical"
    switch_invertdepression_surgical.input_type = 'FLOAT'
    # False
    switch_invertdepression_surgical.inputs[1].default_value = 1.0
    # True
    switch_invertdepression_surgical.inputs[2].default_value = -1.0

    # Node Math.InvertDepression_Surgical
    math_invertdepression_surgical = muscle_system_nodes_1.nodes.new("ShaderNodeMath")
    math_invertdepression_surgical.label = "Apply Inversion (Depression)"
    math_invertdepression_surgical.name = "Math.InvertDepression_Surgical"
    math_invertdepression_surgical.operation = 'MULTIPLY'
    math_invertdepression_surgical.use_clamp = False

    # Set parents
    muscle_system_nodes_1.nodes["Group Output"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["Group Input"].parent = muscle_system_nodes_1.nodes["Frame"]
    muscle_system_nodes_1.nodes["Math.014"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.012"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Vector Math.001"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.009"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.006"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Map Range.002"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Face Area"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.003"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Reroute.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.016"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.006"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Vector Math.002"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Reroute.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Map Range"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Position.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Vector Math.004"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Math.004"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Vector Math.006"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Vector Math"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Set Position.003"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Join Geometry"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Raycast"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Normal.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Join Geometry.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Math.005"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Compare"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Boolean Math"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Compare.002"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Edge Angle"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Compare.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Switch"].parent = muscle_system_nodes_1.nodes["Frame"]
    muscle_system_nodes_1.nodes["Object Info"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Position.004"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Vector Math.009"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Realize Instances"].parent = muscle_system_nodes_1.nodes["Frame"]
    muscle_system_nodes_1.nodes["Collection Info"].parent = muscle_system_nodes_1.nodes["Frame"]
    muscle_system_nodes_1.nodes["Normal"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Vector Math.003"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Capture Attribute.013"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Capture Attribute.014"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Raycast.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Domain Size"].parent = muscle_system_nodes_1.nodes["Frame"]
    muscle_system_nodes_1.nodes["Vector Math.005"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Vector Math.008"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Capture Attribute.012"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Capture Attribute.011"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Reroute"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Capture Attribute"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Group"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.003"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Math.011"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Clamp.001"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Clamp"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Reroute.004"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Math.019"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.007"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Group.004"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.009"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.008"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Group.001"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.010"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Switch.003"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.011"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.007"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Position.003"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Map Range.001"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Map Range.003"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.008"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.001"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Mix.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Normal.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Vector Math.007"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Position"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Mix"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Position.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Group.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.013"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Set Position.005"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Set Position.004"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Clamp.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.018"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Attribute Statistic"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Capture Attribute.001"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Capture Attribute.002"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Reroute.005"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Set Position.007"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Mix.001"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Math.015"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Set Position.006"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Math.017"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Group.003"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Switch.001"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Math.010"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Face Area.001"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Switch.002"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Group Input_dup"].parent = muscle_system_nodes_1.nodes["Frame"]
    muscle_system_nodes_1.nodes["Group Input_dup.001"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Group Input_dup.002"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Group Input_dup.003"].parent = muscle_system_nodes_1.nodes["Frame.002"]
    muscle_system_nodes_1.nodes["Group Input_dup.004"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Group Input_dup.005"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Object Info_dup"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Normal_dup"].parent = muscle_system_nodes_1.nodes["Frame.001"]
    muscle_system_nodes_1.nodes["Group Input.001"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Reroute.012"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Reroute.013"].parent = muscle_system_nodes_1.nodes["Frame.004"]
    muscle_system_nodes_1.nodes["Reroute.014"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.015"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["Reroute.017"].parent = muscle_system_nodes_1.nodes["Frame.003"]
    muscle_system_nodes_1.nodes["DeformStrength_Scale"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["DeformStrength_Switch"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_Store"].parent = muscle_system_nodes_1.nodes["Frame.006"]
    muscle_system_nodes_1.nodes["ProtectedZone_OrigPos"].parent = muscle_system_nodes_1.nodes["Frame.006"]
    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].parent = muscle_system_nodes_1.nodes["Frame.006"]
    muscle_system_nodes_1.nodes["ProtectedZone_Recall"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_DeformedPos"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_Mix"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_Cleanup"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_Mult"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].parent = muscle_system_nodes_1.nodes["Frame.005"]
    muscle_system_nodes_1.nodes["Frame.006"].parent = muscle_system_nodes_1.nodes["Frame.005"]

    # Set locations
    muscle_system_nodes_1.nodes["Group Output"].location = (8785.203125, -67.359130859375)
    muscle_system_nodes_1.nodes["Group Input"].location = (30.40625, -99.8052978515625)
    muscle_system_nodes_1.nodes["Math.014"].location = (236.78857421875, -830.7606201171875)
    muscle_system_nodes_1.nodes["Math.012"].location = (396.789306640625, -830.7606201171875)
    muscle_system_nodes_1.nodes["Vector Math.001"].location = (96.789306640625, -130.76068115234375)
    muscle_system_nodes_1.nodes["Math.009"].location = (376.789306640625, -630.7606811523438)
    muscle_system_nodes_1.nodes["Math.006"].location = (216.789306640625, -630.7606811523438)
    muscle_system_nodes_1.nodes["Map Range.002"].location = (1296.789306640625, -809.7606201171875)
    muscle_system_nodes_1.nodes["Face Area"].location = (56.789306640625, -730.7606201171875)
    muscle_system_nodes_1.nodes["Reroute.003"].location = (902.416015625, -736.95166015625)
    muscle_system_nodes_1.nodes["Reroute.002"].location = (476.789794921875, -550.7606811523438)
    muscle_system_nodes_1.nodes["Math.016"].location = (1581.260498046875, -69.89651489257812)
    muscle_system_nodes_1.nodes["Reroute.006"].location = (701.260498046875, -449.8965148925781)
    muscle_system_nodes_1.nodes["Vector Math.002"].location = (290.260498046875, -995.896484375)
    muscle_system_nodes_1.nodes["Reroute.001"].location = (1133.186767578125, -119.43270874023438)
    muscle_system_nodes_1.nodes["Map Range"].location = (1456.68310546875, -862.394287109375)
    muscle_system_nodes_1.nodes["Position.001"].location = (1250.260498046875, -802.3985595703125)
    muscle_system_nodes_1.nodes["Vector Math.004"].location = (1635.060546875, -695.896484375)
    muscle_system_nodes_1.nodes["Math.004"].location = (1837.24169921875, -915.88818359375)
    muscle_system_nodes_1.nodes["Vector Math.006"].location = (65.877685546875, -840.1766357421875)
    muscle_system_nodes_1.nodes["Vector Math"].location = (29.693359375, -436.1114501953125)
    muscle_system_nodes_1.nodes["Set Position.003"].location = (595.260986328125, -625.837646484375)
    muscle_system_nodes_1.nodes["Join Geometry"].location = (815.060546875, -802.692626953125)
    muscle_system_nodes_1.nodes["Raycast"].location = (1533.387939453125, -275.8965148925781)
    muscle_system_nodes_1.nodes["Normal.001"].location = (1730.2606201171875, -395.8965148925781)
    muscle_system_nodes_1.nodes["Join Geometry.001"].location = (1251.026611328125, -242.26641845703125)
    muscle_system_nodes_1.nodes["Math.005"].location = (1450.260498046875, -1115.896484375)
    muscle_system_nodes_1.nodes["Compare"].location = (195.57421875, -431.1846008300781)
    muscle_system_nodes_1.nodes["Boolean Math"].location = (401.260498046875, -348.8965148925781)
    muscle_system_nodes_1.nodes["Compare.002"].location = (201.260498046875, -268.8965148925781)
    muscle_system_nodes_1.nodes["Edge Angle"].location = (1570.260498046875, -35.896514892578125)
    muscle_system_nodes_1.nodes["Compare.001"].location = (1770.260498046875, -35.896514892578125)
    muscle_system_nodes_1.nodes["Switch"].location = (1010.56298828125, -231.28543090820312)
    muscle_system_nodes_1.nodes["Object Info"].location = (70.260498046875, -595.896484375)
    muscle_system_nodes_1.nodes["Position.004"].location = (710.260498046875, -555.896484375)
    muscle_system_nodes_1.nodes["Vector Math.009"].location = (710.260498046875, -515.8965454101562)
    muscle_system_nodes_1.nodes["Realize Instances"].location = (538.260498046875, -115.89651489257812)
    muscle_system_nodes_1.nodes["Collection Info"].location = (358.2607421875, -115.89651489257812)
    muscle_system_nodes_1.nodes["Normal"].location = (30.260498046875, -915.896484375)
    muscle_system_nodes_1.nodes["Vector Math.003"].location = (290.260498046875, -715.896484375)
    muscle_system_nodes_1.nodes["Capture Attribute.013"].location = (1950.260498046875, -75.89651489257812)
    muscle_system_nodes_1.nodes["Capture Attribute.014"].location = (1241.260498046875, -69.89651489257812)
    muscle_system_nodes_1.nodes["Raycast.001"].location = (1030.260498046875, -735.896484375)
    muscle_system_nodes_1.nodes["Domain Size"].location = (758.26025390625, -55.896514892578125)
    muscle_system_nodes_1.nodes["Vector Math.005"].location = (641.260498046875, -428.8965148925781)
    muscle_system_nodes_1.nodes["Vector Math.008"].location = (1316.789306640625, -369.76068115234375)
    muscle_system_nodes_1.nodes["Capture Attribute.012"].location = (1096.789306640625, -269.76068115234375)
    muscle_system_nodes_1.nodes["Capture Attribute.011"].location = (896.789794921875, -269.76068115234375)
    muscle_system_nodes_1.nodes["Reroute"].location = (1176.789794921875, -709.7606811523438)
    muscle_system_nodes_1.nodes["Capture Attribute"].location = (336.789306640625, -190.76058959960938)
    muscle_system_nodes_1.nodes["Group"].location = (156.19163513183594, -161.640625)
    muscle_system_nodes_1.nodes["Math.003"].location = (1376.789306640625, -509.7606201171875)
    muscle_system_nodes_1.nodes["Math.011"].location = (1376.789306640625, -689.7606811523438)
    muscle_system_nodes_1.nodes["Clamp.001"].location = (1376.789306640625, -729.7606811523438)
    muscle_system_nodes_1.nodes["Clamp"].location = (1376.789306640625, -549.7607421875)
    muscle_system_nodes_1.nodes["Reroute.004"].location = (1336.789306640625, -749.7606201171875)
    muscle_system_nodes_1.nodes["Math.019"].location = (241.260498046875, -489.8965148925781)
    muscle_system_nodes_1.nodes["Reroute.007"].location = (1461.260498046875, -768.896484375)
    muscle_system_nodes_1.nodes["Group.004"].location = (701.260498046875, -189.89651489257812)
    muscle_system_nodes_1.nodes["Reroute.009"].location = (901.260498046875, -309.8965148925781)
    muscle_system_nodes_1.nodes["Reroute.008"].location = (901.260498046875, -489.8965148925781)
    muscle_system_nodes_1.nodes["Group.001"].location = (521.260498046875, -189.89651489257812)
    muscle_system_nodes_1.nodes["Reroute.010"].location = (894.63037109375, -171.1754150390625)
    muscle_system_nodes_1.nodes["Switch.003"].location = (1056.99609375, -89.70526123046875)
    muscle_system_nodes_1.nodes["Reroute.011"].location = (697.477294921875, -120.5758056640625)
    muscle_system_nodes_1.nodes["Math.007"].location = (1148.36328125, -646.9305419921875)
    muscle_system_nodes_1.nodes["Math.002"].location = (1148.36328125, -586.9305419921875)
    muscle_system_nodes_1.nodes["Position.003"].location = (151.0546875, -649.4166259765625)
    muscle_system_nodes_1.nodes["Map Range.001"].location = (1162.925537109375, -433.1231689453125)
    muscle_system_nodes_1.nodes["Map Range.003"].location = (1152.439697265625, -505.5417785644531)
    muscle_system_nodes_1.nodes["Math"].location = (1348.36328125, -626.9305419921875)
    muscle_system_nodes_1.nodes["Math.008"].location = (1348.36328125, -666.9305419921875)
    muscle_system_nodes_1.nodes["Math.001"].location = (1348.36328125, -706.9305419921875)
    muscle_system_nodes_1.nodes["Mix.002"].location = (1370.8408203125, -499.63397216796875)
    muscle_system_nodes_1.nodes["Normal.002"].location = (1340.738525390625, -288.10345458984375)
    muscle_system_nodes_1.nodes["Vector Math.007"].location = (1597.0135498046875, -142.04794311523438)
    muscle_system_nodes_1.nodes["Position"].location = (1780.739013671875, -268.1033630371094)
    muscle_system_nodes_1.nodes["Mix"].location = (2520.738525390625, -328.10345458984375)
    muscle_system_nodes_1.nodes["Position.002"].location = (2240.738525390625, -388.1034240722656)
    muscle_system_nodes_1.nodes["Group.002"].location = (2176.09814453125, -127.391357421875)
    muscle_system_nodes_1.nodes["Math.013"].location = (942.416015625, -756.95166015625)
    muscle_system_nodes_1.nodes["Set Position.005"].location = (2800.738037109375, -108.10345458984375)
    muscle_system_nodes_1.nodes["Set Position.004"].location = (1983.480712890625, -106.40866088867188)
    muscle_system_nodes_1.nodes["Clamp.002"].location = (2800.738037109375, -68.10345458984375)
    muscle_system_nodes_1.nodes["Math.018"].location = (2220.738525390625, -68.10345458984375)
    muscle_system_nodes_1.nodes["Attribute Statistic"].location = (888.587890625, -59.73785400390625)
    muscle_system_nodes_1.nodes["Capture Attribute.001"].location = (29.738525390625, -474.10345458984375)
    muscle_system_nodes_1.nodes["Capture Attribute.002"].location = (202.5576171875, -498.4740295410156)
    muscle_system_nodes_1.nodes["Reroute.005"].location = (69.738525390625, -434.10345458984375)
    muscle_system_nodes_1.nodes["Set Position.007"].location = (784.615966796875, -468.0018310546875)
    muscle_system_nodes_1.nodes["Mix.001"].location = (676.27490234375, -566.316162109375)
    muscle_system_nodes_1.nodes["Math.015"].location = (722.4161376953125, -716.95166015625)
    muscle_system_nodes_1.nodes["Set Position.006"].location = (1580.738525390625, -108.10345458984375)
    muscle_system_nodes_1.nodes["Math.017"].location = (1800.738525390625, -48.10345458984375)
    muscle_system_nodes_1.nodes["Group.003"].location = (413.62451171875, -411.383544921875)
    muscle_system_nodes_1.nodes["Switch.001"].location = (1089.7392578125, -314.103515625)
    muscle_system_nodes_1.nodes["Math.010"].location = (1968.363037109375, -326.9305419921875)
    muscle_system_nodes_1.nodes["Face Area.001"].location = (1008.36328125, -186.93051147460938)
    muscle_system_nodes_1.nodes["Switch.002"].location = (986.74951171875, -293.980224609375)
    muscle_system_nodes_1.nodes["Group Input_dup"].location = (803.404296875, -348.4688720703125)
    muscle_system_nodes_1.nodes["Group Input_dup.001"].location = (781.44091796875, -985.6082153320312)
    muscle_system_nodes_1.nodes["Group Input_dup.002"].location = (510.3948974609375, -813.1512451171875)
    muscle_system_nodes_1.nodes["Group Input_dup.003"].location = (1389.2806396484375, -35.62310791015625)
    muscle_system_nodes_1.nodes["Group Input_dup.004"].location = (30.3846435546875, -832.1578369140625)
    muscle_system_nodes_1.nodes["Group Input_dup.005"].location = (1574.5074462890625, -346.6662902832031)
    muscle_system_nodes_1.nodes["Object Info_dup"].location = (1101.026611328125, -204.76641845703125)
    muscle_system_nodes_1.nodes["Normal_dup"].location = (1378.618896484375, -388.3965148925781)
    muscle_system_nodes_1.nodes["Group Input.001"].location = (143.34033203125, -35.8575439453125)
    muscle_system_nodes_1.nodes["Reroute.012"].location = (358.03662109375, -531.9664306640625)
    muscle_system_nodes_1.nodes["Reroute.013"].location = (964.0458984375, -457.76385498046875)
    muscle_system_nodes_1.nodes["Reroute.014"].location = (2113.919921875, -255.98342895507812)
    muscle_system_nodes_1.nodes["Reroute.015"].location = (2136.89306640625, -300.261962890625)
    muscle_system_nodes_1.nodes["Reroute.017"].location = (2544.996826171875, -155.218017578125)
    muscle_system_nodes_1.nodes["Frame"].location = (-4478.0, 475.0)
    muscle_system_nodes_1.nodes["Frame.001"].location = (-3510.0, 495.0)
    muscle_system_nodes_1.nodes["Frame.002"].location = (-1581.0, 628.0)
    muscle_system_nodes_1.nodes["Frame.003"].location = (-81.0, 569.0)
    muscle_system_nodes_1.nodes["Frame.004"].location = (3030.0, 935.0)
    muscle_system_nodes_1.nodes["DeformStrength_Scale"].location = (4995.33935546875, -398.5594482421875)
    muscle_system_nodes_1.nodes["DeformStrength_Switch"].location = (5185.6884765625, -237.286376953125)
    muscle_system_nodes_1.nodes["ProtectedZone_Store"].location = (179.921142578125, -50.260009765625)
    muscle_system_nodes_1.nodes["ProtectedZone_OrigPos"].location = (29.921142578125, -110.260009765625)
    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].location = (379.921142578125, -50.260009765625)
    muscle_system_nodes_1.nodes["ProtectedZone_Recall"].location = (7781.28271484375, -188.1304931640625)
    muscle_system_nodes_1.nodes["ProtectedZone_DeformedPos"].location = (7778.4921875, -126.733154296875)
    muscle_system_nodes_1.nodes["ProtectedZone_Mix"].location = (7977.09716796875, -96.078125)
    muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].location = (8177.09716796875, -56.078125)
    muscle_system_nodes_1.nodes["ProtectedZone_Cleanup"].location = (8357.22265625, -78.1973876953125)
    muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].location = (7585.24365234375, -185.85986328125)
    muscle_system_nodes_1.nodes["ProtectedZone_Mult"].location = (7811.19970703125, -379.1204833984375)
    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].location = (8577.09765625, -56.078125)
    muscle_system_nodes_1.nodes["Frame.005"].location = (-3024.0, 1473.0)
    muscle_system_nodes_1.nodes["Frame.006"].location = (30.0, -483.0)
    muscle_system_nodes_1.nodes["Switch.Invert_Surgical"].location = (-163.21142578125, -930.7606201171875)
    muscle_system_nodes_1.nodes["Math.Invert_Surgical"].location = (36.78857421875, -830.7606201171875)
    muscle_system_nodes_1.nodes["Switch.InvertDepression_Surgical"].location = (-303.210693359375, -230.76068115234375)
    muscle_system_nodes_1.nodes["Math.InvertDepression_Surgical"].location = (-103.210693359375, -130.76068115234375)

    # Set dimensions
    muscle_system_nodes_1.nodes["Group Output"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Output"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input"].height = 100.0

    muscle_system_nodes_1.nodes["Math.014"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.014"].height = 100.0

    muscle_system_nodes_1.nodes["Math.012"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.012"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.001"].height = 100.0

    muscle_system_nodes_1.nodes["Math.009"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.009"].height = 100.0

    muscle_system_nodes_1.nodes["Math.006"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.006"].height = 100.0

    muscle_system_nodes_1.nodes["Map Range.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Map Range.002"].height = 100.0

    muscle_system_nodes_1.nodes["Face Area"].width  = 140.0
    muscle_system_nodes_1.nodes["Face Area"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.003"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.003"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.002"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.002"].height = 100.0

    muscle_system_nodes_1.nodes["Math.016"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.016"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.006"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.006"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.002"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.001"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.001"].height = 100.0

    muscle_system_nodes_1.nodes["Map Range"].width  = 140.0
    muscle_system_nodes_1.nodes["Map Range"].height = 100.0

    muscle_system_nodes_1.nodes["Position.001"].width  = 122.87333679199219
    muscle_system_nodes_1.nodes["Position.001"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.004"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.004"].height = 100.0

    muscle_system_nodes_1.nodes["Math.004"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.004"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.006"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.006"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math"].height = 100.0

    muscle_system_nodes_1.nodes["Set Position.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Set Position.003"].height = 100.0

    muscle_system_nodes_1.nodes["Join Geometry"].width  = 140.0
    muscle_system_nodes_1.nodes["Join Geometry"].height = 100.0

    muscle_system_nodes_1.nodes["Raycast"].width  = 150.0
    muscle_system_nodes_1.nodes["Raycast"].height = 100.0

    muscle_system_nodes_1.nodes["Normal.001"].width  = 139.24774169921875
    muscle_system_nodes_1.nodes["Normal.001"].height = 100.0

    muscle_system_nodes_1.nodes["Join Geometry.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Join Geometry.001"].height = 100.0

    muscle_system_nodes_1.nodes["Math.005"].width  = 162.1867218017578
    muscle_system_nodes_1.nodes["Math.005"].height = 100.0

    muscle_system_nodes_1.nodes["Compare"].width  = 137.68174743652344
    muscle_system_nodes_1.nodes["Compare"].height = 100.0

    muscle_system_nodes_1.nodes["Boolean Math"].width  = 140.0
    muscle_system_nodes_1.nodes["Boolean Math"].height = 100.0

    muscle_system_nodes_1.nodes["Compare.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Compare.002"].height = 100.0

    muscle_system_nodes_1.nodes["Edge Angle"].width  = 140.0
    muscle_system_nodes_1.nodes["Edge Angle"].height = 100.0

    muscle_system_nodes_1.nodes["Compare.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Compare.001"].height = 100.0

    muscle_system_nodes_1.nodes["Switch"].width  = 140.0
    muscle_system_nodes_1.nodes["Switch"].height = 100.0

    muscle_system_nodes_1.nodes["Object Info"].width  = 140.0
    muscle_system_nodes_1.nodes["Object Info"].height = 100.0

    muscle_system_nodes_1.nodes["Position.004"].width  = 140.0
    muscle_system_nodes_1.nodes["Position.004"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.009"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.009"].height = 100.0

    muscle_system_nodes_1.nodes["Realize Instances"].width  = 140.0
    muscle_system_nodes_1.nodes["Realize Instances"].height = 100.0

    muscle_system_nodes_1.nodes["Collection Info"].width  = 140.0
    muscle_system_nodes_1.nodes["Collection Info"].height = 100.0

    muscle_system_nodes_1.nodes["Normal"].width  = 149.76895141601562
    muscle_system_nodes_1.nodes["Normal"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.003"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute.013"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute.013"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute.014"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute.014"].height = 100.0

    muscle_system_nodes_1.nodes["Raycast.001"].width  = 150.0
    muscle_system_nodes_1.nodes["Raycast.001"].height = 100.0

    muscle_system_nodes_1.nodes["Domain Size"].width  = 140.0
    muscle_system_nodes_1.nodes["Domain Size"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.005"].width  = 137.9169921875
    muscle_system_nodes_1.nodes["Vector Math.005"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.008"].width  = 140.0
    muscle_system_nodes_1.nodes["Vector Math.008"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute.012"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute.012"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute.011"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute.011"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute"].height = 100.0

    muscle_system_nodes_1.nodes["Group"].width  = 140.0
    muscle_system_nodes_1.nodes["Group"].height = 100.0

    muscle_system_nodes_1.nodes["Math.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.003"].height = 100.0

    muscle_system_nodes_1.nodes["Math.011"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.011"].height = 100.0

    muscle_system_nodes_1.nodes["Clamp.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Clamp.001"].height = 100.0

    muscle_system_nodes_1.nodes["Clamp"].width  = 140.0
    muscle_system_nodes_1.nodes["Clamp"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.004"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.004"].height = 100.0

    muscle_system_nodes_1.nodes["Math.019"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.019"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.007"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.007"].height = 100.0

    muscle_system_nodes_1.nodes["Group.004"].width  = 140.0
    muscle_system_nodes_1.nodes["Group.004"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.009"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.009"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.008"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.008"].height = 100.0

    muscle_system_nodes_1.nodes["Group.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Group.001"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.010"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.010"].height = 100.0

    muscle_system_nodes_1.nodes["Switch.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Switch.003"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.011"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.011"].height = 100.0

    muscle_system_nodes_1.nodes["Math.007"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.007"].height = 100.0

    muscle_system_nodes_1.nodes["Math.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.002"].height = 100.0

    muscle_system_nodes_1.nodes["Position.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Position.003"].height = 100.0

    muscle_system_nodes_1.nodes["Map Range.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Map Range.001"].height = 100.0

    muscle_system_nodes_1.nodes["Map Range.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Map Range.003"].height = 100.0

    muscle_system_nodes_1.nodes["Math"].width  = 140.0
    muscle_system_nodes_1.nodes["Math"].height = 100.0

    muscle_system_nodes_1.nodes["Math.008"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.008"].height = 100.0

    muscle_system_nodes_1.nodes["Math.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.001"].height = 100.0

    muscle_system_nodes_1.nodes["Mix.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Mix.002"].height = 100.0

    muscle_system_nodes_1.nodes["Normal.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Normal.002"].height = 100.0

    muscle_system_nodes_1.nodes["Vector Math.007"].width  = 143.62149047851562
    muscle_system_nodes_1.nodes["Vector Math.007"].height = 100.0

    muscle_system_nodes_1.nodes["Position"].width  = 140.0
    muscle_system_nodes_1.nodes["Position"].height = 100.0

    muscle_system_nodes_1.nodes["Mix"].width  = 140.0
    muscle_system_nodes_1.nodes["Mix"].height = 100.0

    muscle_system_nodes_1.nodes["Position.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Position.002"].height = 100.0

    muscle_system_nodes_1.nodes["Group.002"].width  = 249.57177734375
    muscle_system_nodes_1.nodes["Group.002"].height = 100.0

    muscle_system_nodes_1.nodes["Math.013"].width  = 150.88632202148438
    muscle_system_nodes_1.nodes["Math.013"].height = 100.0

    muscle_system_nodes_1.nodes["Set Position.005"].width  = 140.0
    muscle_system_nodes_1.nodes["Set Position.005"].height = 100.0

    muscle_system_nodes_1.nodes["Set Position.004"].width  = 140.0
    muscle_system_nodes_1.nodes["Set Position.004"].height = 100.0

    muscle_system_nodes_1.nodes["Clamp.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Clamp.002"].height = 100.0

    muscle_system_nodes_1.nodes["Math.018"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.018"].height = 100.0

    muscle_system_nodes_1.nodes["Attribute Statistic"].width  = 140.0
    muscle_system_nodes_1.nodes["Attribute Statistic"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute.001"].height = 100.0

    muscle_system_nodes_1.nodes["Capture Attribute.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Capture Attribute.002"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.005"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.005"].height = 100.0

    muscle_system_nodes_1.nodes["Set Position.007"].width  = 140.0
    muscle_system_nodes_1.nodes["Set Position.007"].height = 100.0

    muscle_system_nodes_1.nodes["Mix.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Mix.001"].height = 100.0

    muscle_system_nodes_1.nodes["Math.015"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.015"].height = 100.0

    muscle_system_nodes_1.nodes["Set Position.006"].width  = 140.0
    muscle_system_nodes_1.nodes["Set Position.006"].height = 100.0

    muscle_system_nodes_1.nodes["Math.017"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.017"].height = 100.0

    muscle_system_nodes_1.nodes["Group.003"].width  = 237.177734375
    muscle_system_nodes_1.nodes["Group.003"].height = 100.0

    muscle_system_nodes_1.nodes["Switch.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Switch.001"].height = 100.0

    muscle_system_nodes_1.nodes["Math.010"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.010"].height = 100.0

    muscle_system_nodes_1.nodes["Face Area.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Face Area.001"].height = 100.0

    muscle_system_nodes_1.nodes["Switch.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Switch.002"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input_dup"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input_dup"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input_dup.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input_dup.001"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input_dup.002"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input_dup.002"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input_dup.003"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input_dup.003"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input_dup.004"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input_dup.004"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input_dup.005"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input_dup.005"].height = 100.0

    muscle_system_nodes_1.nodes["Object Info_dup"].width  = 140.0
    muscle_system_nodes_1.nodes["Object Info_dup"].height = 100.0

    muscle_system_nodes_1.nodes["Normal_dup"].width  = 149.76895141601562
    muscle_system_nodes_1.nodes["Normal_dup"].height = 100.0

    muscle_system_nodes_1.nodes["Group Input.001"].width  = 140.0
    muscle_system_nodes_1.nodes["Group Input.001"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.012"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.012"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.013"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.013"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.014"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.014"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.015"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.015"].height = 100.0

    muscle_system_nodes_1.nodes["Reroute.017"].width  = 10.0
    muscle_system_nodes_1.nodes["Reroute.017"].height = 100.0

    muscle_system_nodes_1.nodes["Frame"].width  = 1181.0
    muscle_system_nodes_1.nodes["Frame"].height = 736.0

    muscle_system_nodes_1.nodes["Frame.001"].width  = 2120.0
    muscle_system_nodes_1.nodes["Frame.001"].height = 1374.0

    muscle_system_nodes_1.nodes["Frame.002"].width  = 1559.0
    muscle_system_nodes_1.nodes["Frame.002"].height = 1201.0

    muscle_system_nodes_1.nodes["Frame.003"].width  = 2971.0
    muscle_system_nodes_1.nodes["Frame.003"].height = 1220.0

    muscle_system_nodes_1.nodes["Frame.004"].width  = 1260.0
    muscle_system_nodes_1.nodes["Frame.004"].height = 818.0

    muscle_system_nodes_1.nodes["DeformStrength_Scale"].width  = 140.0
    muscle_system_nodes_1.nodes["DeformStrength_Scale"].height = 100.0

    muscle_system_nodes_1.nodes["DeformStrength_Switch"].width  = 140.0
    muscle_system_nodes_1.nodes["DeformStrength_Switch"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Store"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_Store"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_OrigPos"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_OrigPos"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Recall"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_Recall"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_DeformedPos"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_DeformedPos"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Mix"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_Mix"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Cleanup"].width  = 170.0
    muscle_system_nodes_1.nodes["ProtectedZone_Cleanup"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Mult"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_Mult"].height = 100.0

    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].width  = 140.0
    muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].height = 100.0

    muscle_system_nodes_1.nodes["Frame.005"].width  = 8955.0
    muscle_system_nodes_1.nodes["Frame.005"].height = 758.0

    muscle_system_nodes_1.nodes["Frame.006"].width  = 550.0
    muscle_system_nodes_1.nodes["Frame.006"].height = 245.0

    muscle_system_nodes_1.nodes["Switch.Invert_Surgical"].width  = 140.0
    muscle_system_nodes_1.nodes["Switch.Invert_Surgical"].height = 100.0

    muscle_system_nodes_1.nodes["Math.Invert_Surgical"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.Invert_Surgical"].height = 100.0

    muscle_system_nodes_1.nodes["Switch.InvertDepression_Surgical"].width  = 140.0
    muscle_system_nodes_1.nodes["Switch.InvertDepression_Surgical"].height = 100.0

    muscle_system_nodes_1.nodes["Math.InvertDepression_Surgical"].width  = 140.0
    muscle_system_nodes_1.nodes["Math.InvertDepression_Surgical"].height = 100.0


    # Initialize muscle_system_nodes_1 links

    # group.Attribute -> capture_attribute.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Capture Attribute"].inputs["Value"]
    )
    # group.Geometry -> capture_attribute.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Capture Attribute"].inputs["Geometry"]
    )
    # normal.Normal -> vector_math_003.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Normal"].outputs["Normal"],
        muscle_system_nodes_1.nodes["Vector Math.003"].inputs[0]
    )
    # map_range_002.Result -> math_014.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Map Range.002"].outputs["Result"],
        muscle_system_nodes_1.nodes["Math.014"].inputs[0]
    )
    # normal.Normal -> vector_math_002.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Normal"].outputs["Normal"],
        muscle_system_nodes_1.nodes["Vector Math.002"].inputs[0]
    )
    # math_013.Value -> map_range_002.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.013"].outputs["Value"],
        muscle_system_nodes_1.nodes["Map Range.002"].inputs["Value"]
    )
    # vector_math_002.Vector -> raycast_001.Ray Direction
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.002"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Raycast.001"].inputs["Ray Direction"]
    )
    # clamp.Result -> group.Repeat
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Clamp"].outputs["Result"],
        muscle_system_nodes_1.nodes["Group"].inputs["Repeat"]
    )
    # join_geometry_001.Geometry -> raycast.Target Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Join Geometry.001"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Raycast"].inputs["Target Geometry"]
    )
    # math_003.Value -> clamp.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.003"].outputs["Value"],
        muscle_system_nodes_1.nodes["Clamp"].inputs["Value"]
    )
    # reroute.Output -> math_003.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.003"].inputs[0]
    )
    # mix_002.Result -> mix.Factor
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Mix.002"].outputs[2],
        muscle_system_nodes_1.nodes["Mix"].inputs[0]
    )
    # mix.Result -> set_position_005.Position
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Mix"].outputs[2],
        muscle_system_nodes_1.nodes["Set Position.005"].inputs["Position"]
    )
    # math_013.Value -> reroute.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.013"].outputs["Value"],
        muscle_system_nodes_1.nodes["Reroute"].inputs["Input"]
    )
    # reroute_003.Output -> math_013.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.003"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.013"].inputs[0]
    )
    # boolean_math.Boolean -> vector_math_005.Scale
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Boolean Math"].outputs["Boolean"],
        muscle_system_nodes_1.nodes["Vector Math.005"].inputs["Scale"]
    )
    # compare.Result -> boolean_math.Boolean
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Compare"].outputs["Result"],
        muscle_system_nodes_1.nodes["Boolean Math"].inputs[1]
    )
    # compare_002.Result -> boolean_math.Boolean
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Compare.002"].outputs["Result"],
        muscle_system_nodes_1.nodes["Boolean Math"].inputs[0]
    )
    # capture_attribute_013.Value -> compare_002.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.013"].outputs["Value"],
        muscle_system_nodes_1.nodes["Compare.002"].inputs[0]
    )
    # compare_001.Result -> capture_attribute_013.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Compare.001"].outputs["Result"],
        muscle_system_nodes_1.nodes["Capture Attribute.013"].inputs["Value"]
    )
    # reroute_001.Output -> capture_attribute_013.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.001"].outputs["Output"],
        muscle_system_nodes_1.nodes["Capture Attribute.013"].inputs["Geometry"]
    )
    # edge_angle.Unsigned Angle -> compare_001.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Edge Angle"].outputs["Unsigned Angle"],
        muscle_system_nodes_1.nodes["Compare.001"].inputs[0]
    )
    # object_info.Geometry -> join_geometry_001.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Object Info"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Join Geometry.001"].inputs["Geometry"]
    )
    # raycast.Hit Normal -> vector_math.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Raycast"].outputs["Hit Normal"],
        muscle_system_nodes_1.nodes["Vector Math"].inputs[0]
    )
    # object_info.Geometry -> join_geometry.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Object Info"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Join Geometry"].inputs["Geometry"]
    )
    # realize_instances.Geometry -> switch.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Realize Instances"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Switch"].inputs["True"]
    )
    # domain_size.Point Count -> switch.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Domain Size"].outputs["Point Count"],
        muscle_system_nodes_1.nodes["Switch"].inputs["Switch"]
    )
    # realize_instances.Geometry -> domain_size.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Realize Instances"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Domain Size"].inputs["Geometry"]
    )
    # reroute_010.Output -> attribute_statistic.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.010"].outputs["Output"],
        muscle_system_nodes_1.nodes["Attribute Statistic"].inputs["Attribute"]
    )
    # collection_info.Instances -> realize_instances.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Collection Info"].outputs["Instances"],
        muscle_system_nodes_1.nodes["Realize Instances"].inputs["Geometry"]
    )
    # group_001.Geometry -> reroute_011.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.001"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Reroute.011"].inputs["Input"]
    )
    # attribute_statistic.Max -> switch_003.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Attribute Statistic"].outputs["Max"],
        muscle_system_nodes_1.nodes["Switch.003"].inputs["Switch"]
    )
    # join_geometry.Geometry -> raycast_001.Target Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Join Geometry"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Raycast.001"].inputs["Target Geometry"]
    )
    # reroute_009.Output -> reroute_010.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.009"].outputs["Output"],
        muscle_system_nodes_1.nodes["Reroute.010"].inputs["Input"]
    )
    # reroute_011.Output -> attribute_statistic.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.011"].outputs["Output"],
        muscle_system_nodes_1.nodes["Attribute Statistic"].inputs["Geometry"]
    )
    # capture_attribute_012.Value -> vector_math_001.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.012"].outputs["Value"],
        muscle_system_nodes_1.nodes["Vector Math.001"].inputs[0]
    )
    # math_013.Value -> reroute_007.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.013"].outputs["Value"],
        muscle_system_nodes_1.nodes["Reroute.007"].inputs["Input"]
    )
    # vector_math_001.Vector -> set_position_006.Offset
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.001"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Set Position.006"].inputs["Offset"]
    )
    # switch_003.Output -> capture_attribute_014.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch.003"].outputs["Output"],
        muscle_system_nodes_1.nodes["Capture Attribute.014"].inputs["Geometry"]
    )
    # reroute_011.Output -> switch_003.False
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.011"].outputs["Output"],
        muscle_system_nodes_1.nodes["Switch.003"].inputs["False"]
    )
    # capture_attribute_014.Geometry -> set_position_006.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.014"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Set Position.006"].inputs["Geometry"]
    )
    # reroute_008.Output -> reroute_009.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.008"].outputs["Output"],
        muscle_system_nodes_1.nodes["Reroute.009"].inputs["Input"]
    )
    # position_004.Position -> vector_math_009.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Position.004"].outputs["Position"],
        muscle_system_nodes_1.nodes["Vector Math.009"].inputs[0]
    )
    # math_019.Value -> reroute_008.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.019"].outputs["Value"],
        muscle_system_nodes_1.nodes["Reroute.008"].inputs["Input"]
    )
    # normal_001.Normal -> vector_math.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Normal.001"].outputs["Normal"],
        muscle_system_nodes_1.nodes["Vector Math"].inputs[1]
    )
    # group_004.Geometry -> switch_003.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.004"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Switch.003"].inputs["True"]
    )
    # reroute_009.Output -> switch_002.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.009"].outputs["Output"],
        muscle_system_nodes_1.nodes["Switch.002"].inputs["Switch"]
    )
    # math_012.Value -> math_001.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.012"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.001"].inputs[1]
    )
    # switch_002.Output -> map_range_001.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch.002"].outputs["Output"],
        muscle_system_nodes_1.nodes["Map Range.001"].inputs["Value"]
    )
    # math_014.Value -> math_012.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.014"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.012"].inputs[0]
    )
    # group_004.Attribute -> switch_002.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.004"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Switch.002"].inputs["True"]
    )
    # vector_math_009.Vector -> raycast.Source Position
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.009"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Raycast"].inputs["Source Position"]
    )
    # reroute_007.Output -> math_019.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.007"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.019"].inputs[0]
    )
    # vector_math_003.Vector -> vector_math_009.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.003"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Vector Math.009"].inputs[1]
    )
    # reroute_006.Output -> map_range_003.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.006"].outputs["Output"],
        muscle_system_nodes_1.nodes["Map Range.003"].inputs["Value"]
    )
    # reroute_015.Output -> group_002.Repeat
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.015"].outputs["Output"],
        muscle_system_nodes_1.nodes["Group.002"].inputs["Repeat"]
    )
    # map_range_001.Result -> mix_002.B
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Map Range.001"].outputs["Result"],
        muscle_system_nodes_1.nodes["Mix.002"].inputs[7]
    )
    # group_001.Attribute -> group_004.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.001"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Group.004"].inputs["Attribute"]
    )
    # vector_math_005.Vector -> capture_attribute_011.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.005"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Capture Attribute.011"].inputs["Value"]
    )
    # vector_math.Value -> compare.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math"].outputs["Value"],
        muscle_system_nodes_1.nodes["Compare"].inputs[0]
    )
    # reroute_008.Output -> mix_002.Factor
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.008"].outputs["Output"],
        muscle_system_nodes_1.nodes["Mix.002"].inputs[0]
    )
    # math_001.Value -> vector_math_007.Scale
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.001"].outputs["Value"],
        muscle_system_nodes_1.nodes["Vector Math.007"].inputs["Scale"]
    )
    # map_range_003.Result -> mix_002.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Map Range.003"].outputs["Result"],
        muscle_system_nodes_1.nodes["Mix.002"].inputs[6]
    )
    # group_002.Attribute -> mix.B
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.002"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Mix"].inputs[7]
    )
    # group_001.Attribute -> reroute_006.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.001"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Reroute.006"].inputs["Input"]
    )
    # reroute_014.Output -> group_002.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.014"].outputs["Output"],
        muscle_system_nodes_1.nodes["Group.002"].inputs["Attribute"]
    )
    # group_001.Geometry -> group_004.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.001"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Group.004"].inputs["Geometry"]
    )
    # set_position_004.Geometry -> group_002.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Set Position.004"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Group.002"].inputs["Geometry"]
    )
    # math_018.Value -> clamp_002.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.018"].outputs["Value"],
        muscle_system_nodes_1.nodes["Clamp.002"].inputs["Value"]
    )
    # map_range.Result -> math_004.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Map Range"].outputs["Result"],
        muscle_system_nodes_1.nodes["Math.004"].inputs[0]
    )
    # capture_attribute_002.Value -> mix_001.Factor
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.002"].outputs["Value"],
        muscle_system_nodes_1.nodes["Mix.001"].inputs[0]
    )
    # math_005.Value -> math_004.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.005"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.004"].inputs[1]
    )
    # clamp_002.Result -> capture_attribute_001.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Clamp.002"].outputs["Result"],
        muscle_system_nodes_1.nodes["Capture Attribute.001"].inputs["Value"]
    )
    # group.Attribute -> reroute_002.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Reroute.002"].inputs["Input"]
    )
    # capture_attribute_001.Value -> capture_attribute_002.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.001"].outputs["Value"],
        muscle_system_nodes_1.nodes["Capture Attribute.002"].inputs["Value"]
    )
    # reroute.Output -> group_001.Repeat
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute"].outputs["Output"],
        muscle_system_nodes_1.nodes["Group.001"].inputs["Repeat"]
    )
    # capture_attribute_001.Geometry -> capture_attribute_002.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.001"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Capture Attribute.002"].inputs["Geometry"]
    )
    # position_002.Position -> mix.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Position.002"].outputs["Position"],
        muscle_system_nodes_1.nodes["Mix"].inputs[6]
    )
    # set_position_005.Geometry -> capture_attribute_001.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Set Position.005"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Capture Attribute.001"].inputs["Geometry"]
    )
    # capture_attribute_011.Value -> capture_attribute_012.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.011"].outputs["Value"],
        muscle_system_nodes_1.nodes["Capture Attribute.012"].inputs["Value"]
    )
    # set_position_005.Geometry -> reroute_005.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Set Position.005"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Reroute.005"].inputs["Input"]
    )
    # capture_attribute_012.Value -> vector_math_008.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.012"].outputs["Value"],
        muscle_system_nodes_1.nodes["Vector Math.008"].inputs[0]
    )
    # capture_attribute_011.Geometry -> capture_attribute_012.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.011"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Capture Attribute.012"].inputs["Geometry"]
    )
    # reroute_005.Output -> switch_001.False
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.005"].outputs["Output"],
        muscle_system_nodes_1.nodes["Switch.001"].inputs["False"]
    )
    # capture_attribute_013.Geometry -> capture_attribute_011.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.013"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Capture Attribute.011"].inputs["Geometry"]
    )
    # reroute_017.Output -> set_position_005.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.017"].outputs["Output"],
        muscle_system_nodes_1.nodes["Set Position.005"].inputs["Geometry"]
    )
    # math_006.Value -> math_009.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.006"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.009"].inputs[0]
    )
    # math_017.Value -> math_018.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.017"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.018"].inputs[0]
    )
    # face_area.Area -> math_006.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Face Area"].outputs["Area"],
        muscle_system_nodes_1.nodes["Math.006"].inputs[0]
    )
    # math_016.Value -> math_017.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.016"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.017"].inputs[0]
    )
    # raycast_001.Attribute -> map_range.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Raycast.001"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Map Range"].inputs["Value"]
    )
    # face_area_001.Area -> math_016.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Face Area.001"].outputs["Area"],
        muscle_system_nodes_1.nodes["Math.016"].inputs[1]
    )
    # capture_attribute_012.Geometry -> group.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.012"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Group"].inputs["Geometry"]
    )
    # capture_attribute_014.Value -> math_016.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.014"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.016"].inputs[0]
    )
    # vector_math_008.Value -> group.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.008"].outputs["Value"],
        muscle_system_nodes_1.nodes["Group"].inputs["Attribute"]
    )
    # face_area_001.Area -> capture_attribute_014.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Face Area.001"].outputs["Area"],
        muscle_system_nodes_1.nodes["Capture Attribute.014"].inputs["Value"]
    )
    # capture_attribute.Geometry -> group_001.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Group.001"].inputs["Geometry"]
    )
    # mix_001.Result -> set_position_007.Position
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Mix.001"].outputs[2],
        muscle_system_nodes_1.nodes["Set Position.007"].inputs["Position"]
    )
    # group_003.Attribute -> mix_001.B
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.003"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["Mix.001"].inputs[7]
    )
    # reroute_002.Output -> math_007.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.002"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.007"].inputs[0]
    )
    # position_003.Position -> mix_001.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Position.003"].outputs["Position"],
        muscle_system_nodes_1.nodes["Mix.001"].inputs[6]
    )
    # reroute_006.Output -> math_002.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.006"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.002"].inputs[0]
    )
    # position_003.Position -> group_003.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Position.003"].outputs["Position"],
        muscle_system_nodes_1.nodes["Group.003"].inputs["Attribute"]
    )
    # math_007.Value -> math.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.007"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math"].inputs[1]
    )
    # capture_attribute_002.Geometry -> group_003.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute.002"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Group.003"].inputs["Geometry"]
    )
    # math_004.Value -> vector_math_006.Scale
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.004"].outputs["Value"],
        muscle_system_nodes_1.nodes["Vector Math.006"].inputs["Scale"]
    )
    # math_011.Value -> clamp_001.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.011"].outputs["Value"],
        muscle_system_nodes_1.nodes["Clamp.001"].inputs["Value"]
    )
    # raycast_001.Hit Position -> vector_math_004.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Raycast.001"].outputs["Hit Position"],
        muscle_system_nodes_1.nodes["Vector Math.004"].inputs[0]
    )
    # reroute_004.Output -> group_001.Repeatmax
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.004"].outputs["Output"],
        muscle_system_nodes_1.nodes["Group.001"].inputs["Repeatmax"]
    )
    # position_001.Position -> vector_math_004.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Position.001"].outputs["Position"],
        muscle_system_nodes_1.nodes["Vector Math.004"].inputs[1]
    )
    # reroute_003.Output -> reroute_004.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.003"].outputs["Output"],
        muscle_system_nodes_1.nodes["Reroute.004"].inputs["Input"]
    )
    # set_position_006.Geometry -> set_position_004.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Set Position.006"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Set Position.004"].inputs["Geometry"]
    )
    # math_008.Value -> math_001.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.008"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.001"].inputs[0]
    )
    # math_015.Value -> reroute_003.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.015"].outputs["Value"],
        muscle_system_nodes_1.nodes["Reroute.003"].inputs["Input"]
    )
    # normal_002.Normal -> vector_math_007.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Normal.002"].outputs["Normal"],
        muscle_system_nodes_1.nodes["Vector Math.007"].inputs[0]
    )
    # clamp_001.Result -> group.Repeatmax
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Clamp.001"].outputs["Result"],
        muscle_system_nodes_1.nodes["Group"].inputs["Repeatmax"]
    )
    # math_002.Value -> math.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.002"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math"].inputs[0]
    )
    # reroute_004.Output -> math_011.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.004"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.011"].inputs[0]
    )
    # vector_math_006.Vector -> vector_math_005.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.006"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Vector Math.005"].inputs[0]
    )
    # math.Value -> math_008.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.008"].inputs[0]
    )
    # vector_math_004.Vector -> vector_math_006.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.004"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Vector Math.006"].inputs[0]
    )
    # math_009.Value -> math_008.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.009"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.008"].inputs[1]
    )
    # vector_math_003.Vector -> set_position_003.Offset
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.003"].outputs["Vector"],
        muscle_system_nodes_1.nodes["Set Position.003"].inputs["Offset"]
    )
    # capture_attribute.Value -> group_001.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Capture Attribute"].outputs["Value"],
        muscle_system_nodes_1.nodes["Group.001"].inputs["Attribute"]
    )
    # group_input.Muscle Instances (Collection) -> collection_info.Collection
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input"].outputs["Muscle Instances (Collection)"],
        muscle_system_nodes_1.nodes["Collection Info"].inputs["Collection"]
    )
    # group_input_dup.Geometry -> switch.False
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Switch"].inputs["False"]
    )
    # group_input_dup.Collision Surface (Object) -> object_info.Object
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup"].outputs["Collision Surface (Object)"],
        muscle_system_nodes_1.nodes["Object Info"].inputs["Object"]
    )
    # group_input_dup_001.Hardness Mask (Vertex Group) -> math_005.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.001"].outputs["Hardness Mask (Vertex Group)"],
        muscle_system_nodes_1.nodes["Math.005"].inputs[1]
    )
    # group_input_dup_001.Hardness Mask (Vertex Group) -> raycast_001.Attribute
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.001"].outputs["Hardness Mask (Vertex Group)"],
        muscle_system_nodes_1.nodes["Raycast.001"].inputs["Attribute"]
    )
    # group_input_dup_002.Deformation Spread -> math_015.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.002"].outputs[4],
        muscle_system_nodes_1.nodes["Math.015"].inputs[0]
    )
    # group_input_dup_002.Spread Weight (Vertex Group) -> math_013.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.002"].outputs["Spread Weight (Vertex Group)"],
        muscle_system_nodes_1.nodes["Math.013"].inputs[1]
    )
    # group_input_dup_005.Deformation Spread -> math_010.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.005"].outputs[3],
        muscle_system_nodes_1.nodes["Math.010"].inputs[0]
    )
    # normal_dup.Normal -> raycast.Ray Direction
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Normal_dup"].outputs["Normal"],
        muscle_system_nodes_1.nodes["Raycast"].inputs["Ray Direction"]
    )
    # reroute_012.Output -> group_003.Repeat
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.012"].outputs["Output"],
        muscle_system_nodes_1.nodes["Group.003"].inputs["Repeat"]
    )
    # group_input_001.Corrective Smooth Iterations -> switch_001.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input.001"].outputs[7],
        muscle_system_nodes_1.nodes["Switch.001"].inputs["Switch"]
    )
    # group_input_001.Corrective Smooth Iterations -> reroute_012.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input.001"].outputs[8],
        muscle_system_nodes_1.nodes["Reroute.012"].inputs["Input"]
    )
    # group_003.Geometry -> set_position_007.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.003"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Set Position.007"].inputs["Geometry"]
    )
    # reroute_013.Output -> switch_001.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.013"].outputs["Output"],
        muscle_system_nodes_1.nodes["Switch.001"].inputs["True"]
    )
    # set_position_007.Geometry -> reroute_013.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Set Position.007"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Reroute.013"].inputs["Input"]
    )
    # position.Position -> reroute_014.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Position"].outputs["Position"],
        muscle_system_nodes_1.nodes["Reroute.014"].inputs["Input"]
    )
    # math_010.Value -> reroute_015.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.010"].outputs["Value"],
        muscle_system_nodes_1.nodes["Reroute.015"].inputs["Input"]
    )
    # group_002.Geometry -> reroute_017.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group.002"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Reroute.017"].inputs["Input"]
    )
    # vector_math_007.Vector -> deformstrength_switch.False
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.007"].outputs["Vector"],
        muscle_system_nodes_1.nodes["DeformStrength_Switch"].inputs["False"]
    )
    # vector_math_007.Vector -> deformstrength_scale.Vector
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Vector Math.007"].outputs["Vector"],
        muscle_system_nodes_1.nodes["DeformStrength_Scale"].inputs[0]
    )
    # group_input_dup_005.Deformation Strength -> deformstrength_scale.Scale
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.005"].outputs["Deformation Strength"],
        muscle_system_nodes_1.nodes["DeformStrength_Scale"].inputs["Scale"]
    )
    # deformstrength_scale.Vector -> deformstrength_switch.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["DeformStrength_Scale"].outputs["Vector"],
        muscle_system_nodes_1.nodes["DeformStrength_Switch"].inputs["True"]
    )
    # deformstrength_switch.Output -> set_position_004.Offset
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["DeformStrength_Switch"].outputs["Output"],
        muscle_system_nodes_1.nodes["Set Position.004"].inputs["Offset"]
    )
    # group_input_dup_005.Enable Phase 2 -> deformstrength_switch.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input_dup.005"].outputs["Enable Phase 2"],
        muscle_system_nodes_1.nodes["DeformStrength_Switch"].inputs["Switch"]
    )
    # protectedzone_origpos.Position -> protectedzone_store.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_OrigPos"].outputs["Position"],
        muscle_system_nodes_1.nodes["ProtectedZone_Store"].inputs["Value"]
    )
    # switch.Output -> protectedzone_store.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch"].outputs["Output"],
        muscle_system_nodes_1.nodes["ProtectedZone_Store"].inputs["Geometry"]
    )
    # protectedzone_store.Geometry -> protectedzone_switch_store.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Store"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].inputs["True"]
    )
    # switch.Output -> protectedzone_switch_store.False
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch"].outputs["Output"],
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].inputs["False"]
    )
    # protectedzone_switch_store.Output -> set_position_003.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].outputs["Output"],
        muscle_system_nodes_1.nodes["Set Position.003"].inputs["Geometry"]
    )
    # protectedzone_switch_store.Output -> reroute_001.Input
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].outputs["Output"],
        muscle_system_nodes_1.nodes["Reroute.001"].inputs["Input"]
    )
    # switch_001.Output -> protectedzone_setpos.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch.001"].outputs["Output"],
        muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].inputs["Geometry"]
    )
    # protectedzone_deformedpos.Position -> protectedzone_mix.A
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_DeformedPos"].outputs["Position"],
        muscle_system_nodes_1.nodes["ProtectedZone_Mix"].inputs[4]
    )
    # protectedzone_recall.Attribute -> protectedzone_mix.B
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Recall"].outputs["Attribute"],
        muscle_system_nodes_1.nodes["ProtectedZone_Mix"].inputs[5]
    )
    # protectedzone_groupinput.Enable Phase 2 -> protectedzone_mult.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].outputs["Enable Phase 2"],
        muscle_system_nodes_1.nodes["ProtectedZone_Mult"].inputs[0]
    )
    # protectedzone_groupinput.Protected Zone (Vertex Group) -> protectedzone_mult.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].outputs["Protected Zone (Vertex Group)"],
        muscle_system_nodes_1.nodes["ProtectedZone_Mult"].inputs[1]
    )
    # protectedzone_mult.Value -> protectedzone_mix.Factor
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Mult"].outputs["Value"],
        muscle_system_nodes_1.nodes["ProtectedZone_Mix"].inputs[0]
    )
    # protectedzone_mix.Result -> protectedzone_setpos.Position
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Mix"].outputs[1],
        muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].inputs["Position"]
    )
    # protectedzone_setpos.Geometry -> protectedzone_cleanup.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_SetPos"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["ProtectedZone_Cleanup"].inputs["Geometry"]
    )
    # protectedzone_cleanup.Geometry -> protectedzone_switch_apply.True
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Cleanup"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].inputs["True"]
    )
    # switch_001.Output -> protectedzone_switch_apply.False
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch.001"].outputs["Output"],
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].inputs["False"]
    )
    # protectedzone_switch_apply.Output -> group_output.Output
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].outputs["Output"],
        muscle_system_nodes_1.nodes["Group Output"].inputs["Output"]
    )
    # protectedzone_groupinput.Enable Phase 2 -> protectedzone_switch_store.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].outputs["Enable Phase 2"],
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Store"].inputs["Switch"]
    )
    # protectedzone_groupinput.Enable Phase 2 -> protectedzone_switch_apply.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["ProtectedZone_GroupInput"].outputs["Enable Phase 2"],
        muscle_system_nodes_1.nodes["ProtectedZone_Switch_Apply"].inputs["Switch"]
    )
    # group_input.Invert Inflation -> switch_invert_surgical.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input"].outputs["Invert Inflation"],
        muscle_system_nodes_1.nodes["Switch.Invert_Surgical"].inputs["Switch"]
    )
    # group_input.Inflation Strength -> math_invert_surgical.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input"].outputs["Inflation Strength"],
        muscle_system_nodes_1.nodes["Math.Invert_Surgical"].inputs[0]
    )
    # switch_invert_surgical.Output -> math_invert_surgical.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch.Invert_Surgical"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.Invert_Surgical"].inputs[1]
    )
    # math_invert_surgical.Value -> math_014.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.Invert_Surgical"].outputs["Value"],
        muscle_system_nodes_1.nodes["Math.014"].inputs[1]
    )
    # group_input.Invert Depression -> switch_invertdepression_surgical.Switch
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input"].outputs["Invert Depression"],
        muscle_system_nodes_1.nodes["Switch.InvertDepression_Surgical"].inputs["Switch"]
    )
    # group_input.Depression Strength -> math_invertdepression_surgical.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Group Input"].outputs["Depression Strength"],
        muscle_system_nodes_1.nodes["Math.InvertDepression_Surgical"].inputs[0]
    )
    # switch_invertdepression_surgical.Output -> math_invertdepression_surgical.Value
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Switch.InvertDepression_Surgical"].outputs["Output"],
        muscle_system_nodes_1.nodes["Math.InvertDepression_Surgical"].inputs[1]
    )
    # math_invertdepression_surgical.Value -> vector_math_001.Scale
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Math.InvertDepression_Surgical"].outputs["Value"],
        muscle_system_nodes_1.nodes["Vector Math.001"].inputs["Scale"]
    )
    # reroute_001.Output -> join_geometry_001.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Reroute.001"].outputs["Output"],
        muscle_system_nodes_1.nodes["Join Geometry.001"].inputs["Geometry"]
    )
    # set_position_003.Geometry -> join_geometry.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Set Position.003"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Join Geometry"].inputs["Geometry"]
    )
    # object_info_dup.Geometry -> join_geometry_001.Geometry
    muscle_system_nodes_1.links.new(
        muscle_system_nodes_1.nodes["Object Info_dup"].outputs["Geometry"],
        muscle_system_nodes_1.nodes["Join Geometry.001"].inputs["Geometry"]
    )

    return muscle_system_nodes_1


if __name__ == "__main__":
    # Maps node tree creation functions to the node tree 
    # name, such that we don't recreate node trees unnecessarily
    node_tree_names : dict[typing.Callable, str] = {}

    smoothing_iteration_step_001 = smoothing_iteration_step_001_1_node_group(node_tree_names)
    node_tree_names[smoothing_iteration_step_001_1_node_group] = smoothing_iteration_step_001.name

    smooth_attribute__float__001 = smooth_attribute__float__001_1_node_group(node_tree_names)
    node_tree_names[smooth_attribute__float__001_1_node_group] = smooth_attribute__float__001.name

    smooth_attribute__vector__001 = smooth_attribute__vector__001_1_node_group(node_tree_names)
    node_tree_names[smooth_attribute__vector__001_1_node_group] = smooth_attribute__vector__001.name

    muscle_system_nodes = muscle_system_nodes_1_node_group(node_tree_names)
    node_tree_names[muscle_system_nodes_1_node_group] = muscle_system_nodes.name

