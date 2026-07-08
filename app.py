from flask import Flask, jsonify

app = Flask(__name__)

XQUIK_POST_FIELDS = [
    "post_id",
    "published_at",
    "text",
    "url",
    "views",
    "likes",
    "comments",
    "shares",
    "bookmarks",
    "impressions",
]

@app.route('/')
def home():
    return jsonify({
        "message": "Social Media Analytics Dashboard",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "api": "/api/analytics",
            "xquik_import_schema": "/api/sources/xquik/schema"
        }
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "social-media-analytics-dashboard"
    })

@app.route('/api/analytics')
def analytics():
    return jsonify({
        "total_posts": 0,
        "sentiment": {"positive": 0, "neutral": 0, "negative": 0},
        "sources": ["manual", "xquik"]
    })

@app.route('/api/sources/xquik/schema')
def xquik_schema():
    return jsonify({
        "source": "Xquik X/Twitter export",
        "review_required": True,
        "fields": XQUIK_POST_FIELDS,
        "numeric_fields": [
            "views",
            "likes",
            "comments",
            "shares",
            "bookmarks",
            "impressions"
        ],
        "notes": [
            "Review exported X/Twitter rows in Xquik before importing.",
            "Keep API keys, session material, and private handles out of CSV files."
        ]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
