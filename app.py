from flask import Flask, request, jsonify
import requests
import logging
from config import (
    API_HOST, API_PORT, DEBUG,
    GEO_SERVICES, RESPONSE_TEMPLATES, LOG_LEVEL
)

app = Flask(__name__)

# Setup logging
logging.basicConfig(level=getattr(logging, LOG_LEVEL))
logger = logging.getLogger(__name__)


@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "service": "GeoAI Auto-Response"})


@app.route('/geocode', methods=['POST'])
def geocode():
    """Convert address to coordinates"""
    data = request.get_json()
    address = data.get('address', '')
    
    if not address:
        return jsonify({"error": "Address is required"}), 400
    
    try:
        response = requests.get(
            f"{GEO_SERVICES['nominatim']['url']}/search",
            params={"q": address, "format": "json", "limit": 1},
            timeout=GEO_SERVICES['nominatim']['timeout']
        )
        response.raise_for_status()
        results = response.json()
        
        if results:
            result = results[0]
            return jsonify({
                "address": result.get('display_name'),
                "lat": float(result.get('lat')),
                "lon": float(result.get('lon')),
                "message": RESPONSE_TEMPLATES['location_query'].format(
                    address=result.get('display_name'),
                    lat=result.get('lat'),
                    lon=result.get('lon')
                )
            })
        else:
            return jsonify({"error": "Location not found"}), 404
            
    except Exception as e:
        logger.error(f"Geocoding error: {e}")
        return jsonify({"error": RESPONSE_TEMPLATES['error']}), 500


@app.route('/reverse', methods=['POST'])
def reverse_geocode():
    """Convert coordinates to address"""
    data = request.get_json()
    lat = data.get('lat')
    lon = data.get('lon')
    
    if lat is None or lon is None:
        return jsonify({"error": "Latitude and longitude are required"}), 400
    
    try:
        response = requests.get(
            f"{GEO_SERVICES['nominatim']['url']}/reverse",
            params={"lat": lat, "lon": lon, "format": "json"},
            timeout=GEO_SERVICES['nominatim']['timeout']
        )
        response.raise_for_status()
        result = response.json()
        
        return jsonify({
            "address": result.get('display_name'),
            "lat": lat,
            "lon": lon,
            "message": RESPONSE_TEMPLATES['location_query'].format(
                address=result.get('display_name'),
                lat=lat,
                lon=lon
            )
        })
        
    except Exception as e:
        logger.error(f"Reverse geocoding error: {e}")
        return jsonify({"error": RESPONSE_TEMPLATES['error']}), 500


if __name__ == '__main__':
    app.run(host=API_HOST, port=API_PORT, debug=DEBUG)
