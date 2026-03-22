import json

def generate_scenes(input_type, content, duration, aspect_ratio):
    if duration <= 30:
        num_scenes = 3
    elif duration <= 60:
        num_scenes = 5
    else:
        num_scenes = 8

    scene_duration = duration // num_scenes

    scenes = []

    for i in range(num_scenes):
        scene = {
            "scene_id": i + 1,
            "description": f"Scene {i+1} based on {content}",
            "dialogue": f"Dialogue for scene {i+1}",
            "duration": scene_duration,
            "aspect_ratio": aspect_ratio
        }
        scenes.append(scene)

    return scenes


input_data = {
    "input_type": "idea",
    "content": "A sad breakup in a cafe",
    "duration": 30,
    "aspect_ratio": "9:16"
}

result = generate_scenes(
    input_data["input_type"],
    input_data["content"],
    input_data["duration"],
    input_data["aspect_ratio"]
)

print(json.dumps(result, indent=2))