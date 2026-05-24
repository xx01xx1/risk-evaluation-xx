import json
from pathlib import Path


DEFAULT_SCENE_PATH = Path("data/scenes.json")


def load_scenes(path=DEFAULT_SCENE_PATH):
    """Load synthetic scenes from a JSON file."""
    scene_path = Path(path)
    with scene_path.open("r", encoding="utf-8") as file:
        scenes = json.load(file)
    return scenes


def get_scene_by_id(scenes, scene_id):
    """Return one scene dictionary by id."""
    for scene in scenes:
        if scene["id"] == scene_id:
            return scene
    raise ValueError(f"Scene id not found: {scene_id}")
