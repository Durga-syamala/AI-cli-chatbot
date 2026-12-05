
import ollama
from providers.base import BaseProvider


class OllamaProvider(BaseProvider):

    def __init__(self, model="qwen2.5:1.5b", **kwargs):
        super().__init__(model, **kwargs)
        self.client = ollama.Client(
            host="http://localhost:11434"
        )

        self.last_usage = {
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0
        }

    def stream(self, messages):
        response = self.client.chat(
            model=self.model,
            messages=messages,
            stream=True,
            options={
                "temperature": self.temperature,
                "num_predict": self.max_tokens
            }
        )

        input_tokens = 0
        output_tokens = 0

        for chunk in response:
            content = chunk.message.content

            if content:
                yield content

            # Final streaming chunk contains usage information
            if chunk.done:
                input_tokens = chunk.prompt_eval_count or 0
                output_tokens = chunk.eval_count or 0

        self.last_usage = {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens
        }

    def chat(self, messages):
        response = self.client.chat(
            model=self.model,
            messages=messages,
            options={
                "temperature": self.temperature,
                "num_predict": self.max_tokens
            }
        )

        input_tokens = response.prompt_eval_count or 0
        output_tokens = response.eval_count or 0

        self.last_usage = {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens
        }

        return response.message.content
