from fastapi import APIRouter
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

router = APIRouter()

# Initialize LLM
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0.8)

class SuggestionRequest(BaseModel):
    industry: str

@router.post("/suggest-topics")
async def suggest_topics(req: SuggestionRequest):
    try:
        prompt = ChatPromptTemplate.from_template(
            "You are a viral social media strategist. "
            "Generate 3 highly engaging, trending, or thought-provoking core topics/story ideas for the {industry} industry. "
            "Return the result as a simple list with 1, 2, 3 numbering. "
            "Each topic should be concise (1-2 sentences) and ready to be used as a content seed."
        )
        
        chain = prompt | llm | StrOutputParser()
        suggestions = await chain.ainvoke({"industry": req.industry})
        
        # Simple parsing: split by lines and clean
        topics = [t.strip() for t in suggestions.split("\n") if t.strip() and any(char.isdigit() for char in t[:2])]
        return {"topics": topics}
    except Exception as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=str(e))
