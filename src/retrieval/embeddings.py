import hashlib
import json
import os
from tempfile import NamedTemporaryFile

import numpy as np

MODEL = "Xenova/bge-m3"
REVISION = "4de13258303883538bd53b696b452bf8099f0858"
WEIGHTS = "onnx/model_int8.onnx"
MAX_LENGTH = 1024
DIMENSION = 1024
BATCH_SIZE = 8


class BgeM3:
    def __init__(self):
        # Import after the caller has loaded .env so HF_ENDPOINT takes effect.
        import onnxruntime
        from huggingface_hub import hf_hub_download
        from tokenizers import Tokenizer

        tokenizer_path = hf_hub_download(MODEL, "tokenizer.json", revision=REVISION)
        self.tokenizer = Tokenizer.from_file(tokenizer_path)
        self.tokenizer.enable_padding(pad_id=1, pad_token="<pad>")
        self.tokenizer.enable_truncation(max_length=MAX_LENGTH)
        weights_path = hf_hub_download(MODEL, WEIGHTS, revision=REVISION)
        options = onnxruntime.SessionOptions()
        options.intra_op_num_threads = min(8, os.cpu_count() or 1)
        self.model = onnxruntime.InferenceSession(
            weights_path, options, providers=["CPUExecutionProvider"]
        )
        self.input_names = {item.name for item in self.model.get_inputs()}

    def encode(self, texts):
        batches = []
        for offset in range(0, len(texts), BATCH_SIZE):
            tokens = self.tokenizer.encode_batch(texts[offset:offset + BATCH_SIZE])
            features = {
                "input_ids": [item.ids for item in tokens],
                "attention_mask": [item.attention_mask for item in tokens],
                "token_type_ids": [item.type_ids for item in tokens],
            }
            inputs = {
                name: np.asarray(features[name], dtype=np.int64) for name in self.input_names
            }
            hidden, = self.model.run(["last_hidden_state"], inputs)
            cls = hidden[:, 0]
            batches.append(cls / np.linalg.norm(cls, axis=1, keepdims=True))
        return np.concatenate(batches)


def article_embeddings(encoder, documents, cache_dir):
    payload = json.dumps(
        [MODEL, REVISION, WEIGHTS, "normalized-cls", MAX_LENGTH, BATCH_SIZE, documents],
        ensure_ascii=False,
    )
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    cache_path = cache_dir / f"bge-m3-{digest}.npy"
    if cache_path.is_file():
        vectors = np.load(cache_path, allow_pickle=False)
        if vectors.shape == (len(documents), DIMENSION) and vectors.dtype == np.float32:
            return vectors

    vectors = encoder.encode(list(documents.values()))
    cache_dir.mkdir(parents=True, exist_ok=True)
    stream = NamedTemporaryFile(dir=cache_dir, suffix=".tmp", delete=False)
    temp_path = stream.name
    try:
        with stream:
            np.save(stream, vectors, allow_pickle=False)
        os.replace(temp_path, cache_path)
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)
    return vectors
