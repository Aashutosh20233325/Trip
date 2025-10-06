import TravelCard from "./TravelCard";
import WeatherCard from "./WeatherCard";
import EventsCard from "./EventCard";
import BudgetCard from "./BudgetCard";
import MapCard from "./MapCard";

function CardHolder({ trips }) {
  return (
    <div className="flex flex-col gap-6 p-6 bg-background">
      {trips.map((trip, i) => {
        const agents = trip.agent_responses || {};
        return (
          <div key={i}>
            <TravelCard trip={trip} />
            {agents.weather && (
              <WeatherCard weather={agents.weather.data} />
            )}
            {agents.events && (
              <EventsCard events={agents.events.data} />
            )}
            {agents.budget && (
              <BudgetCard budget={agents.budget.data} />
            )}
            {agents.maps && <MapCard mapData={agents.maps} />}
          </div>
        );
      })}
    </div>
  );
}

export default CardHolder;
