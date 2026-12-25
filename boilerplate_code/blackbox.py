from deepeval import evaluate
from deepeval.metrics import TaskCompletionMetric
from deepeval.model import ollamaModel

judge_model = ollamaModel(model="qwen:1.8b", base_url= "http://localhost:11434")
