DATA_PATH = "data.json"

OPERATIONS = ("lock", "unlock", "list")
LAYERS = ("1", "2")

DONE_LOCK = "element locked | layer "
DONE_UNLOCK = "element unlocked"
DONE_NONE = "this element isn't locked"
DONE_CLEAR = "all elements unlocked"

ERR_PATH = "invalid argument «path»"
ERR_LAYER = f"invalid argument «layer» | available options: 1, 2"
ERR_ARG = "unexpected argument «layer»"
ERR_OPERATION = f"invalid operation | available options: lock, unlock, list"