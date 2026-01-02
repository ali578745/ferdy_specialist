# 1. Overview
This is a Feeda Agent that uses Feeda Api Endpoint to fetch data and filter it using FastApi backend.
The Agent handles all user queries about the Feeda Ecosystem.

# 2. Inference
```
start uvicorn on localhost

host on Ngrok or cloudfare

add the endpoint in feeda_tool

start chat with agent

```

# 3. Flow
```python
User
 ↓
Feedalabs Agent
 ↓
feeda_tool
 ↓
FastAPI Backend
 ↓
FeedaApi (Feeda agents,apps and Gpts)
 ↓
Raw Agents,gpts and apps Data
 ↓
Filtered Data
 ↓
Agent → User
```
# 4. Agent
* Understands user intent.
* Calls the Feeda API tool.
* Displays results in a format.

# 5. Feeda_Agent_Tool
* uses FastApi endpoint .
* Sends only the q (search query) to backend.
* can fetch and test api data

# 6. FastApi Backend
* Fetches Data from Feeda Api.
* Filters large raw responses.
* Returns concise only required useful information.

# 7. Parameters
* Query = q
* Type and Category Detected by LLM using intent.


# 8. Raw Data vs Filtered Data
```
 {
    "id": 20896,
    "title": "Ruben",
    "long_text": "The Ruben AI Studio represents a revolutionary leap forward in the field of music production, encapsulating the promise of AI to transform creative expression.",
    "image": "https://feeda.com/wp-content/uploads/2025/09/ruben.jpg",
    "short_text": "The Ruben AI Studio represents a revolutionary leap forward in the field of music production, encapsulating the promise of AI to transform creative expression.",
    "tagline": "Your in Studio Co-pilot",
    "agentic_copilot_available": "yes",
    "agentic_copilot_id": "a6ad1ec5-16f2-4b49-9dbd-9a4bd970c748",
    "agentic_copilot_welcome_text": "Hi! I'm Ruben — your AI Studio Co-pilot. I’m here to help you create, mix, and transform your music with the power of AI.",
    "banner_image": "https://feeda.com/wp-content/uploads/2025/10/placeholder.jpg",
    "category": [
      "Featured",
      "Music"
    ]
  },
```
***Raw data is very large and unsuitable for LLMs.***
```
"results": [
    {
      "title": "Ruben",
      "short_text": "The Ruben AI Studio represents a revolutionary leap forward in the field of music production, encapsulating the promise of AI to transform creative expression.",
      "category": [
        "Featured",
        "Music"
      ],
      "image": "https://feeda.com/wp-content/uploads/2025/09/ruben.jpg"
    },
```
***Filtered data is very Concise (Only imp data) and suitable for LLMs.***

# 9. Example Queries
```
list any agents

List some gpts in feeda

any music gpts

Hi

price of btc

btc price from any website

what is feeda ecosystem

```