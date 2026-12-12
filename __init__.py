"""Deterministic routing of a single, native character view."""


class ShotViewReference:
    views = ("front", "three_quarter_left", "three_quarter_right", "profile_left",
             "profile_right", "full_body")
    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("identity_image", "used_view")
    FUNCTION = "select"
    CATEGORY = "shot tools/references"

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"view": (list(cls.views),), "front": ("IMAGE",),
                             "fallback_to_front": ("BOOLEAN", {"default": False})},
                "optional": {v: ("IMAGE",) for v in cls.views if v != "front"}}

    def select(self, view, front, fallback_to_front=False, **images):
        if view not in self.views:
            raise ValueError("Unknown view")
        chosen = front if view == "front" else images.get(view)
        used = view
        if chosen is None:
            if not fallback_to_front:
                raise ValueError("Missing requested identity view: " + view)
            chosen, used = front, "front (fallback from " + view + ")"
        if chosen.ndim != 4 or chosen.shape[0] != 1 or chosen.shape[-1] != 3:
            raise ValueError("Use one standalone RGB image, not a batch")
        return chosen, used


NODE_CLASS_MAPPINGS = {"DramaShotViewReference": ShotViewReference}
NODE_DISPLAY_NAME_MAPPINGS = {"DramaShotViewReference": "Shot View Reference"}
