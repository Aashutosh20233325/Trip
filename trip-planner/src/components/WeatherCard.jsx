function WeatherCard({ weather }) {
  return (
    <div className="card p-4 bg-white shadow rounded">
      <h3 className="text-lg font-semibold">Weather Forecast</h3>
      <p>City: {weather.name}</p>
      <p>{weather.weather[0].description}</p>
      <p>Temperature: {(weather.main.temp - 273.15).toFixed(2)}°C</p>
      <p>Humidity: {weather.main.humidity}%</p>
    </div>
  );
}

export default WeatherCard;
