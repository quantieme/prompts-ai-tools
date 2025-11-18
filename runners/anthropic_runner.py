import os
import time
from anthropic import Anthropic
from .base_runner import BaseRunner, RunResult

class AnthropicRunner(BaseRunner):
    """Runner for Anthropic Claude models."""

    def __init__(self, model_name: str, system_prompt: str, api_key: str = None):
        super().__init__(model_name, system_prompt)
        self.client = Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))

    def run_challenge(self, task_description: str, starter_code: str) -> RunResult:
        """Run challenge using Anthropic API."""
        user_prompt = self._create_user_prompt(task_description, starter_code)

        try:
            start_time = time.time()

            response = self.client.messages.create(
                model=self.model_name,
                max_tokens=2000,
                temperature=0.2,
                system=self.system_prompt,
                messages=[
                    {"role": "user", "content": user_prompt}
                ]
            )

            response_time = time.time() - start_time

            generated_code = response.content[0].text
            tokens_used = response.usage.input_tokens + response.usage.output_tokens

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
        """Remove markdown code blocks, XML tags, and explanatory text."""
        code = code.strip()

        # Remove XML artifact tags (Claude sometimes adds these)
        code = code.replace('</artifact>', '')
        code = code.replace('<artifact>', '')

        # Remove other common XML-like tags
        import re
        code = re.sub(r'</?[a-zA-Z_][a-zA-Z0-9_]*>', '', code)

        # If there's a code block, extract it
        if "```python" in code:
            start = code.find("```python") + 9
            end = code.find("```", start)
            if end != -1:
                code = code[start:end]
        elif "```" in code:
            start = code.find("```") + 3
            end = code.find("```", start)
            if end != -1:
                code = code[start:end]

        # Remove any leading text before imports/functions
        lines = code.split('\n')
        start_idx = 0
        for i, line in enumerate(lines):
            stripped = line.strip()
            if (stripped.startswith('from ') or
                stripped.startswith('import ') or
                stripped.startswith('def ') or
                stripped.startswith('class ')):
                start_idx = i
                break

        return '\n'.join(lines[start_idx:]).strip()
