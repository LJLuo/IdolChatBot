import json
from pathlib import Path
import os
from openai import OpenAI
from .memory_manager import MemoryManager

class QueryWrapper:
    """
    Handles sending messages to OpenAI, merging Idol prompts + conversation memory,
    and updating MemoryManager (RAM + disk).
    """

    def __init__(
            self,
            model="gpt-4o-mini",
            temperature=0.7,
            top_p=0.9,
            frequency_penalty=0.3,
            presence_penalty=0.1,
            memory: MemoryManager = None
    ):
        self.client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        self.model = model
        self.temperature = temperature
        self.top_p = top_p
        self.frequency_penalty = frequency_penalty
        self.presence_penalty = presence_penalty

        self.memory = memory if memory else MemoryManager()

    # ----------------------------------------------------------
    # Build Final Prompt
    # ----------------------------------------------------------

    def memory_is_empty(self, idol_name: str) -> bool:
        history = self.memory.get(idol_name)
        return not history or len(history) == 0

    def build_messages(self, idol, user_input):
        """
        Constructs the full OpenAI message array:
            [ system_prompt,
              memory messages,
              user message ]
        """

        # 1. Base system prompt from idol personality/style
        mode = "full" if self.memory_is_empty(idol.name) else "light"
        system_prompt = idol.generate_roleplay_prompt(mode)
        messages = [{"role": "system", "content": system_prompt}]

        # 2. Load recent memory window
        recent_memory = self.memory.get(idol.name)
        for m in recent_memory:
            messages.append(m)   # already structured dicts {"role": "...", "content": "..."}

        # 3. User message
        messages.append({"role": "user", "content": user_input})

        return messages

    # ----------------------------------------------------------
    # Send Query to OpenAI
    # ----------------------------------------------------------

    def send(self, idol, user_input):
        """
        Sends user input + idol personality + memory to the model,
        stores model reply in memory manager (RAM + disk),
        and returns the output string.
        """

        # Ensure memory exists for this idol
        self.memory.load(idol.name)

        # Build full message list
        messages = self.build_messages(idol, user_input)

        # Call OpenAI
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=self.temperature,
            top_p=self.top_p,
            frequency_penalty=self.frequency_penalty,
            presence_penalty=self.presence_penalty,
            messages=messages,
            max_tokens=120
        )

        reply = response.choices[0].message.content.strip()

        # Update memory (RAM + full log on disk)
        # Save user input
        self.memory.save(idol.name, {"role": "user", "content": user_input})

        # Save LLM reply
        self.memory.save(idol.name, {"role": "assistant", "content": reply})

        return reply
