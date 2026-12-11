
import { useEffect, useState } from "react";
import {
  Users,
  Tractor,
  Wheat,
  MapPin,
  RefreshCw,
  Sprout,
} from "lucide-react";

import { getFarmerDashboard } from "../services/api";

function Dashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Temporary test farmer ID.
  // Later this will come from authenticated login.
  const farmerId = 1;

  const loadDashboard = async () => {
    try {
      setLoading(true);
      setError("");

      const data = await getFarmerDashboard(farmerId);
      setDashboard(data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Unable to connect to AgriSmart API"
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDashboard();
  }, []);

  if (loading) {
    return <div className="page-message">Loading AgriSmart Dashboard...</div>;
  }

  if (error) {
    return (
      <div className="page-message error-message">
        <p>{error}</p>
        <button onClick={loadDashboard}>Try Again</button>
      </div>
    );
  }

  const stats = [
    {
      title: "Total Farms",
      value: dashboard.total_farms,
      icon: Tractor,
    },
    {
      title: "Total Crops",
      value: dashboard.total_crops,
      icon: Wheat,
    },
    {
      title: "Total Farm Area",
      value: dashboard.farms.reduce(
        (total, farm) => total + Number(farm.area_acres),
        0
      ),
      suffix: " Acres",
      icon: Sprout,
    },
  ];

  return (
    <div className="dashboard-page">
      <header className="dashboard-header">
        <div>
          <h1>Farmer Dashboard</h1>
          <p>Welcome, {dashboard.farmer.full_name}</p>
        </div>

        <button className="refresh-btn" onClick={loadDashboard}>
          <RefreshCw size={17} />
          Refresh
        </button>
      </header>

      <section className="farmer-profile">
        <Users size={35} />
        <div>
          <h2>{dashboard.farmer.full_name}</h2>
          <p>{dashboard.farmer.email || dashboard.farmer.phone}</p>
        </div>
      </section>

      <section className="dashboard-stats">
        {stats.map((item) => {
          const Icon = item.icon;

          return (
            <div className="stat-card" key={item.title}>
              <Icon size={28} />
              <p>{item.title}</p>
              <h2>
                {item.value}
                {item.suffix || ""}
              </h2>
            </div>
          );
        })}
      </section>

      <section className="farm-section">
        <h2>My Farms</h2>

        {dashboard.farms.length === 0 ? (
          <p>No farms registered yet.</p>
        ) : (
          <div className="farm-grid">
            {dashboard.farms.map((farm) => (
              <article className="farm-card" key={farm.id}>
                <h3>{farm.farm_name}</h3>

                <p>
                  <MapPin size={15} />
                  {farm.location}
                </p>

                <p>Area: {farm.area_acres} acres</p>

                <h4>Crops</h4>

                {farm.crops.length === 0 ? (
                  <p>No crops added.</p>
                ) : (
                  farm.crops.map((crop) => (
                    <div className="crop-item" key={crop.id}>
                      <Wheat size={17} />
                      <span>{crop.crop_name}</span>
                      <small>{crop.season || "Season not specified"}</small>
                    </div>
                  ))
                )}
              </article>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}

export default Dashboard;
