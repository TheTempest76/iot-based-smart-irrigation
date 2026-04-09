'use client';

import { Droplets, CloudRain, Thermometer, Volume2, RefreshCw } from 'lucide-react';
import { SensorData } from '@/lib/api';

interface SensorCardProps {
  title: string;
  value: string | number;
  unit?: string;
  icon: React.ReactNode;
  status?: 'good' | 'warning' | 'danger';
}

function SensorCard({ title, value, unit, icon, status = 'good' }: SensorCardProps) {
  const statusColors = {
    good: 'text-green-600 bg-green-50 border-green-200',
    warning: 'text-yellow-600 bg-yellow-50 border-yellow-200',
    danger: 'text-red-600 bg-red-50 border-red-200',
  };

  return (
    <div className={`p-6 rounded-xl border-2 ${statusColors[status]} transition-all hover:scale-105`}>
      <div className="flex items-center justify-between mb-2">
        <span className="text-sm font-medium opacity-80">{title}</span>
        {icon}
      </div>
      <div className="text-3xl font-bold">
        {value}{unit && <span className="text-lg ml-1">{unit}</span>}
      </div>
    </div>
  );
}

interface DashboardProps {
  data: SensorData | null;
  loading: boolean;
  error: string | null;
  onRefresh: () => void;
}

export default function Dashboard({ data, loading, error, onRefresh }: DashboardProps) {
  if (loading && !data) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <RefreshCw className="w-8 h-8 animate-spin text-blue-500" />
        <span className="ml-2">Connecting to Pi...</span>
      </div>
    );
  }

  if (error && !data) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-red-500 text-xl mb-4">Error: {error}</p>
          <button onClick={onRefresh} className="px-4 py-2 bg-blue-500 text-white rounded-lg">
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (!data) return null;

  const getSoilStatus = (value: number) => {
    if (value < 30) return 'danger';
    if (value < 50) return 'warning';
    return 'good';
  };

  const getRainStatus = (raining: boolean) => raining ? 'good' : 'warning';
  const getTempStatus = (temp: number) => {
    if (temp < 10 || temp > 35) return 'warning';
    return 'good';
  };
  const getSoundStatus = (level: string) => {
    if (level === 'loud') return 'warning';
    return 'good';
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-green-50 p-8">
      <div className="max-w-6xl mx-auto">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-800">Smart Irrigation Dashboard</h1>
            <p className="text-gray-500 mt-1">Last updated: {new Date(data.timestamp).toLocaleString()}</p>
          </div>
          <button
            onClick={onRefresh}
            disabled={loading}
            className="flex items-center px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:opacity-50"
          >
            <RefreshCw className={`w-4 h-4 mr-2 ${loading ? 'animate-spin' : ''}`} />
            Refresh
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <SensorCard
            title="Soil Moisture"
            value={data.soil_moisture}
            unit="%"
            icon={<Droplets className="w-6 h-6" />}
            status={getSoilStatus(data.soil_moisture)}
          />
          <SensorCard
            title="Rain Status"
            value={data.raindrop.raining ? 'Raining' : 'Dry'}
            icon={<CloudRain className="w-6 h-6" />}
            status={getRainStatus(data.raindrop.raining)}
          />
          <SensorCard
            title="Temperature"
            value={data.dht11.temperature}
            unit="°C"
            icon={<Thermometer className="w-6 h-6" />}
            status={getTempStatus(data.dht11.temperature)}
          />
          <SensorCard
            title="Sound Level"
            value={data.sound.decibels}
            unit="dB"
            icon={<Volume2 className="w-6 h-6" />}
            status={getSoundStatus(data.sound.level)}
          />
        </div>

        <div className="mt-8 bg-white rounded-xl p-6 shadow-lg">
          <h2 className="text-xl font-semibold mb-4">Additional Info</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div>
              <p className="text-gray-500 text-sm">Humidity</p>
              <p className="text-2xl font-bold">{data.dht11.humidity}%</p>
            </div>
            <div>
              <p className="text-gray-500 text-sm">Rain Intensity</p>
              <p className="text-2xl font-bold">{data.raindrop.value}%</p>
            </div>
            <div>
              <p className="text-gray-500 text-sm">Sound Level</p>
              <p className="text-2xl font-bold capitalize">{data.sound.level}</p>
            </div>
            <div>
              <p className="text-gray-500 text-sm">Timestamp</p>
              <p className="text-2xl font-bold">{new Date(data.timestamp).toLocaleTimeString()}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
