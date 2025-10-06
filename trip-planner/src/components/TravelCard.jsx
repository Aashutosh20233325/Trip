import React from "react";
import { Card, CardContent, CardHeader, CardTitle } from "./ui/card";

function TravelCard({ trip }) {
  let parsed;

  try {
    // First parse the top-level orchestrator response
    parsed =
      typeof trip.orchestrator_response === "string"
        ? JSON.parse(trip.orchestrator_response)
        : trip.orchestrator_response;

    // Now check if itinerary is itself a JSON string and parse it
    if (typeof parsed.itinerary === "string") {
      try {
        parsed.itinerary = JSON.parse(parsed.itinerary);
      } catch {
        // leave as string if not JSON
      }
    }
  } catch {
    parsed = { itinerary: trip.orchestrator_response };
  }

  return (
    <Card className="mb-6 w-full shadow-md border border-gray-200">
      <CardHeader>
        <CardTitle className="text-2xl font-semibold">Itinerary</CardTitle>
        <p className="text-sm text-muted-foreground">
          A detailed plan for your next trip!
        </p>
      </CardHeader>

      <CardContent>
        {typeof parsed.itinerary === "string" ? (
          <ul className="list-disc list-inside space-y-2 text-sm">
            {parsed.itinerary
              .split("\n")
              .map((line, idx) =>
                line.trim() ? <li key={idx}>{line}</li> : null
              )}
          </ul>
        ) : (
          <pre className="text-sm">
            {JSON.stringify(parsed.itinerary, null, 2)}
          </pre>
        )}

        {parsed.tool_calls?.length > 0 && (
          <div className="mt-4 text-xs text-gray-500 border-t pt-2">
            <strong>Tools used:</strong>
            <ul className="list-disc list-inside">
              {parsed.tool_calls.map((tool, i) => (
                <li key={i}>
                  {tool.tool} — {JSON.stringify(tool.params)}
                </li>
              ))}
            </ul>
          </div>
        )}
      </CardContent>
    </Card>
  );
}

export default TravelCard;
