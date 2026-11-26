import json


def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def index_text(article):
    status = article["status"]
    if status == "repealed":
        return None
    if status == "partially_repealed":
        lines = [
            line
            for paragraph in article["paragraphs"]
            if paragraph["status"] == "valid"
            for line in [paragraph["text"], *paragraph["items"]]
        ]
        if not lines:
            return None
        return "\n".join([article["cite"], *lines])
    return f'{article["cite"]}\n{article["text"]}'
