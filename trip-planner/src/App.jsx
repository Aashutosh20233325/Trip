import { useState } from "react";
import Sidebar from "./components/Sidebar";
import CardHolder from "./components/CardHolder";
import {
  useStartSessionMutation,
  useOrchestrateMutation,
} from "./app/api/tripApi";

const App = () => {
  const [trips, setTrips] = useState([]);
  const [sessionId, setSessionId] = useState(null);

  const [startSession] = useStartSessionMutation();
  const [orchestrate] = useOrchestrateMutation();
  
const handleGenerate = async (filters) => {
  let currentSessionId = sessionId;

  if (!currentSessionId) {
    const sessionResponse = await startSession();
    currentSessionId = sessionResponse.data.session_id;
    setSessionId(currentSessionId);
  }

  const response = await orchestrate({
    session_id: currentSessionId,
    input_text: filters.prompt,
  });

  setTrips([response.data]);
};


  return (
    <div className="flex min-h-screen">
      <Sidebar onGenerate={handleGenerate} />
      <div className="flex-1 overflow-y-auto p-4 md:p-8">
        <CardHolder trips={trips} />
      </div>
    </div>
  );
};

export default App;

// import { useState } from 'react';
// import Sidebar from './components/SideBar';
// import CardHolder from './components/CardHolder';

// const App = () => {
//   const [trips, setTrips] = useState([]);

//   const handleGenerate = (filters) => {
//     const demoTrip = {
//       title: "7-Day Luxury Trip to Paris",
//       subtitle: "Romantic Getaway in Summer",
//       image: "https://source.unsplash.com/random/800x400/?paris",
//       tags: [filters.budget, filters.season, filters.interest || "Cultural"],
//       description: "Explore Paris with curated experiences, fine dining, and historical landmarks.",
//       itinerary: [
//         "Day 1: Arrival and Eiffel Tower visit",
//         "Day 2: Louvre and Seine Cruise",
//         "Day 3: Day trip to Versailles",
//         "Day 4: Shopping on Champs-Élysées",
//         "Day 5: Montmartre and Sacré-Cœur",
//         "Day 6: Fine dining and Opera",
//         "Day 7: Departure",
//       ],
//       transport: {
//         flights: "$500 round trip",
//         trains: "$100 intercity",
//         buses: "$50 local",
//       },
//     };
//     setTrips([demoTrip]);
//   };

//   return (
//     // Use flex classes on the main container for a side-by-side layout
//     <div className="flex min-h-screen">
//       <Sidebar onGenerate={handleGenerate} />
//       <div className="flex-1 overflow-y-auto p-4 md:p-8">
//         <CardHolder trips={trips} />
//       </div>
//     </div>
//   );
// };

// export default App;
