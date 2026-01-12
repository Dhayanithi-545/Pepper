from tools import (
    create_file, read_file, update_file, delete_file,
    open_app, open_website, search_web, error
)

TOOLS = {
    "create_file": {
        "func": create_file,
        "risk": "controlled"
    },
    "read_file": {
        "func": read_file,
        "risk": "safe"
    },
    "update_file": {
        "func": update_file,
        "risk": "controlled"
    },
    "delete_file": {
        "func": delete_file,
        "risk": "destructive"
    },
    "open_app": {
        "func": open_app,
        "risk": "controlled"
    },
    "open_website": {
        "func": open_website,
        "risk": "safe"
    },
    "search_web": {
        "func": search_web,
        "risk": "safe"
    },
    "error": {
        "func": error,
        "risk": "safe"
    }
}
