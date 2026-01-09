import json

VIEWS_FILE = "/tmp/views.txt"

def handler(request):
    try:
        with open(VIEWS_FILE, "r") as f:
            views = int(f.read())
    except:
        views = 0

    views += 1

    with open(VIEWS_FILE, "w") as f:
        f.write(str(views))

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Cache-Control": "no-store"
        },
        "body": json.dumps({"views": views})
    }
