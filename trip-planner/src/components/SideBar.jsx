import React, { useState } from "react"
import { Button } from "./ui/button"
import { Input } from "./ui/input"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "./ui/select"
import { Slider } from "./ui/slider"


// Sidebar Component
function Sidebar({ onGenerate }) {
  const [prompt, setPrompt] = useState("")
  const [destination, setDestination] = useState("")
  const [interest, setInterest] = useState("")
  const [season, setSeason] = useState("Summer")
  const [duration, setDuration] = useState([7])
  const [budget, setBudget] = useState("Premium")

  return (
    <div className="w-80 p-4 border-r h-screen overflow-y-auto bg-card">
      <h2 className="text-xl font-semibold mb-4">Trip Preferences</h2>

      <div className="space-y-4">
        <Input
          placeholder="Search / Ask AI..."
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
        />

        <Select onValueChange={setDestination}>
          <SelectTrigger>
            <SelectValue placeholder="Select Destination Type" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="city">City</SelectItem>
            <SelectItem value="beach">Beach</SelectItem>
            <SelectItem value="mountain">Mountain</SelectItem>
            <SelectItem value="countryside">Countryside</SelectItem>
            <SelectItem value="heritage">Heritage</SelectItem>
          </SelectContent>
        </Select>

        <Select onValueChange={setInterest}>
          <SelectTrigger>
            <SelectValue placeholder="Select Interest" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="festivals">Festivals & Events</SelectItem>
            <SelectItem value="wildlife">Nature & Wildlife</SelectItem>
            <SelectItem value="beaches">Beaches & Water Sports</SelectItem>
            <SelectItem value="history">Heritage & History</SelectItem>
            <SelectItem value="nightlife">Nightlife & Entertainment</SelectItem>
          </SelectContent>
        </Select>

        <Select onValueChange={setSeason} defaultValue={season}>
          <SelectTrigger>
            <SelectValue placeholder="Select Season" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="spring">Spring</SelectItem>
            <SelectItem value="summer">Summer</SelectItem>
            <SelectItem value="autumn">Autumn</SelectItem>
            <SelectItem value="winter">Winter</SelectItem>
          </SelectContent>
        </Select>

        <div>
          <label className="block text-sm font-medium mb-1">Trip Duration (days)</label>
          <Slider
            value={duration}
            onValueChange={setDuration}
            max={30}
            min={1}
            step={1}
          />
          <p className="text-xs mt-1">{duration} days</p>
        </div>

        <Select onValueChange={setBudget} defaultValue={budget}>
          <SelectTrigger>
            <SelectValue placeholder="Budget" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="economy">Economy</SelectItem>
            <SelectItem value="premium">Premium</SelectItem>
            <SelectItem value="luxury">Luxury</SelectItem>
            <SelectItem value="ultra-luxury">Ultra Luxury</SelectItem>
          </SelectContent>
        </Select>

        <Button className="w-full" onClick={() => onGenerate({ prompt, destination, interest, season, duration, budget })}>
          Generate Travel Plan
        </Button>
      </div>
    </div>
  )
}

export default Sidebar