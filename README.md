# AI Travel Planner


**AI Travel Planner** is an intelligent, chat-based application that generates personalized travel itineraries. It recommends attractions, restaurants, predicts traffic delays, and even suggests eco-friendly travel options. The application allows users to plan trips quickly and efficiently, while considering sustainability and local events.

---

## Problem Statement

Planning a trip can be time-consuming and overwhelming, especially when trying to balance sightseeing, dining, traffic, and eco-friendly considerations. Travelers often miss out on local experiences due to lack of personalized guidance.

---

## Solution

AI Travel Planner leverages a large language model hosted on **Amazon Bedrock (Nova)** to provide a conversational interface for planning trips. Users simply chat with the AI, providing details like destination, travel dates, and preferences, and receive a fully structured itinerary in response.

**Key Features:**
- Chat interface similar to ChatGPT
- Personalized travel itineraries
- Recommendations for restaurants, attractions, and activities
- Traffic predictions
- Eco-friendly travel suggestions
- Works for multiple destinations

---

**Data Flow:**
1. User interacts with **React frontend** (hosted on **S3 + CloudFront**).  
2. Frontend sends request to **API Gateway**.  
3. **AWS Lambda** function receives request and invokes **Amazon Bedrock Nova** LLM.  
4. Lambda returns structured itinerary to frontend.  
5. Frontend renders the response in a chat interface.

**Tech Stack:**
- **Frontend:** React, Tailwind CSS, React-Markdown
- **Backend:** AWS Lambda (Python), API Gateway
- **LLM:** Amazon Bedrock Nova
- **Hosting:** AWS S3 + CloudFront

---

## Deployment Instructions

### Backend (Lambda + API Gateway)
1. Create a Lambda function with Python 3.10+ runtime.  
2. Add `boto3` and `botocore` in Lambda layer or requirements.txt.  
3. Copy `lambda_function.py` into Lambda.  
4. Create API Gateway REST API or HTTP API, integrate Lambda, enable **CORS**.  
5. Deploy API and note the endpoint URL.

### Frontend (React App)
1. Clone the repo:  
```bash
git clone https://github.com/<your-username>/travel-planner-hackathon.git
cd travel-planner-hackathon/frontend

npm install
npm start
