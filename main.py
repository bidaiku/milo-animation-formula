"""Scene-Locked: The Milo Animation Formula — make.fun entry.

The formula: lock the scene (character, signature prop, location) in every
prompt so the model cannot drift, vary exactly one action per shot so each
clip has a single readable beat, and chain shots by feeding the last frame
of one clip in as the first frame of the next, so continuity is inherited
instead of re-described.
"""

import os

ENTRY = (
    "Keep Milo, his red scarf, and the kitchen fixed in every prompt; "
    "change only one action per shot and reuse the last frame as the next start."
)


SCENE_LOCK = "Milo, his red scarf, in the kitchen"


def shot_prompt(action: str) -> str:
    """One shot's prompt: scene lock verbatim, exactly one new action.

    Generate the shot starting from the previous shot's last frame, so the
    only thing the model has to invent is ``action`` itself.
    """
    return f"{SCENE_LOCK}; {action.strip()}"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # /output may be read-only outside the grading sandbox; printing
        # the entry is the fallback that always works.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
