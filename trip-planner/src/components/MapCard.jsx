import { MapContainer, TileLayer, Polyline, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";

function MapCard({ mapData }) {
  if (!mapData?.data?.features?.length) return null;

  const feature = mapData.data.features[0];
  const coordinates = feature.geometry.coordinates.map(coord => [coord[1], coord[0]]); // Leaflet expects [lat, lon]

  return (
    <div className="card p-4 bg-white shadow rounded">
      <h3 className="text-lg font-semibold mb-2">Route Map</h3>
      <MapContainer center={coordinates[0]} zoom={14} scrollWheelZoom style={{ height: "400px", width: "100%" }}>
        <TileLayer
          attribution='&copy; <a href="https://openstreetmap.org">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        <Polyline positions={coordinates} color="blue" />
        <Marker position={coordinates[0]}>
          <Popup>Start Point</Popup>
        </Marker>
        <Marker position={coordinates[coordinates.length - 1]}>
          <Popup>End Point</Popup>
        </Marker>
      </MapContainer>

      <div className="mt-4">
        <p><strong>Distance:</strong> {feature.properties.summary.distance} m</p>
        <p><strong>Duration:</strong> {feature.properties.summary.duration} s</p>
      </div>
    </div>
  );
}

export default MapCard;
