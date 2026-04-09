'use client'
import Dashboard from '@/components/Dashboard';
import { fetchSensorData, SensorData } from '@/lib/api';
import { useEffect, useState } from 'react';

export default function Home() {
  const [data, setData] = useState<SensorData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const refreshData = async () => {
    setLoading(true);
    setError(null);
    try {
      const sensorData = await fetchSensorData();
      setData(sensorData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    refreshData();
    const interval = setInterval(refreshData, 30000);
    return () => clearInterval(interval);
  }, []);

  return (
    <Dashboard data={data} loading={loading} error={error} onRefresh={refreshData} />
  );
}
