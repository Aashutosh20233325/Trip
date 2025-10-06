TOOLS_SCHEMA = {
    "weather": {
        "description": "Get weather forecast for a location and date",
        "endpoint": "/weather",
        "parameters": {
            "location": "string",
            "date": "string"
        }
    },
    "maps": {
        "description": "Get route details between two locations",
        "endpoint": "/maps",
        "parameters": {
            "origin": "string",       # format: "longitude,latitude"
            "destination": "string"   # format: "longitude,latitude"
        }
    },
    "budget": {
        "description": "Estimate travel cost",
        "endpoint": "/budget",
        "parameters": {
            "route": "string"         # format: route name or coordinates
        }
    },
    "events": {
        "description": "Fetch events for a location and optional date range filter",
        "endpoint": "/events",
        "parameters": {
            "location": "string",     # e.g., "Austin", "Chicago"
            "date_range": "string"    # e.g., "today", "this week", "2025-10-01 to 2025-10-07"
        }
    }
}
