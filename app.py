from flask import Flask, render_template, jsonify, request, abort
import os, requests
from dotenv import load_dotenv
load_dotenv()
NASA_API_KEY=os.getenv('NASA_API_KEY')
app=Flask(__name__)
NASA_BASE='https://api.nasa.gov'
def call_nasa(path,params=None):
    if params is None: params={}
    params['api_key']=NASA_API_KEY or 'DEMO_KEY'
    r=requests.get(NASA_BASE+path, params=params)
    r.raise_for_status()
    return r.json()
@app.route('/')
def index(): return render_template('index.html')
@app.route('/api/apod')
def apod():
    date=request.args.get('date')
    params={}
    if date: params['date']=date
    try: return jsonify(call_nasa('/planetary/apod',params))
    except Exception as e: return jsonify({'error':str(e)}),500
@app.route('/api/neows')
def neows():
    s=request.args.get('start_date'); e=request.args.get('end_date')
    params={}
    if s: params['start_date']=s
    if e: params['end_date']=e
    try: return jsonify(call_nasa('/neo/rest/v1/feed',params))
    except Exception as e: return jsonify({'error':str(e)}),500
@app.route('/api/mars_rover')
def mars_rover():
    rover=request.args.get('rover','curiosity')
    sol=request.args.get('sol')
    params={}
    if sol: params['sol']=sol
    try: return jsonify(call_nasa(f'/mars-photos/api/v1/rovers/{rover}/photos',params))
    except Exception as e: return jsonify({'error':str(e)}),500
@app.route('/api/mars_weather')
def mars_weather():
    try: return jsonify(call_nasa('/insight_weather/',{'feedtype':'json','ver':'1.0'}))
    except Exception as e: return jsonify({'error':str(e)}),500
if __name__=='__main__': app.run(debug=True)