## Deployment Instructions

### Backend (Lambda + API Gateway)
1. Create a Lambda function with Python 3.10+ runtime.  
2. Add `boto3` and `botocore` in Lambda layer or requirements.txt.  
3. Copy `lambda_function.py` into Lambda.  
4. Create API Gateway REST API or HTTP API, integrate Lambda, enable **CORS**.  
5. Deploy API and note the endpoint URL.




How to Run Locally 
1. Backend (optional, for local testing with AWS credentials)

cd backend
python lambda_function.py