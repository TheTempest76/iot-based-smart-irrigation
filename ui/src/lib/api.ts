const PI_SERVER_URL = process.env.PI_SERVER_URL || 'http://192.168.1.100:8000';

export interface SensorData {
  timestamp: string;
  soil_moisture: number;
  raindrop: {
    raining: boolean;
    value: number;
  };
  dht11: {
    temperature: number;
    humidity: number;
  };
  sound: {
    decibels: number;
    level: string;
  };
}

export async function fetchSensorData(): Promise<SensorData> {
  const res = await fetch(`${PI_SERVER_URL}/api/sensors`);
  if (!res.ok) throw new Error('Failed to fetch sensor data');
  return res.json();
}

export async function fetchHealth(): Promise<{ status: string; timestamp: string }> {
  const res = await fetch(`${PI_SERVER_URL}/api/health`);
  if (!res.ok) throw new Error('Failed to fetch health status');
  return res.json();
}
