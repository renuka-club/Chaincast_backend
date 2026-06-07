import os
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

# Initialize the fast LLM for enrichment (static)
fast_llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0.7)

# --- Stage 2: Input Normalization ---
def normalize_input(x: dict) -> dict:
    return {
        **x,
        "topic": x.get("topic", "").strip(),
        "tone": x.get("tone", "professional").lower(),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

normalization_chain = RunnableLambda(normalize_input)

# --- Stage 3: Context Enrichment ---
tag_prompt = ChatPromptTemplate.from_template("Generate 5 trending hashtags for this topic. Output ONLY comma-separated words without #. Topic: {topic}")
hook_prompt = ChatPromptTemplate.from_template("Generate a punchy, 1-sentence viral hook for this topic: {topic}")

enrichment_chain = RunnablePassthrough.assign(
    generated_hashtags=tag_prompt | fast_llm | StrOutputParser(),
    hook=hook_prompt | fast_llm | StrOutputParser()
)

# --- Stage 4: Parallel Generation Engine ---
linkedin_prompt = ChatPromptTemplate.from_template("""
You are a LinkedIn content strategist.
Generate a professional LinkedIn post about: {topic}
Industry: {industry}
Audience: {audience}
Tone: {tone}
Goal: {goal}
Keywords: {keywords}
Call to Action: {cta}
Hook Context: {hook}

Requirements:
- Thought leadership style
- Professional formatting (use line breaks)
- Strong CTA
- 3-5 relevant hashtags (use these as inspiration: {generated_hashtags})
- Max ~1300 characters
""")

twitter_prompt = ChatPromptTemplate.from_template("""
You are a viral Twitter/X ghostwriter.
Generate a viral tweet about: {topic}
Audience: {audience}
Tone: {tone}
Goal: {goal}
Keywords: {keywords}
Hook Context: {hook}

Requirements:
- Hook-first, punchy, concise
- STRICT 280 characters limit
- 2-3 hashtags (use these as inspiration: {generated_hashtags})
- No fluff
""")

instagram_prompt = ChatPromptTemplate.from_template("""
You are an Instagram content creator.
Generate an engaging Instagram caption about: {topic}
Audience: {audience}
Tone: {tone}
Goal: {goal}
Keywords: {keywords}
Call to Action: {cta}
Hook Context: {hook}

Requirements:
- Emotional storytelling
- Emoji-friendly
- Format for a carousel or visually engaging post
- 5-10 hashtags (use these as inspiration: {generated_hashtags})
""")

facebook_prompt = ChatPromptTemplate.from_template("""
You are a Facebook community manager.
Generate a Facebook post about: {topic}
Audience: {audience}
Tone: {tone}
Goal: {goal}
Keywords: {keywords}
Call to Action: {cta}
Hook Context: {hook}

Requirements:
- Conversational style
- Encourage comments and community interaction
- Discussion question
- Shareable tone
""")

# Parallel Execution Engine Factory
def create_parallel_generation_chain(model_name: str = "gemini-2.0-flash", temperature: float = 0.7, max_tokens: int = 1000):
    dynamic_llm = ChatGoogleGenerativeAI(model=model_name, temperature=temperature, max_output_tokens=max_tokens)
    output_parser = StrOutputParser()
    
    linkedin_chain = linkedin_prompt | dynamic_llm | output_parser
    twitter_chain = twitter_prompt | dynamic_llm | output_parser
    instagram_chain = instagram_prompt | dynamic_llm | output_parser
    facebook_chain = facebook_prompt | dynamic_llm | output_parser

    return (
        normalization_chain
        | enrichment_chain
        | RunnableParallel(
            linkedin=linkedin_chain,
            twitter=twitter_chain,
            instagram=instagram_chain,
            facebook=facebook_chain
        )
    )
