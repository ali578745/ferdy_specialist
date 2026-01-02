from fastapi import FastAPI, Query
import requests

app = FastAPI(title='Ferdy Specialist API')

@app.get('/')
def root():
    return {'status':'api working'}

raw_apps = requests.get(
    'https://feeda.com/wp-json/getfeedaapps/v1/get-feeda-apps'
).json()

raw_gpts = requests.get(
    'https://feeda.com/wp-json/getfeedagpts/v1/get-feeda-gpts?secret_key=dd8471a4cf42525aed264834254e0f8d'
).json()

raw_agents = requests.get(
    'https://feeda.com/wp-json/getfeedaagents/v1/get-feeda-agents'
).json()

gpts = [
    {
        'gpt_title': i.get('gpt_title'),
        'gpt_descp': i.get('gpt_descp'),
        'gpts_category': i.get('gpts_category'),
        'gpt_site_url': i.get('gpt_site_url'),
        'gpt_logo_image': i.get('gpt_logo_image')
    }
    for i in raw_gpts
]

apps = [
    {
        'title': i.get('title'),
        'short_text': i.get('description') or i.get('short_text'),
        'category': i.get('category'),
        'image': i.get('image')
    }
    for i in raw_apps
]

agents = [
    {
        'title': i.get('title'),
        'short_text': i.get('short_text'),
        'category': i.get('category'),
        'image': i.get('image')
    }
    for i in raw_agents
]

print('Hello ')

@app.get('/data')
def get_data(q: str = Query(...)):
    q = q.lower()

    data_type = None
    category = None

    if 'gpt' in q or 'chatbot' in q or 'assistant' in q:
        data_type = 'gpts'
    elif 'app' in q or 'application' in q or 'platform' in q:
        data_type = 'apps'
    elif 'agent' in q or 'copilot' in q or 'co-pilot' in q:
        data_type = 'agents'

    for category_list in [
        'food', 'music', 'fashion', 'travel', 'real estate',
        'sports', 'crypto', 'health', 'fitness',
        'education', 'entertainment', 'shopping', 'utilities'
    ]:
        if category_list in q:
            category = category_list
            break

    if not data_type:
        return {
            'status': 'clarification_required',
            'message': 'Please clarify whether you want gpts, apps, or agents.',
            'detected_category': category
        }

    if data_type == 'gpts':
        data = gpts
    elif data_type == 'apps':
        data = apps
    else:
        data = agents

    if category:
        data = [
            i for i in data
            if category in str(i.get('category', '')).lower()
            or category in str(i.get('gpts_category', '')).lower()
        ]

    broad_query = (
    'some' in q or'any' in q or 'list' in q or'show' in q or'all' in q or
     q.strip() in ['apps in feeda', 'gpts in feeda', 'agents in feeda',
                  'feeda apps', 'feeda gpts', 'feeda agents']
)

    if broad_query and not category:
     data = data[:5]    

    return {
        'status': 'success',
        'type': data_type,
        'category': category,
        'count': len(data),
        'results': data
    }
