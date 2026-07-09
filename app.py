from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_LIST = [
    'https://exploitsindia.site/osint-api/number.php?exploits={number}',
    'https://free-api-anuragsingh.vercel.app/api?number={number}',
    'https://free-api-anuragsingh.vercel.app/phone?number={number}'
]

@app.route('/lookup', methods=['GET'])
def lookup():
    number = request.args.get('number')
    if not number:
        return jsonify({'success': False, 'error': 'Number required'}), 400
    
    for api in API_LIST:
        url = api.replace('{number}', number)
        try:
            resp = requests.get(url, timeout=8)
            if resp.status_code == 200:
                try:
                    data = resp.json()
                except:
                    data = resp.text
                return jsonify({'success': True, 'source': url, 'data': data})
        except:
            continue
    
    return jsonify({'success': False, 'error': 'All APIs failed'}), 404

@app.route('/')
def home():
    return jsonify({'status': 'online', 'message': 'Number Lookup API'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)