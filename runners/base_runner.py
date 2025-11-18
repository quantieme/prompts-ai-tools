from abc import ABC, abstractmethod
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class RunResult:
    """Result from running a challenge with an AI model."""
    generated_code: str
    prompt_used: str
    model_name: str
    tokens_used: int
    response_time: float
    error: str = None

class BaseRunner(ABC):
    """Base class for AI model runners."""

    def __init__(self, model_name: str, system_prompt: str):
        self.model_name = model_name
        self.system_prompt = system_prompt

    @abstractmethod
    def run_challenge(self, task_description: str, starter_code: str) -> RunResult:
        """
        Run a challenge with the AI model.

        Args:
            task_description: The challenge description
            starter_code: The starter code template

        Returns:
            RunResult with generated code and metadata
        """
        pass

    def _create_user_prompt(self, task_description: str, starter_code: str) -> str:
        """Create the user prompt from task description and starter code."""
        return f"""Complete the following coding challenge:

{task_description}

Here is the starter code:

```python
{starter_code}
```

Please provide ONLY the complete Python code for the solution.
Do not include explanations, markdown formatting, or code blocks.
Just output the raw Python code that can be saved directly to a .py file.
"""
