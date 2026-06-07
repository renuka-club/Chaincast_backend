import os
import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class PostRequest(BaseModel):
    content: str

@router.post("/post/linkedin")
async def post_to_linkedin(req: PostRequest):
    access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")
    person_urn = os.getenv("LINKEDIN_PERSON_URN")
    
    if not access_token or not person_urn:
        raise HTTPException(status_code=500, detail="LinkedIn credentials not configured")
        
    url = "https://api.linkedin.com/v2/ugcPosts"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "X-Restli-Protocol-Version": "2.0.0",
        "Content-Type": "application/json"
    }
    
    payload = {
        "author": person_urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": req.content
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, headers=headers, json=payload)
        
        if response.status_code == 201:
            return {"success": True, "message": "Successfully posted to LinkedIn"}
        else:
            raise HTTPException(status_code=response.status_code, detail=f"LinkedIn API error: {response.text}")

@router.post("/post/facebook")
async def post_to_facebook(req: PostRequest):
    access_token = os.getenv("FACEBOOK_PAGE_ACCESS_TOKEN")
    page_id = os.getenv("FACEBOOK_PAGE_ID")
    
    if not access_token or not page_id:
        raise HTTPException(status_code=500, detail="Facebook credentials not configured")
        
    url = f"https://graph.facebook.com/v19.0/{page_id}/feed"
    
    payload = {
        "message": req.content,
        "access_token": access_token
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, data=payload)
        
        if response.status_code == 200:
            return {"success": True, "message": "Successfully posted to Facebook"}
        else:
            raise HTTPException(status_code=response.status_code, detail=f"Facebook API error: {response.text}")
