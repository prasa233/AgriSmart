
import { useEffect, useState } from "react";
import {
  Sprout, LayoutDashboard, Users, Wheat,
  CloudSun, Droplets, Leaf, Activity
} from "lucide-react";
import "./App.css";

function App() {
  const [backendStatus, setBackendStatus] = useState("Checking...");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/v1/health")
      .then((response) => response.json())
      .then((data) => setBackendStatus(data.status))
      .catch(() => setBackendStatus("Offline"));
  }, []);

  const modules = [
    { name: "Farmers", value: "0", icon: Users },
    { name: "Total Crops", value: "0", icon: Wheat },
    { name: "Soil Records", value: "0", icon: Leaf },
    { name: "Irrigation", value: "0", icon: Droplets },
  ];

  return (
    <div className="app">
      <aside className="sidebar">
        <h2><Sprout /> AgriSmart</h2>
        <p className="menu-label">MAIN MENU</p>
        <div className="menu active"><LayoutDashboard /> Dashboard</div>
        <div className="menu"><Users /> Farmers</div>
        <div className="menu"><Wheat /> Crop Management</div>
        <div className="menu"><Leaf /> Soil Management</div>
        <div className="menu"><Droplets /> Irrigation</div>
        <div className="menu"><CloudSun /> Weather</div>
      </aside>

      <main className="content">
        <header>
          <div>
            <h1>Smart Agriculture Dashboard</h1>
            <p>Welcome to AgriSmart Management Platform</p>
          </div>
          <div className="status">
            <Activity size={18} />
            API: {backendStatus}
          </div>
        </header>

        <section className="welcome">
          <div>
            <h2>Grow Smarter with AgriSmart 🌱</h2>
            <p>Manage farms, crops and agricultural activities
              in one smart platform.</p>
          </div>
          <Sprout size={75} />
        </section>

        <h2 className="section-title">Overview</h2>

        <section className="cards">
          {modules.map((item) => {
            const Icon = item.icon;
            return (
              <div className="card" key={item.name}>
                <Icon size={28} />
                <p>{item.name}</p>
                <h2>{item.value}</h2>
              </div>
            );
          })}
        </section>

        <section className="bottom-panel">
          <h2>Project Status</h2>
          <p>AgriSmart Day 1 – Initial development started.</p>
          <span>Python + FastAPI + React + PostgreSQL</span>
        </section>
      </main>
    </div>
  );
}

export default App;
