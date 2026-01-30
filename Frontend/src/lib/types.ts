export interface Location {
    sequence: number;
    displayName: string;
}

export interface Day {
    description: string;
    locations: Location[];
    travelDuration: string;
    difficulty: "Easy" | "Medium" | "Challenging" | "Hard";
    foodService: ("Breakfast" | "Lunch" | "Dinner")[];
    transportation: ("Bus" | "Car" | "Jeep" | "Plane" | "Walk")[];
    accommodation: "Hotel" | "Tea House" | "Home Stay" | "Camping";
}

export interface Package {
    title: string;
    description: string;
    days: Day[];
}

export interface Message {
    id: string;
    role: 'user' | 'assistant';
    content: string | null;
    packages?: Package[];
    timestamp: Date;
}
