import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types

# Initialize FastAPI
app = FastAPI(title="Simple Code Reviewer API")

# Initialize the Gemini client. It automatically looks for the GEMINI_API_KEY env variable.
client = genai.Client()

# Define what data we expect from the frontend
class CodeSubmission(BaseModel):
    code: str
    language: str

# Define the exact structural template we want the AI to return
class ReviewResponse(BaseModel):
    time_complexity: str
    space_complexity: str
    bugs_found: str
    optimized_code: str
    interview_question: str

@app.post("/review", response_model=ReviewResponse)
async def review_code(submission: CodeSubmission):
    if not submission.code.strip():
        raise HTTPException(status_code=400, detail="Code snippet cannot be empty.")

    # Craft a clear, direct prompt
    prompt = f"""
    You are an expert technical interviewer. Analyze the following {submission.language} code snippet.
    
    Provide the following details in your analysis:
    1. Time Complexity (Big O notation)
    2. Space Complexity (Big O notation)
    3. Bugs Found (Identify logical errors, syntax issues, or edge cases. If none, write "None found.")
    4. Optimized Code (An improved, cleaner, or more efficient version of the code)
    5. Interview Question (A follow-up conceptual or coding question related to this implementation)

    Code to analyze:
    ```{submission.language}
    {submission.code}
    ```
    """

    try:
        # Request a structured response from the model
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ReviewResponse,
                temperature=0.2, # Low temperature keeps the answers grounded and consistent
            ),
        )
        
        # Return the JSON response string directly
        return response.text
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Processing failed: {str(e)}")