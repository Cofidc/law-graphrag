import os

import numpy as np

MODEL = "onnx-community/bge-reranker-v2-m3-ONNX"
REVISION = "6f5ff65298512715a1e669753bc754d2bc8f367b"
WEIGHTS = "onnx/model_int8.onnx"
WEIGHTS_BY_PRECISION = {
    "int8": WEIGHTS,
    "fp16": "onnx/model_fp16.onnx",
}
MAX_LENGTH = 512


def configure_tokenizer(tokenizer):
    tokenizer.no_padding()
    tokenizer.enable_truncation(max_length=MAX_LENGTH, strategy="longest_first")
    return tokenizer


class BgeReranker:
    def __init__(self, precision="int8"):
        import onnxruntime
        from huggingface_hub import hf_hub_download
        from tokenizers import Tokenizer

        tokenizer_path = hf_hub_download(MODEL, "tokenizer.json", revision=REVISION)
        self.tokenizer = configure_tokenizer(Tokenizer.from_file(tokenizer_path))
        weights_path = hf_hub_download(MODEL, WEIGHTS_BY_PRECISION[precision], revision=REVISION)
        options = onnxruntime.SessionOptions()
        options.intra_op_num_threads = min(8, os.cpu_count() or 1)
        self.model = onnxruntime.InferenceSession(
            weights_path, options, providers=["CPUExecutionProvider"]
        )
        self.input_names = {item.name for item in self.model.get_inputs()}

    def score(self, question, passages):
        pairs = self.tokenizer.encode_batch([(question, passage) for passage in passages])
        scores = []
        for pair in pairs:
            features = {
                "input_ids": pair.ids,
                "attention_mask": pair.attention_mask,
                "token_type_ids": pair.type_ids,
            }
            inputs = {
                name: np.asarray([features[name]], dtype=np.int64) for name in self.input_names
            }
            # Dynamic INT8 scales must not depend on other candidates in the pool.
            logits, = self.model.run(["logits"], inputs)
            scores.append(float(logits.item()))
        return scores
