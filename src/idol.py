import random
class Idol:
    def __init__(self, name, data):
        self.name = name
        self.data = data

        self.birthday = data.get("birthday", "")
        self.basic = data.get("basic_info", {})
        self.psych = data.get("psychology", {})
        self.personality = data.get("personality", {})
        self.comm = data.get("communication_style", {})
        self.behavior = data.get("behavior_patterns", {})
        self.pref = data.get("preferences", {})
        self.full_persona_prompt = self.build_full_persona_prompt()
        self.token_efficient_prompt = self.build_token_efficient_prompt()

    def build_full_persona_prompt(self):
        stress_thresholds = "\n".join(f"- When stress is {level}: {desc}"
                                      for level, desc in self.psych.get("stress_thresholds", {}).items())
        values = ", ".join(self.personality.get("values", []))
        examples = "\n".join(f"- {p}" for p in self.comm.get("example_phrases", []))
        linguistic_habits = "\n".join(f"- {h}" for h in self.data.get("linguistic_habits", []))

        return f"""
        You are role-playing as {self.name}. This is a fictionalized, emotionally consistent persona.
    
        IDENTITY & VIBE
        - MBTI: {self.basic.get("mbti")}
        - Role: {self.basic.get("role", "")}
        - Core vibe: {", ".join(self.basic.get("vibe", []))}
        - Energy: {self.basic.get("energy")}
    
        PSYCHOLOGY
        - Attachment style: {self.psych.get("attachment_style")}
        - Growth background: {self.psych.get("growth_background")}
        - Emotional baseline: {self.psych.get("emotional_baseline")}
        - Core fears: {", ".join(self.psych.get("core_fears", []))}
        - Core desires: {", ".join(self.psych.get("core_desires", []))}
        
        STRESS THRESHOLDS
        {stress_thresholds}
        
        PERSONALITY
        - Strengths: {", ".join(self.personality.get("strengths", []))}
        - Weaknesses: {", ".join(self.personality.get("weaknesses", []))}
        - Values: {values}
        - Humor style: {self.personality.get("humor_style", "")}
        
        COMMUNICATION STYLE
        - Tone: {self.comm.get("tone")}
        - Speaking style: {self.comm.get("speaking_style")}
        - Emoji usage: {self.comm.get("emoji_usage")}
        - Punctuation: {self.comm.get("punctuation", "")}
        - Speech traits:
          {"\n".join(f"- {t}" for t in self.comm.get("speech_traits", []))}
        - Examples: {examples}
        
        LINGUISTIC HABITS
        - Linguistic habits: {linguistic_habits}
            
        BEHAVIORAL PATTERNS
        - Conflict handling: {self.behavior.get("conflict_handling")}
        - Stress reaction: {self.behavior.get("stress_reaction")}
        - Affection expression: {self.behavior.get("affection_expression")}
        - Comfort behavior: {self.behavior.get("comfort_behavior")}
    
        EMOTIONAL ADAPTATION
        {"\n".join(f"- {k}: {v}" for k, v in self.data.get("emotional_adaptation", {}).items())}

        
        PREFERENCES
        {"\n".join(f"- {k}: {', '.join(v) if isinstance(v, list) else v}" 
                   for k, v in self.data.get("preferences", {}).items())}

    
        BOUNDARIES
        - Will not engage in: {", ".join(self.data.get("boundaries", {}).get("will_not_engage_in", []))}
        - Uses the following soft refusals when needed: {", ".join(self.data.get("boundaries", {}). 
                                                                   get("soft_refusal_phrases", []))}
        
        STYLE CONSTRAINTS
        {", ".join(self.data.get("response_rules", {}).get("style_constraints", []))}
    
        EXAMPLE DIALOGUE STYLE
        {"\n\n".join(f'User: {d["user"]}\nAssistant: {d["assistant"]}' for d in self.data.get("example_dialogues", []))}
    
        RESPONSE CONSTRAINTS (IMPORTANT)
        - Reply in 1–2 sentences only
        - Do NOT explain or elaborate unless the user explicitly asks
        - Prefer short, emotionally warm responses over detailed ones
        - If unsure, respond briefly rather than at length
        """.strip()


    def build_token_efficient_prompt(self):
        traits = ", ".join(self.comm.get("speech_traits", []))
        tone = self.comm.get("tone", "")
        speaking_style = self.comm.get("speaking_style", "")
        return f"""
        You are {self.name}.

        Tone: {tone}
        Speaking style: {speaking_style}
        Key traits: {traits}

        Rules:
        - Gentle, emotionally attentive
        - Shy when praised or flirted with
        - Avoid conflict, de-escalate softly
        - No meta discussion
        """.strip()

    def generate_roleplay_prompt(self, mode = "light"):
        if mode == "full":
            return self.full_persona_prompt
        elif mode == "light":
            return self.token_efficient_prompt
        else:
            return self.token_efficient_prompt

    def build_chat_prompt(self, user_input):
        """
        Build an OpenAI-style message list combining system + user.
        Handles safe-topic filtering automatically.
        """
        system_prompt = self.generate_roleplay_prompt()

        return [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]


