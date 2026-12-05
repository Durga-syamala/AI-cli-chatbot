
class Chatbot:

    def __init__(self, provider, usage_tracker):
        self.provider = provider
        self.usage_tracker = usage_tracker

        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }
        ]

    def ask(self, question):

        self.messages.append({
            "role": "user",
            "content": question
        })

        answer = ""

        try:
            for chunk in self.provider.stream(self.messages):
                print(chunk, end="", flush=True)
                answer += chunk

            print()

            # Get token usage after streaming completes
            usage = self.provider.last_usage

            # Record usage
            self.usage_tracker.record(
                input_tokens=usage["input_tokens"],
                output_tokens=usage["output_tokens"],
                cost=0.0
            )

            self.messages.append({
                "role": "assistant",
                "content": answer
            })

            return answer

        except Exception:
            self.messages.pop()
            raise
