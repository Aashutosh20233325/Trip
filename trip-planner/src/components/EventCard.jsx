function EventsCard({ events }) {
  return (
    <div className="card p-4 bg-white shadow rounded">
      <h3 className="text-lg font-semibold">Events</h3>
      {events.events.length > 0 ? (
        <ul>
          {events.events.map((ev, i) => (
            <li key={i}>{ev}</li>
          ))}
        </ul>
      ) : (
        <p>No events found.</p>
      )}
    </div>
  );
}

export default EventsCard;
