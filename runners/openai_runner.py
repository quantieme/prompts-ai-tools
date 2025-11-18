import os
import time
from openai import OpenAI
from .base_runner import BaseRunner, RunResult

class OpenAIRunner(BaseRunner):
    """Runner for OpenAI models (GPT-4, etc)."""

    def __init__(self, model_name: str, system_prompt: str, api_key: str = None):
        super().__init__(model_name, system_prompt)
        self.client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))

    def run_challenge(self, task_description: str, starter_code: str) -> RunResult:
        """Run challenge using OpenAI API."""
        user_prompt = self._create_user_prompt(task_description, starter_code)

        try:
            start_time = time.time()

            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.2,
                max_tokens=2000
            )

            response_time = time.time() - start_time

            generated_code = response.choices[0].message.content
            tokens_used = response.usage.total_tokens

            # Clean up code if wrapped in markdown
            generated_code = self._clean_code(generated_code)

            return RunResult(
                generated_code=generated_code,
                prompt_used=self.system_prompt[:200] + "...",
                model_name=self.model_name,
                tokens_used=tokens_used,
                response_time=response_time
            )

        except Exception as e:
            return RunResult(
                generated_code="",
                prompt_used=self.system_prompt[:200] + "...",
                model_name=self.model_name,
                tokens_used=0,
                response_time=0,
                error=str(e)
            )

    def _clean_code(self, code: str) -> str:
        """Remove markdown code blocks if present."""
        code = code.strip()
        if code.startswith("```python"):
            code = code[9:]
        elif code.startswith("```"):
            code = code[3:]
        if code.endswith("```"):
            code = code[:-3]
        return code.strip()
