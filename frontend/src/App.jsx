
import Dashboard from "./pages/Dashboard";
import "./App.css";

function App() {
  return (
    <div className="app">
      <aside className="sidebar">
        <h2>🌱 AgriSmart</h2>

        <p className="menu-label">MAIN MENU</p>

        <div className="menu active">Dashboard</div>
        <div className="menu">Farmers</div>
        <div className="menu">Farm Management</div>
        <div className="menu">Crop Management</div>
        <div className="menu">Soil Management</div>
        <div className="menu">Weather</div>
      </aside>

      <main className="content">
        <Dashboard />
      </main>
    </div>
  );
}

export default App;
