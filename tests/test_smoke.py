from sentinelops.llm.client import LLMResult
from sentinelops import __version__


def test_version():
    assert __version__ == "0.1.0"


def test_llm_result_model():
    r = LLMResult(text="hi", input_tokens=3, output_tokens=1, model="test")
    assert r.text == "hi"
    assert r.input_tokens == 3
